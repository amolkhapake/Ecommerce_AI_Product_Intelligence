import sys
import os
import tempfile
from pathlib import Path

# Add the project root directory to Python's module search path BEFORE importing src
ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

import streamlit as st
from src.ingest import docs_from_csv, docs_from_files, build_store
from src.rag import answer_question

st.set_page_config(page_title="E-commerce AI Intelligence", page_icon="🛍️", layout="wide")
st.title("🛍️ E-commerce AI Product Intelligence")
st.caption("Grounded product and customer-support Q&A with RAG")

with st.sidebar:
    st.header("Knowledge ingestion")
    uploads = st.file_uploader(
        "Upload CSV, PDF, TXT, or Markdown",
        type=["csv", "pdf", "txt", "md"],
        accept_multiple_files=True,
    )
    if st.button("Index uploaded files", type="primary", disabled=not uploads):
        with st.spinner("Processing and indexing..."):
            paths = []
            docs = []
            for f in uploads:
                suffix = os.path.splitext(f.name)[1]
                with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tmp:
                    tmp.write(f.getvalue())
                    paths.append(tmp.name)
                if suffix.lower() == ".csv":
                    docs.extend(docs_from_csv(tmp.name))
            noncsv = [p for p in paths if os.path.splitext(p)[1].lower() != ".csv"]
            if noncsv:
                docs.extend(docs_from_files(noncsv))
            try:
                count, _ = build_store(docs)
                st.success(f"Indexed {count} chunks.")
            except Exception as e:
                st.error(str(e))
            finally:
                for p in paths:
                    try:
                        os.remove(p)
                    except OSError:
                        pass

question = st.text_area(
    "Ask a question about your products or support documents",
    placeholder="Compare two products, summarize return policy, or find product features.",
)
if st.button("Ask", type="primary", disabled=not question.strip()):
    with st.spinner("Searching knowledge base..."):
        try:
            response, sources = answer_question(question)
            st.markdown("### Answer")
            st.write(response)
            st.markdown("### Retrieved sources")
            for i, s in enumerate(sources, 1):
                with st.expander(f"Source {i}: {s['source']}"):
                    st.write(s["snippet"])
                    st.json(s["metadata"])
        except Exception as e:
            st.error(f"Query failed: {e}")
            st.info("Index files first. Confirm provider configuration and model availability.")
