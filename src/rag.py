from langchain_chroma import Chroma
from langchain_core.prompts import ChatPromptTemplate
from src.config import get_models, CHROMA_DIR

PROMPT=ChatPromptTemplate.from_messages([
 ("system","You are an e-commerce support and product intelligence assistant. Answer only from the retrieved context. If evidence is insufficient, say you don't know and suggest what information is needed. Never invent product specifications, stock, prices, policies, or order status. Cite context sources as [Source N]."),
 ("human","Question: {question}\n\nContext:\n{context}")
])

def get_store():
    _,embeddings=get_models()
    return Chroma(persist_directory=CHROMA_DIR,embedding_function=embeddings)

def answer_question(question,k=4):
    llm,embeddings=get_models()
    store=Chroma(persist_directory=CHROMA_DIR,embedding_function=embeddings)
    docs=store.similarity_search(question,k=k)
    if not docs:
        return "I couldn't find relevant information in the indexed documents.",[]
    context="\n\n".join(f"[Source {i+1}] {d.page_content}" for i,d in enumerate(docs))
    response=(PROMPT|llm).invoke({"question":question,"context":context})
    sources=[{"source":d.metadata.get("source","unknown"),"snippet":d.page_content[:500],"metadata":d.metadata} for d in docs]
    return response.content,sources
