from dotenv import load_dotenv
load_dotenv()

from rag.retriever import get_relevant_guidelines
from chains.code_understanding import code_understanding_chain
from chains.issue_detection import issue_detection_chain
from chains.refactor_chain import refactor_chain


def load_code():
    with open("sample_code/vulnerable.py", "r") as f:
        return f.read()


def main():
    code = load_code()

    print("\n--- CODE UNDERSTANDING ---")
    understanding = code_understanding_chain().invoke({"code": code})
    print(understanding)

    print("\n--- ISSUE DETECTION ---")
    issues = issue_detection_chain().invoke({"code": code})
    print(issues)

    #  RAG: retrieve relevant security knowledge
    guidelines = get_relevant_guidelines(code)

    print("\n--- RETRIEVED GUIDELINES ---")
    print(guidelines)

    #  Refactor using BOTH issues + guidelines
    refactored = refactor_chain().invoke({
        "code": code,
        "guidelines": guidelines,
        "issues": issues
    })

   

    print("\n--- REFACTORED CODE ---")
    print(refactored if refactored.strip() else "[EMPTY OUTPUT]")


if __name__ == "__main__":
    main()
