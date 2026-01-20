import streamlit as st
import requests
import os
import re

# --- Configuration ---
API_URL = os.getenv("API_URL", "http://localhost:8000/tutor-chat")

# --- Streamlit App Layout ---
st.set_page_config(page_title="CodeMentor AI", page_icon="👨‍💻", layout="wide")

# Custom CSS for better cards
st.markdown("""
<style>
    .stAlert { padding: 1rem; border-radius: 10px; }
    .concept-card { background-color: #f0f2f6; padding: 20px; border-radius: 10px; border-left: 5px solid #4CAF50; }
</style>
""", unsafe_allow_html=True)

st.title("👨‍💻 Socratic Mirror: C++ Tutor")
st.caption("A Multi-Agent System for Answer-Leakage Prevention")

# --- Sidebar for Context ---
with st.sidebar:
    st.header("How it works")
    st.markdown("""
    1. **Diagnostic Agent:** Scans your code for logic bugs.
    2. **Pedagogical Bridge:** Retrieves concepts (not answers).
    3. **Socratic Tutor:** Formulates a hint.
    4. **Guardrail:** Ensures no answers are leaked.
    """)

# --- Main Form ---
with st.form(key="tutor_form"):
    col1, col2 = st.columns(2)
    with col1:
        problem_statement = st.text_area("Problem Statement:", height=150, placeholder="e.g., Find max in array")
        user_query = st.text_area("Your Question:", height=100, placeholder="Why is my output wrong?")
    with col2:
        student_code = st.text_area("Your C++ Code:", height=280, placeholder="#include <iostream>...")
        error_message = st.text_area("Compiler Error (optional):", height=100)
    
    submitted = st.form_submit_button("Get Socratic Hint", type="primary")

# --- Helper Function to Render Text & Code Mixed ---
def render_mixed_content(text):
    """
    Splits text by ```cpp ... ``` blocks and renders them appropriately.
    """
    # Regex to find code blocks: ```cpp (content) ```
    parts = re.split(r"(```cpp\n.*?```)", text, flags=re.DOTALL)
    
    for part in parts:
        if part.startswith("```cpp"):
            # Clean up the backticks and render as code
            code_content = part.replace("```cpp", "").replace("```", "").strip()
            st.code(code_content, language="cpp")
        else:
            # Render regular text
            if part.strip():
                st.markdown(part.strip())

# --- Logic ---
if submitted:
    if not user_query and not student_code:
        st.warning("Please provide code and a question.")
    else:
        with st.spinner("running multi-agent workflow..."):
            try:
                payload = {
                    "problem_statement": problem_statement,
                    "user_query": user_query,
                    "student_code": student_code,
                    "error_message": error_message,
                }
                response = requests.post(API_URL, json=payload)
                data = response.json().get("response", {})
                
                # --- NEW DISPLAY LOGIC ---
                
                # 1. Acknowledge
                if data.get("acknowledge"):
                    st.success(f"**Advisor:** {data['acknowledge']}")
                
                # 2. Concept & Example (The Complex Part)
                if data.get("explain"):
                    st.markdown("### 🧠 Conceptual Analysis")
                    with st.container():
                        st.markdown('<div class="concept-card">', unsafe_allow_html=True)
                        render_mixed_content(data['explain'])
                        st.markdown('</div>', unsafe_allow_html=True)
                        
                # 3. The Hint
                if data.get("hint"):
                    st.markdown("### 💡 Next Step")
                    st.info(data['hint'])
                    
            except Exception as e:
                st.error(f"Connection Error: {e}")