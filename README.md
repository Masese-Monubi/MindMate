🧠 MindMate Harmony Space
An AI-Powered Mental Wellbeing Companion built with Jaclang

MindMate Harmony Space is a compassionate digital journal that utilizes Object-Space Programming (OSP) and Multi-Agent Systems to help users track and manage their emotional health. By analyzing user inputs through specialized AI agents, the system builds a persistent graph of emotional states and provides actionable coping strategies.

🚀 Key Features & Requirements Met
Multi-Agent Interaction: Utilizes an orchestrator (Logger) to coordinate an Analyst Agent and a Therapist Agent.

Object-Space Programming (OSP): Implements a non-trivial graph structure using nodes and edges to represent user history and AI insights.

byLLM Integration: Features both Analytical LLM (for mood classification) and Generative LLM (for personalized advice).

Jac Client: A fully functional Streamlit frontend that communicates with the Jac backend.

🏗️ System Architecture
The OSP Graph Structure
Unlike traditional databases, MindMate stores data in a directed graph. This allows the system to traverse relationships between specific journal entries and their emotional outcomes.

Nodes: user, entry, emotion, and advice.

Edges: influence (links entries to emotional analysis and tips).

Multi-Agent Workflow
Logger Agent: Receives input from the Streamlit client and spawns the entry node in the graph.

Analyst Agent: Performs Analytical LLM processing to categorize the user's text into a specific emotion.

Therapist Agent: Performs Generative LLM processing to create an empathetic coping suggestion based on the detected emotion.

🛠️ Setup and Installation
Prerequisites
Python 3.12+

Jaclang 0.9.3

Streamlit

Installation
Clone the repository:

Bash

git clone https://github.com/Masese-Monubi/MindMate.git
cd MindMate
Set up Virtual Environment:

PowerShell

python -m venv venv
.\venv\Scripts\activate
pip install jaclang==0.9.3 streamlit
Configure API Key:

PowerShell

$env:OPENAI_API_KEY="your-api-key-here"
Running the App
PowerShell

streamlit run app.py
📊 Qualitative Evaluation
Classification Accuracy: The Analyst Agent successfully maps complex user sentences to core emotional labels (e.g., "Overwhelmed" -> "Anxious").

Empathy Score: The Therapist Agent consistently generates non-generic, context-aware advice that aligns with the detected mood.

Graph Traversal: Verified that every user interaction results in a correctly linked entry ++> emotion and entry ++> advice chain within the Object Space.

📂 Project Structure
model.jac: Defines the OSP nodes and edges.

agents.jac: Contains the agent logic and LLM prompts.

main.jac: The entry walker for the Jac backend.

app.py: The Streamlit frontend (Jac Client).