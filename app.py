import streamlit as st
import ollama

convo = []

def stream_response(prompt):
    convo.append({'role': 'user', 'content': prompt})
    response = ''
    stream = ollama.chat(model='llama3.1:8b', messages=convo, stream=True)
    for chunk in stream:
        response += chunk['message']['content']
        print(chunk['message']['content'], end='', flush=True)
    convo.append({'role': 'assistant', 'content': response})
    return response

# Streamlit UI
st.title("Intelligent Code Assistant")

st.header("Code Analysis and Correction")

code_input = st.text_area("Enter your code here:", height=200)

if st.button("Analyze and Correct"):
    correction_prompt = f"Here is some Python code:\n\n{code_input}\n\nPlease correct any errors or suggest optimizations."
    corrected_code = stream_response(prompt=correction_prompt)
    
    st.write("**Corrected/Optimized Code:**")
    st.code(corrected_code, language="python")

st.header("Code Generation")

user_prompt = st.text_area("Describe the code you want to generate:", height=100)

if st.button("Generate Code"):
    generation_prompt = f"Generate Python code based on the following description:\n\n{user_prompt}"
    generated_code = stream_response(prompt=generation_prompt)
    
    st.write("**Generated Code:**")
    st.code(generated_code, language="python")
