import os
from typing import TypedDict, List

from langchain_ollama import ChatOllama
from langgraph.graph import StateGraph, END
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage


OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://ollama:11434")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "qwen2.5:7b-instruct")

llm = ChatOllama(
    model=OLLAMA_MODEL,
    base_url=OLLAMA_BASE_URL,
    temperature=0.2,
)

class State(TypedDict):
    messages: List  # list of LangChain messages


def chat_node(state: State) -> State:
    msgs = state["messages"]
    if not msgs or not isinstance(msgs[0], SystemMessage):
        msgs = [SystemMessage(content="You are a helpful AI agent. Be concise and correct.")] + msgs

    resp = llm.invoke(msgs)
    return {"messages": msgs + [AIMessage(content=resp.content)]}


graph = StateGraph(State)
graph.add_node("chat", chat_node)
graph.set_entry_point("chat")
graph.add_edge("chat", END)

app = graph.compile()

if __name__ == "__main__":
    question = "Give me 3 Snowflake data quality checks with sample SQL."
    out = app.invoke({"messages": [HumanMessage(content=question)]})
    print("\n--- Answer ---\n")
    print(out["messages"][-1].content)