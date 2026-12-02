from langchain_google_genai import GoogleGenerativeAIEmbeddings
from dotenv import load_dotenv

load_dotenv()

embeddings = GoogleGenerativeAIEmbeddings(
    model="gemini-embedding-2-preview",
)

texts = [
    "I am Pranav",
    "Keep going"
]
# vector = embeddings.embed_query("hello, world!")
vector = embeddings.embed_documents(texts)
print(vector)