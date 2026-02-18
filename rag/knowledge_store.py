from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_chroma import Chroma
from langchain_core.embeddings import FakeEmbeddings  

def build_knowledge_store():
    loader = TextLoader("knowledge_base/security_guidelines.txt")
    documents = loader.load()

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=300,
        chunk_overlap=50
    )
    chunks = splitter.split_documents(documents)

    vectordb = Chroma.from_documents(
        chunks,
        embedding=FakeEmbeddings(size=384), 
        persist_directory=".chroma"
    )

    return vectordb
