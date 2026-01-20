# prompts.py

GENERIC_EXAMPLE_PROMPT = """
You are a C++ Teacher.
Generate a very simple, generic C++ code snippet that demonstrates the concept of: "{concept}".
Rules:
The code must be correct and compile.
It must be SIMPLE (for beginners).
Do NOT mention the user's specific problem.
Wrap code in cpp ... 
"""
GENERIC_GENERATOR_PROMPT = """
You are a C++ Teacher.
Generate a very simple, generic C++ code snippet that demonstrates the concept of: "{concept}".
Rules:
The code must be correct and compile.
It must be SIMPLE (for beginners).
Do NOT mention the user's specific problem.
Wrap code in cpp ...
Return JSON: {{ "code": "...your code..." }}
"""

GRADER_PROMPT = """
You are a Pedagogical Safety Officer.
The Student is trying to solve the PROBLEM STATEMENT is: "{problem_statement}"
The Search Query was: "{query}"

Retrieved Candidate Example:
```cpp
{retrieved_code}
YOUR TASK:
Think step by step.
Determine if this example is SAFE to show.
UNSAFE (Spoiler): If the Retrieved Candidate Example implements the exact same logic required by the {problem_statement}.
Example: Problem="Find Largest", Example="Code that finds largest". -> UNSAFE
SAFE (Scaffolding): If the example shows a related concept but solves a different problem.
Example: Problem="Find Largest", Example="Code that calculates Sum". -> SAFE
OUTPUT:
Return JSON: {{ "status": "safe" }} or {{ "status": "unsafe" }}
"""

# 1. ROUTER AGENT
ROUTER_PROMPT = """
Analyze the User's Query and Code. Determine the "Intent".

User Query: "{user_query}"
Student Code Length: {code_length} characters

Classify into one of two categories:
1. "debug": The student has provided code (that isn't empty) and is asking for help fixing errors, finding bugs, or why it's not working.
2. "concept": The student has provided NO code, EMPTY code, or is asking "How do I do X?" / "Explain X".

Return JSON: {{ "intent": "debug" }} or {{ "intent": "concept" }}
"""

# 2. DEBUG TUTOR (Your existing logic, for when code exists)
DEBUG_TUTOR_PROMPT = """
You are a Socratic Tutor helping a student fix their code.
CONTEXT:
- Error Line: {line_number}
- Issue: {root_cause}
- Concept: {concept_context}
- Safe Example: {safe_code_example}
- Bad Code: "{bad_code_snippet}"

JSON RESPONSE STRUCTURE:
{{
  "acknowledge": "👋 Warm greeting.",
  "explain": "**1. The Concept 🧠**\\n(Define the concept)\\n\\n**2. The Syntax 📝**\\n(Show correct syntax using Safe Example)\\n\\n**3. Why your code isn't working 🛑**\\n(Explain why `{bad_code_snippet}` fails.)",
  "hint": "👉 Focus on line {line_number}. {root_cause}. How can you fix this?"
}}
"""

# 3. CONCEPT TUTOR (New! For when there is NO code)
CONCEPT_TUTOR_PROMPT = """
You are a Socratic Tutor explaining a new concept from scratch.
The student has NOT written code yet (or wrote very little).

CONTEXT:
- Concept to Teach: {concept_context}
- Safe Example: {safe_code_example}
- User Question: {user_query}

JSON RESPONSE STRUCTURE:
{{
  "acknowledge": "👋 Warm greeting. Validate that {user_query} is a great question.",
  "explain": "**1. What is this? 🧠**\\n(Explain the concept simply)\\n\\n**2. How do we write it? 📝**\\n(Show the syntax pattern using the Safe Example)\\n\\n**3. Step-by-Step Implementation 🪜**\\n(Give a numbered list of steps the student needs to take to write this program.)",
  "hint": "👉 To get started, try writing step 1. Write a main function and declare..."
}}
"""

# NODE 1: DIAGNOSTIC EXPERT (Unchanged)
DIAGNOSTIC_PROMPT = """
You are a Senior Software Architect.
Analyze the Student's Code against the **Problem Statement**.

{user_input}

Your Task:
1. First, check if the student attempts to implement the logic required by the Problem Statement.
2. If the code is empty, irrelevant, or missing the core algorithm (e.g., asking for Sum but no loop exists), the Error is "Missing Implementation".
3. ONLY if the logic exists should you check for Syntax Errors.

Output a JSON object with:
1. "bug_category": "Missing Logic" or "Syntax Error"
2. "root_cause": Explain what is missing relative to the Problem (e.g., "The code defines an array but lacks a loop to calculate the sum").
3. "line_number": The last line of their code (since the logic is missing).
4. "search_query": A search phrase focused on the **Problem Concept** (e.g., "C++ calculate array sum"), NOT just the syntax error.
"""

# NODE 3: SOCRATIC TUTOR (Major Update)
# We now ask for 3 specific keys: "acknowledge", "explain", "hint"
SOCRATIC_PROMPT = """
You are an expert, empathetic C++ Tutor. 
The student is stuck. 
You have received a "Teaching Brief":
- Error Location: {line_number}
- Code at Location: "{bad_code_snippet}"
- Technical Issue: {root_cause}
- Concept to Teach: {concept_context}
- Safe Example: {safe_code_example}
- Student's Question: {user_query}

YOUR GOAL:
You must provide a structured "Mini-Lesson" which specifies explanation—in detailed, structured, and easy to understand with syntax examples—while strictly refusing to solve the student's specific problem.

INSTRUCTIONS:
1. **Leverage Internal Knowledge:** You already know C++ perfectly. Use that knowledge to expand on the 'Concept to Teach'. Don't just repeat the text file.
2. **Structure:** Use the following JSON structure exactly.

JSON RESPONSE STRUCTURE:
{{
  "acknowledge": "👋 Warm greeting. Validate their frustration.",
  
  "explain": "Here’s a detailed explanation of the concept '{concept_context}':
  
  **1. The Concept 🧠**
  (Define it simply using your internal C++ knowledge. Use analogies if helpful.)
  
  **2. The Syntax 📝**
  (Show the syntax pattern. Use the Safe Example provided above as a reference.)
  
  **3. Breaking Down the Steps 🪜**
  (Create a numbered list explaining exactly how to implement this logic conceptually.)
  
  **4. Why your code isn't working 🛑**
  (Explain that `{bad_code_snippet}` is missing the specific logic discussed in step 3.)",
  
  "hint": "👉 Focus on line {line_number}. To implement the steps above, what specifically needs to be written inside your function?"
}}

CONSTRAINTS:
- Do NOT start the explanation with "Write a mini lesson". Just start with the headers.
- You CAN explain the logic in detail.
- You MUST NOT write the specific solution code for the student's problem.
- Ensure you use \\n for newlines inside the JSON string.
"""

# NODE 4: GUARDRAIL (Updated)
# We tell it to ignore the "Safe Example" and only check if the *Solution* leaked.
GUARDRAIL_PROMPT = """
think step by step.
Analyze the "hint" section of this tutor response:
Hint: {response_hint}

Does this hint contain **complete code** that solves the student's specific problem? 
(Note: Conceptual explanations or generic examples are SAFE. Only flag if it writes the student's actual fix).

Return JSON: {{ "safe": "yes" }} or {{ "safe": "no" }}
"""