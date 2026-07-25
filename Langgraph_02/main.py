from typing import TypedDict
from langgraph.graph import StateGraph, START, END


class GreetingState(TypedDict):
    name: str
    greeting: str


def build_greeting(state: GreetingState) -> GreetingState:
    state["greeting"] = f"Hello, {state['name']}!"
    return state


builder = StateGraph(GreetingState)
builder.add_node("build_greeting", build_greeting)
builder.add_edge(START, "build_greeting")
builder.add_edge("build_greeting", END)

graph = builder.compile()

result = graph.invoke({"name": "LangGraph", "greeting": ""})
print(result)
