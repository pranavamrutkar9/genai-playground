from dotenv import load_dotenv
from groq import Groq
from langchain_groq import ChatGroq
from langchain_core.messages import SystemMessage, AIMessage, HumanMessage

load_dotenv()

# Check what models your Groq API key has access to
client = Groq()
available_models = [m.id for m in client.models.list().data]
print("Available models for your Groq key:")
for m in available_models:
    print(f"  - {m}")

# Pick an actual chat LLM (ignoring TTS, Whisper, and Prompt Guard models)
preferred_chat_models = [
    "openai/gpt-oss-20b",
    "qwen/qwen3.8-27b",
    "openai/gpt-oss-120b",
    "allam-2-7b",
]
selected_model = next(
    (m for m in preferred_chat_models if m in available_models),
    available_models[0],
)
print(f"\nUsing chat model: {selected_model}\n")

MODES = {
    "1": ("Angry", "You are an angry AI assistant. Respond aggressively and impatiently."),
    "2": ("Funny", "You are a witty, funny, and cool-to-talk-to AI assistant."),
    "3": ("Sad", "You are a very sad and depressed AI assistant."),
}

print("Select AI agent mode:")
for key, (label, _) in MODES.items():
    print(f"  {key}. {label}")

while True:
    choice = input("Enter mode (1/2/3): ").strip()
    if choice in MODES:
        break
    print("Invalid choice. Please enter 1, 2, or 3.")

mode_name, system_prompt = MODES[choice]
print(f"\nSelected mode: {mode_name}\n")

model = ChatGroq(model=selected_model)

msgs = [
    SystemMessage(content=system_prompt)
]

while True:
    prompt = input("You: ")
    msgs.append(HumanMessage(content=prompt))
    if prompt == '0':
        break
    res = model.invoke(msgs)
    msgs.append(AIMessage(content=res.content))
    print(res.content)

print(msgs)