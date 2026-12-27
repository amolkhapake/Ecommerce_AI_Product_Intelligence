import os
from dotenv import load_dotenv
load_dotenv()

PROVIDER=os.getenv("LLM_PROVIDER","openai").lower()
CHROMA_DIR=os.getenv("CHROMA_DIR","./chroma_db")

def get_models():
    if PROVIDER == "ollama":
        from langchain_ollama import ChatOllama, OllamaEmbeddings
        base=os.getenv("OLLAMA_BASE_URL","http://localhost:11434")
        return ChatOllama(model=os.getenv("OLLAMA_CHAT_MODEL","llama3.1"), base_url=base, temperature=0), OllamaEmbeddings(model=os.getenv("OLLAMA_EMBED_MODEL","nomic-embed-text"), base_url=base)
    from langchain_openai import ChatOpenAI, OpenAIEmbeddings
    return ChatOpenAI(model=os.getenv("OPENAI_CHAT_MODEL","gpt-4o-mini"), temperature=0), OpenAIEmbeddings(model=os.getenv("OPENAI_EMBEDDING_MODEL","text-embedding-3-small"))
