from rag.knowledge_store import build_knowledge_store

_vectordb = None

def get_relevant_guidelines(code: str) -> str:
    global _vectordb

    if _vectordb is None:
        _vectordb = build_knowledge_store()

    retriever = _vectordb.as_retriever(search_kwargs={"k": 2})
    docs = retriever.invoke(code)

    return "\n".join(d.page_content for d in docs)
