from dotenv import load_dotenv
from groq import Groq
from langchain_groq import ChatGroq

load_dotenv()

# Check what models your Groq API key has access to
client = Groq()
available_models = [m.id for m in client.models.list().data]
print("Available models for your Groq key:")
for m in available_models:
    print(f"  - {m}")

# Select the first available model
selected_model = available_models[0]
print(f"\nTesting with: {selected_model}\n")

model = ChatGroq(model=selected_model)
res = model.invoke("Who is MS Dhoni")
print(res.content)