from typing import TypedDict, Literal
from langgraph.graph import StateGraph, START, END


class PortfolioState(TypedDict):
    amount_usd: float
    total_usd: float
    total_currency: Literal["INR","EUR"]
    total_inr: float
    total_eur: float


def calc_total(state: PortfolioState) -> PortfolioState:
    state["total_usd"] = state["amount_usd"] * 1.08
    return state


def convert_to_inr(state: PortfolioState) -> PortfolioState:
    state["total_inr"] = state["total_usd"] * 85
    return state

def convert_to_eur(state: PortfolioState) -> PortfolioState:
    state["total_eur"] = state["total_usd"] * 0.95
    return state

def choose_conversion(state: PortfolioState) -> str:
    return state["total_currency"]

builder = StateGraph(PortfolioState)

builder.add_node("calc_total_node", calc_total)
builder.add_node("convert_to_inr_node", convert_to_inr)
builder.add_node("convert_to_eur_node", convert_to_eur)

builder.add_edge(START, "calc_total_node")
builder.add_conditional_edges("calc_total_node",choose_conversion,
                              {"INR": "convert_to_inr_node",
                               "EUR": "convert_to_eur_node",})
builder.add_edge("convert_to_inr_node", END)
builder.add_edge("convert_to_eur_node", END)

graph = builder.compile()

print(graph.get_graph().draw_ascii())

png_data = graph.get_graph().draw_mermaid_png()
with open("graph.png", "wb") as f:
    f.write(png_data)

result = graph.invoke({"amount_usd": 100, "total_usd": 0, "total_currency": "INR", "total_inr": 0, "total_eur": 0})
print(result)
