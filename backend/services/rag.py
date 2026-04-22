from langchain_community.vectorstores import Chroma
from langchain_openai import OpenAIEmbeddings
from backend.config.settings import API_KEY, BASE_URL, EMBEDDING_MODEL
import httpx

client = httpx.Client(verify=False)

embedding = OpenAIEmbeddings(
    base_url=BASE_URL,
    model=EMBEDDING_MODEL,
    api_key=API_KEY,
    http_client=client
)

def get_db():
    return Chroma(persist_directory="vector_db", embedding_function=embedding)

def retrieve(query):
    db = get_db()
    return db.similarity_search(query, k=3)