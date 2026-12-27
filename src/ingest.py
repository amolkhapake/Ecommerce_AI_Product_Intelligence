from pathlib import Path
import pandas as pd
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader
from langchain_chroma import Chroma
from src.config import get_models, CHROMA_DIR

def docs_from_csv(file_path):
    df=pd.read_csv(file_path).fillna("")
    docs=[]
    for _,row in df.iterrows():
        fields=[f"{k}: {v}" for k,v in row.items() if str(v).strip()]
        content="Product record\n"+"\n".join(fields)
        sku=str(row.get("sku","")).strip()
        docs.append(Document(page_content=content, metadata={"source":Path(file_path).name,"type":"product","sku":sku}))
    return docs

def docs_from_files(paths):
    docs=[]
    for path in paths:
        ext=Path(path).suffix.lower()
        if ext==".pdf":
            docs.extend(PyPDFLoader(path).load())
        elif ext in (".txt",".md"):
            docs.append(Document(page_content=Path(path).read_text(encoding="utf-8"),metadata={"source":Path(path).name}))
    return docs

def build_store(docs):
    if not docs: raise ValueError("No documents supplied")
    splitter=RecursiveCharacterTextSplitter(chunk_size=850,chunk_overlap=140)
    chunks=splitter.split_documents(docs)
    llm,embeddings=get_models()
    store=Chroma.from_documents(chunks,embeddings,persist_directory=CHROMA_DIR)
    return len(chunks),store
