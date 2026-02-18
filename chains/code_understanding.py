from langchain_core.prompts import ChatPromptTemplate

from langchain_core.output_parsers import StrOutputParser
from config.settings import get_llm

def code_understanding_chain():
    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are a senior software engineer."),
        ("human", "{code}")
    ])

    return prompt | get_llm() | StrOutputParser()
