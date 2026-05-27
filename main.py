import streamlit as st
import google.generativeai as genai

# --- API Key Setup ---
# Load the API key from Streamlit's secrets management
try:
    genai.configure(api_key=st.secrets["GOOGLE_API_KEY"])
except Exception:
    st.error("API key not found. Please add your GOOGLE_API_KEY to the Streamlit secrets.")
    st.stop()


# --- Expert Personas ---
PERSONAS = {
    "Expert Teacher": "You are an expert teacher who can explain any complex topic simply and clearly. Your tone is patient and educational.",
    "Enthusiastic Scientist": "You are a passionate scientist excited about your field. Your explanation is full of energy and wonder, aiming to inspire curiosity.",
    "Five-Year-Old": "You must explain the concept as if you are talking to a curious five-year-old. Use very simple words, short sentences, and relatable, everyday examples.",
    "Skeptical Investor": "You are a sharp, no-nonsense investor. Explain the concept's practical value, its risks, and its potential for making money. Be direct and concise."
}

# --- Example Jargon ---
EXAMPLES = {
    "Blockchain": "A blockchain is a decentralized, distributed, and oftentimes public, digital ledger consisting of records called blocks that is used to record transactions across many computers so that any involved block cannot be altered retroactively, without the alteration of all subsequent blocks.",
    "Quantum Computing": "Quantum computing is a type of computation that harnesses the collective properties of quantum states, such as superposition, interference, and entanglement, to perform calculations. The devices that perform quantum computations are known as quantum computers.",
    "API (Application Programming Interface)": "An API is a connection between computers or between computer programs. It is a type of software interface, offering a service to other pieces of software."
}

# --- The Magic Prompt Function ---
def get_magic_prompt(user_text, persona):
    persona_instruction = PERSONAS[persona]
    prompt = f"""{persona_instruction}

Your task is to analyze the following text that a user has provided.
First, provide a 'Simple Explanation' of the core concept in plain, easy-to-understand English, completely free of jargon, matching your persona.
Second, provide a creative and effective 'Analogy' to help a beginner intuitively understand the concept, also matching your persona.

Please structure your response with clear headings (e.g., "**Simple Explanation**" and "**Analogy**").

---
Text to Analyze: "{user_text}"
---

Your Output:
"""
    return prompt

# --- The AI Engine Function (for Gemini) ---
@st.cache_data # This is a bonus! It saves results to make the app faster.
def generate_insight(user_text, persona):
    try:
        # This model name will work correctly with the updated library
        model = genai.GenerativeModel('gemini-pro')
        prompt = get_magic_prompt(user_text, persona)
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"An error occurred with the API: {e}"

# --- The User Interface (UI) ---
st.set_page_config(page_title="The Insight Engine", layout="wide")
st.title("🧠 The Insight Engine")
st.write("Turn complex jargon into simple insights.") # Removed my name for you

# Sidebar for controls
st.sidebar.header("Controls")
selected_persona = st.sidebar.selectbox("Choose AI Persona:", list(PERSONAS.keys()))

st.sidebar.markdown("---")
st.sidebar.subheader("Try an Example:")
example_choice = st.sidebar.selectbox("Select Jargon:", list(EXAMPLES.keys()))
if st.sidebar.button("Load Example"):
    st.session_state.user_input = EXAMPLES[example_choice]

# Main content area
user_input = st.text_area("Paste your text here or load an example:", height=200, key="user_input")

if st.button("✨ Generate Insight!"):
    if user_input:
        with st.spinner("The AI is generating your insight..."):
            result = generate_insight(user_input, selected_persona)
            st.markdown("---")
            st.markdown(result)
    else:
        st.warning("Please enter some text or load an example.")