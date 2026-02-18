from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from config.settings import get_llm

def issue_detection_chain():
    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are an expert security code reviewer."),
        ("human", "{code}")
    ])

    return prompt | get_llm() | StrOutputParser()
