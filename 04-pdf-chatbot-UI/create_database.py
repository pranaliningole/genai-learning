import hashlib
import os
import tempfile
from pathlib import Path

from dotenv import load_dotenv
from langchain_chroma import Chroma
from langchain_community.document_loaders import PyPDFLoader
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter

load_dotenv()

DB_DIR = str(Path(__file__).parent / "chroma-db-data")


def load_embedding_model():
    return HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")


def create_database(pdf_bytes, embedding_model):
    """Create (or reuse) a separate Chroma collection for this PDF."""
    # PyPDFLoader needs a file path, so save the upload temporarily
    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as temp_file:
        temp_file.write(pdf_bytes)
        temp_path = temp_file.name

    try:
        docs = PyPDFLoader(temp_path).load()
    finally:
        os.remove(temp_path)

    text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
    chunks = text_splitter.split_documents(docs)

    if not chunks:
        raise ValueError("No text found. This PDF may contain only scanned images.")

    # Same PDF gives the same name, so answers never mix between documents
    file_hash = hashlib.sha256(pdf_bytes).hexdigest()[:32]
    vectorstore = Chroma(
        collection_name=f"pdf_{file_hash}",
        embedding_function=embedding_model,
        persist_directory=DB_DIR,
    )

    # Embed only if this PDF is not already fully stored
    if len(vectorstore.get(include=[])["ids"]) < len(chunks):
        ids = [str(i) for i in range(len(chunks))]
        for start in range(0, len(chunks), 1000):
            end = start + 1000
            vectorstore.add_documents(chunks[start:end], ids=ids[start:end])

    return vectorstore