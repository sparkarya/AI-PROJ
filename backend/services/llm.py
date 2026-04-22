from langchain_openai import ChatOpenAI
from backend.config.settings import API_KEY, BASE_URL, MODEL
import httpx

client = httpx.Client(verify=False)

llm = ChatOpenAI(
    base_url=BASE_URL,
    model=MODEL,
    api_key=API_KEY,
    http_client=client
)

def call_llm(prompt):
    res = llm.invoke(prompt)
    return res.content