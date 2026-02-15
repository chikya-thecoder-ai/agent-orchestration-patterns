"""
Simple Chain Example

Demonstrates a basic LangChain prompt → LLM → output chain.
This is the simplest building block before moving to agents and graphs.
"""

from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI


def run():
    """Run a simple prompt-response chain."""
    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are a helpful assistant that answers concisely."),
        ("human", "{question}"),
    ])

    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)

    chain = prompt | llm

    response = chain.invoke({"question": "What are the key benefits of agent orchestration?"})
    print(response.content)


if __name__ == "__main__":
    run()
