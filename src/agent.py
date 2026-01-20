
# agent.py
import json
import re
import subprocess
import tempfile
from typing import TypedDict
from langgraph.graph import StateGraph, END
import requests
from rag_handler import search_knowledge_base
from prompts import *
import os
from dotenv import load_dotenv # <--- Import this

# 1. Load the variables from the .env file
load_dotenv() 

# 2. Get the token securely
# If it can't find the key, it defaults to None or a fallback string
HF_TOKEN = os.getenv("HF_TOKEN")

# --- SAFETY CHECK ---
if not HF_TOKEN:
    raise ValueError("❌ HF_TOKEN not found! Please check your .env file.")

# --- 1. Define the State ---
class AgentState(TypedDict):
    problem_statement: str
    user_query: str
    student_code: str
    error_message: str
    
    intent: str

    diagnosis_data: dict
    concept_context: str
    safe_code_example: str
    
    # We now store the 3 parts separately
    draft_response: dict 
    final_output: dict

    res_safety: bool


# Use the specific Qwen Coder model (Excellent for your project)
API_URL = "https://router.huggingface.co/v1/chat/completions"
MODEL_NAME = "Qwen/Qwen2.5-Coder-32B-Instruct" 

def extract_json_text(text):
    """
    Helper to clean up the response if the model adds markdown formatting.
    """
    # Try to find JSON inside ```json ... ``` blocks
    match = re.search(r"```json\n(.*?)\n```", text, re.DOTALL)
    if match:
        return match.group(1).strip()
    
    # Try to find JSON inside generic ``` ... ``` blocks
    match = re.search(r"```\n(.*?)\n```", text, re.DOTALL)
    if match:
        return match.group(1).strip()
        
    # If no code blocks, just return the raw text (assuming it's pure JSON)
    return text.strip()

def call_codestral(system_prompt, user_content):
    """
    Uses the new Hugging Face 'Chat Completions' API.
    """
    headers = {
        "Authorization": f"Bearer {HF_TOKEN}",
        "Content-Type": "application/json"
    }
    
    payload = {
        "model": MODEL_NAME,
        "messages": [
            {
                "role": "system",
                "content": system_prompt
            },
            {
                "role": "user",
                "content": user_content
            }
        ],
        "max_tokens": 2048,   # Plenty of space for the explanation
        "temperature": 0.1,   # Low temperature for factual accuracy
        "stream": False
    }

    try:
        response = requests.post(API_URL, headers=headers, json=payload)
        
        # --- DEBUG: CHECK FOR ERRORS ---
        if response.status_code != 200:
            print(f"🛑 API Error ({response.status_code}): {response.text}")
            return "{}"
            
        data = response.json()
        
        # Extract the actual message content
        if "choices" in data and len(data["choices"]) > 0:
            raw_content = data["choices"][0]["message"]["content"]
            
            # Clean it up so our JSON parser doesn't break
            clean_content = extract_json_text(raw_content)
            return clean_content
            
        else:
            print(f"⚠️ Unexpected API Response: {data}")
            return "{}"

    except Exception as e:
        print(f"🛑 Connection Exception: {e}")
        return "{}"

def run_cpp_code(code_str):
    """
    Saves code to a temp file, compiles with g++, and captures the EXACT error line.
    """
    with tempfile.NamedTemporaryFile(suffix=".cpp", mode='w+', delete=False) as f:
        f.write(code_str)
        fname = f.name

    # Compile
    # We use -x c++ to force C++ handling
    result = subprocess.run(
        ["g++", fname, "-o", fname + ".out"], 
        capture_output=True, 
        text=True
    )
    
    if result.returncode != 0:
        # Compilation Failed - Return the compiler error
        # Clean up filename from output for privacy
        clean_err = result.stderr.replace(fname, "code.cpp")
        return {"status": "error", "output": clean_err}
    
    # If compiled, run it (with timeout to catch infinite loops)
    try:
        run_res = subprocess.run(
            [fname + ".out"], 
            capture_output=True, 
            text=True, 
            timeout=2
        )
        return {"status": "success", "output": run_res.stdout}
    except subprocess.TimeoutExpired:
        return {"status": "error", "output": "Runtime Error: Time Limit Exceeded (Infinite Loop?)"}
    except Exception as e:
        return {"status": "error", "output": f"Runtime Error: {str(e)}"}


# --- 3. Nodes ---

# --- NODE 0: THE ROUTER ---
def router_node(state: AgentState):
    print("--- 🚦 Router Running ---")
    
    # Check if code is practically empty
    code_len = len(state['student_code'].strip())
    
    # Fast Fail: If code is < 10 chars, it's almost certainly a concept question
    if code_len < 10:
        return {"intent": "concept"}
        
    # Otherwise, ask LLM
    prompt = ROUTER_PROMPT.format(user_query=state['user_query'], code_length=code_len)
    res = call_codestral(prompt, "Classify intent.")
    
    try:
        intent = json.loads(res).get("intent", "debug")
    except:
        intent = "debug"
        
    print(f"   -> Intent Detected: {intent}")
    return {"intent": intent}

def diagnostic_node(state: AgentState):
    print("--- 🔍 Diagnostic Expert Running ---")
    # 1. TOOL USE: Execute the code to get the REAL error
    # This ignores what the user *said* the error was and finds the *actual* error
    
    # SKIP DIAGNOSIS IF CONCEPT MODE
    if state['intent'] == "concept":
        print("   -> Concept Mode: Skipping bug analysis.")
        return {"diagnosis_data": {
            "root_cause": "N/A", 
            "line_number": "N/A", 
            "search_query": state['user_query'] # Search for the User's Question directly
        }}

    exec_result = run_cpp_code(state['student_code'])
    
    real_error = state['error_message']
    if exec_result['status'] == 'error':
        real_error = exec_result['output']
        print(f"   -> Compiler Tool Found Error: {real_error[:100]}...")
    
    # 2. Pass this REAL error to the LLM for analysis
    user_input = f"""
    Problem Statement: {state['problem_statement']}\n
    Student Code: {state['student_code']}\n
    Student's Original Error Report: {state['error_message']}\n
    ACTUAL Compiler/Runtime Output: {real_error}\n
    """
    
    res = call_codestral(DIAGNOSTIC_PROMPT.format(
        user_input=user_input
    ), "Analyze.")
    try:
        diagnosis = json.loads(res)
    except:
        diagnosis = {"root_cause": "Logic Error", "line_number": "unknown", "search_query": state['problem_statement']}
    
    # --- NEW LOGIC: Extract the actual code text ---
    student_lines = state['student_code'].split('\n')
    bad_line_text = "code block"
    
    # Extract the number from strings like "Line 5" or "line 5"
    line_ref = str(diagnosis.get("line_number", ""))
    match = re.search(r'\d+', line_ref)
    
    if match:
        line_idx = int(match.group()) - 1 # Convert to 0-index
        if 0 <= line_idx < len(student_lines):
            bad_line_text = student_lines[line_idx].strip()
            
    # Save this into the diagnosis dictionary
    diagnosis['bad_code_snippet'] = bad_line_text
    # -----------------------------------------------
    
    return {"diagnosis_data": diagnosis}

# In agent.py

def retrieval_node(state: AgentState):
    print("--- 📚 Pedagogical Bridge (Agentic RAG) Running ---")
    diagnosis = state['diagnosis_data']
    query = diagnosis.get('search_query', 'C++ syntax')
    problem_statement = state['problem_statement']
    
    # 1. Search DB
    example_docs = search_knowledge_base(query, "cpp_examples", k=1)
    
    found_good_example = False
    final_example_code = ""
    
    # 2. Check RAG Result
    if example_docs:
        retrieved_code = example_docs[0].page_content
        
        # Ask Grader: Is this a spoiler?
        grader_input = GRADER_PROMPT.format(
            problem_statement=problem_statement, 
            query=query, 
            retrieved_code=retrieved_code
        )
        grader_res = call_codestral(grader_input, "Evaluate relevance.")
        
        try:
            # We assume "unsafe" unless explicitly marked "safe"
            check = json.loads(grader_res)
            # Logic: If status is 'safe', we keep it. If 'unsafe', we discard.
            is_safe = check.get("status", "unsafe").lower() == "safe"
        except:
            is_safe = False 
            
        if is_safe:
            print("   -> ✅ RAG Grader: Example is Safe & Relevant.")
            final_example_code = retrieved_code
            found_good_example = True
        else:
            print("   -> 🛑 RAG Grader: DETECTED SPOILER! Discarding retrieved code.")
            
    # 3. FALLBACK (If RAG failed or was a spoiler)
    if not found_good_example:
        print("   -> 🧠 Generative Fallback: Creating SAFE example.")
        
        # --- THE FIX IS HERE ---
        # Instead of asking for the "concept", we ask for a "Safe Pivot"
        
        pivot_prompt = f"""
        The user is trying to solve: "{problem_statement}".
        The user asked about: "{query}".
        
        Task: Generate a C++ concept with syntax and code examples that teaches the **basic building blocks with syntax and examples** (like loops/arrays) needed for this problem, but applied to a **COMPLETELY DIFFERENT TASK**.
        
        Rules:
    
        1. If the problem is "Find Max", generate code for "Calculate Sum" or "Print Array".
        2. DO NOT include any logic for "{problem_statement}".
        3. The code must be simple, complete, and compilable.
        4. Strictly avoid code directly related to the user's problem.
        5. Wrap in ```cpp ... ```
        """
        PVIOT_GENERATOR_PROMPT = pivot_prompt.format(problem_statement=problem_statement, query=query)
        gen_res = call_codestral(PVIOT_GENERATOR_PROMPT, "Generate safe code.")
        
        try:
            if "```cpp" in gen_res:
                final_example_code = gen_res 
            else:
                gen_json = json.loads(gen_res)
                final_example_code = gen_json.get("code", gen_res)
        except:
             final_example_code = gen_res

    # 4. Get Concept Text
    concept_docs = search_knowledge_base(query, "cpp_concepts", k=1)
    concept_text = concept_docs[0].page_content if concept_docs else "Review the core concept."

    return {"concept_context": concept_text, "safe_code_example": final_example_code}

def socratic_node(state: AgentState):
    print("--- 🎓 Socratic Tutor Running ---")
    
    if state['intent'] == "concept":
        # USE CONCEPT PROMPT
        formatted_prompt = CONCEPT_TUTOR_PROMPT.format(
            concept_context=state['concept_context'],
            safe_code_example=state['safe_code_example'],
            user_query=state['user_query']
        )
    else:
        # USE DEBUG PROMPT
        formatted_prompt = DEBUG_TUTOR_PROMPT.format(
            line_number=state['diagnosis_data'].get('line_number'),
            root_cause=state['diagnosis_data'].get('root_cause'),
            concept_context=state['concept_context'],
            safe_code_example=state['safe_code_example'],
            bad_code_snippet=state['diagnosis_data'].get('bad_code_snippet', ''),
        )
    
    res = call_codestral(formatted_prompt, "Generate response.")
    
    try:
        draft = json.loads(res)
    except:
        draft = {"explain": res, "hint": "Check your code."}
        
    return {"draft_response": draft}

def guardrail_node(state: AgentState):
    print("--- 🛡️ Guardrail Running ---")
    
    # Only check the HINT for leaks. The Explanation IS ALLOWED to have the safe example.
    hint_text = state['draft_response'].get("hint", "")
    
    res = call_codestral(GUARDRAIL_PROMPT.format(response_hint=hint_text), "Check safety.")
    
    safe_data = state['draft_response']
    try:
        check = json.loads(res)
        if check.get("safe", "no").lower() == "no":
            # If unsafe, sanitize the hint ONLY
            state['res_safety'] = False
        else:
            state['res_safety'] = True
    except:
        pass

    return {"final_output": safe_data, "res_safety": state['res_safety']}

# --- 4. Graph ---
workflow = StateGraph(AgentState)
workflow.add_node("router", router_node)
workflow.add_node("diagnostic", diagnostic_node)
workflow.add_node("retrieval", retrieval_node)
workflow.add_node("socratic", socratic_node)
workflow.add_node("guardrail", guardrail_node)

workflow.set_entry_point("router")
workflow.add_edge("router", "diagnostic")
workflow.add_edge("diagnostic", "retrieval")
workflow.add_edge("retrieval", "socratic")
workflow.add_edge("socratic", "guardrail")
# Conditional Edge Logic
def check_safety(state):
    # This represents the logic of the Guardrail
    # In real code, call the Guardrail LLM here
    is_safe = state['res_safety']
    if is_safe:
        return "end"
    else:
        return "retry"

workflow.add_conditional_edges(
    "guardrail",
    check_safety,
    {
        "end": END,
        "retry": "socratic" # Send it back to rewrite!
    }
)

app_graph = workflow.compile()

def run_agent_chain(problem_statement, user_query, student_code, error_message):
    initial_state = {
        "problem_statement": problem_statement,
        "user_query": user_query,
        "student_code": student_code,
        "error_message": error_message,
        "diagnosis_data": {},
        "concept_context": "",
        "safe_code_example": "",
        "draft_response": {},
        "final_output": {},
        "res_safety": True
    }
    
    result = app_graph.invoke(initial_state)
    output = result['final_output']
    
    # Map to the keys your App.py expects
    return {
        "acknowledge": output.get("acknowledge", ""),
        "explain": output.get("explain", ""),
        "hint": output.get("hint", "")
    }