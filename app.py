from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from typing import Annotated, TypedDict, Literal
from langchain_core.messages import BaseMessage, HumanMessage, SystemMessage, AIMessage
from langgraph.graph import StateGraph, END
import operator

load_dotenv()

model = ChatOpenAI(model="gpt-4.1-nano")

class SupportState(TypedDict):
	messages: Annotated[list[BaseMessage], operator.add]
	should_escalate: bool
	issue_type: str
	user_tier: str
 
#Build the routing function
def route_by_tier(state: SupportState) -> Literal["vip_path","standard_path"]:
	"""Route based on user tier."""
	if state.get("user_tier") == "vip":
		return "vip_path"
	return "standard_path"

#Build the nodes needed for the graph

def check_user_tier_node(state: SupportState):
	"""Decide if user is VIP or standard (mock implementation)."""
	first_message = state["messages"][0].content.lower()
	if "vip" in first_message or "premium" in first_message:
		return {"user_tier": "vip"}
	return {"user_tier": "standard"}

def vip_agent_node(state: SupportState):
    """VIP path: fast lane, no escalation."""		
    human_message = state.get("messages")[0]   
    invocation_messages = [SystemMessage(content="You are a smart support agent. Provide very short, crisp responses to VIP customers."),
                          human_message] 
    
    response = model.invoke(invocation_messages)
    
    return {
		"should_escalate": False,
        "messages": [response]
	}
 
def standard_agent_node(state: SupportState):
	"""Standard path: may escalate."""
	# For now, just mark should_escalate = True to simulate escalation.
	return {
		"should_escalate": True,
	}
 
def build_graph():
	workflow = StateGraph(SupportState)
	workflow.add_node("check_tier", check_user_tier_node)
	workflow.add_node("vip_agent", vip_agent_node)
	workflow.add_node("standard_agent", standard_agent_node)
 
	workflow.set_entry_point("check_tier")
	workflow.add_conditional_edges(
		"check_tier",
		route_by_tier,
		{
			"vip_path": "vip_agent",
			"standard_path": "standard_agent",
		},
	)
	workflow.add_edge("vip_agent", END)
	workflow.add_edge("standard_agent", END)
	return workflow.compile()

def main() -> None:
    graph = build_graph()

    vip_result = graph.invoke({
		"messages": [HumanMessage(content="I'm a VIP customer, please check my order")],
		"should_escalate": False,
		"issue_type": "",
		"user_tier": ""
	})
     
    print("VIP result:", vip_result.get("user_tier"), vip_result.get("should_escalate"))
 
    standard_result = graph.invoke({
		"messages": [HumanMessage(content="Check my order status")],
		"should_escalate": False,
		"issue_type": "",
		"user_tier": "",
	})
    print("Standard result:", standard_result.get("user_tier"), standard_result.get("should_escalate"))
    
if __name__ == "__main__":
    main()