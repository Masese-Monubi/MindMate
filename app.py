import streamlit as st
import subprocess
import sys
import os

st.set_page_config(page_title="MindMate Harmony", page_icon="🧠")
st.title("🧠 MindMate Harmony Space")

user_mood = st.text_area("How are you feeling today?", placeholder="Type here...")

if st.button("Get AI Support"):
    if user_mood:
        with st.spinner("Agents are collaborating..."):
            # 1. Write the mood to a file (The Bridge)
            with open("input.txt", "w") as f:
                f.write(user_mood)
            
            # 2. Find the jac executable
            jac_exe = os.path.join(os.path.dirname(sys.executable), "jac")
            
            # 3. Run the command simply (no complex flags)
            cmd = [jac_exe, "run", "main.jac"]
            
            result = subprocess.run(cmd, capture_output=True, text=True, shell=True)
            
            if result.returncode == 0:
                st.success("Analysis Complete!")
                st.markdown("### 🤖 Agent Response")
                st.info(result.stdout if result.stdout else "Agents processed successfully.")
            else:
                st.error("Traceback found in Jac backend:")
                st.code(result.stderr)
    else:
        st.warning("Please enter your mood first!")