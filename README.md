# GenAI

A collection of hands-on Generative AI projects and experiments built with LangChain, Groq, Google Gemini, Hugging Face, and Streamlit.

## Projects

| Folder | Description | Stack | Navigate |
| :--- | :--- | :--- | :--- |
| **01Chatbot** | Personality-mode chatbot (Angry, Funny, Sad) with CLI and Streamlit UI | LangChain, Groq, Streamlit | [Open](./01Chatbot/) |
| **02CineSageAI** | Extracts structured, Pydantic-validated JSON from movie descriptions | LangChain, Groq, Pydantic, Streamlit | [README](./02CineSageAI/README.md) |
| **labs** | Quick scripts for chat models and text embeddings | Groq, Google Gemini, Hugging Face | [Open](./labs/) |

## Quick Start

1. Activate the virtual environment:
   ```powershell
   .venv\Scripts\Activate.ps1
   ```
2. Add your API keys to `.env`:
   ```env
   GROQ_API_KEY="your_groq_api_key"
   GOOGLE_API_KEY="your_google_api_key"
   HUGGINGFACEHUB_ACCESS_TOKEN="your_hf_token"
   ```
3. Run any project (for example, CineSageAI):
   ```powershell
   streamlit run 02CineSageAI/app.py
   ```
