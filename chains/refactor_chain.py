from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from config.settings import get_llm

def refactor_chain():
    prompt = ChatPromptTemplate.from_messages([
        (
            "system",
            "You are a secure code refactoring engine.\n"
            "You MUST output valid Python code.\n"
            "DO NOT explain.\n"
            "DO NOT return empty output.\n"
            "If no fix is needed, return the original code."
        ),
        (
            "human",
            "SECURITY GUIDELINES:\n{guidelines}\n\n"
            "DETECTED ISSUES (YOU MUST FIX THESE):\n{issues}\n\n"
            "ORIGINAL CODE:\n{code}\n\n"
            "TASK:\n"
            "Rewrite the ORIGINAL CODE so that ALL detected issues are fixed.\n"
            "Return ONLY Python code."
        )
    ])

    return prompt | get_llm() | StrOutputParser()
