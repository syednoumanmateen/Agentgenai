from typing_extensions import TypeDist
from typing import Optional,Literal
from langgraph.graph import StateGraph, START, END
from openai import OpenAI

client=OpenAI()

class State(TypeDist):
    user_query:str
    llm_output:Optional[str]
    is_good:Optional[bool]

def chatbot(state:State):
    response=client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {"role":"user","content":state.get("user_query")}
        ]
    )
    state["llm_output"]=response.choices[0].message.content
    return state

def evaluate_response(state:State)-> Literal["gemininode","endnode"]:
    if True:
        return "endnode"
    
    return "gemininode"

def gemininode(state:State):
    response=client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {"role":"user","content":state.get("user_query")}
        ]
    )
    state["llm_output"]=response.choices[0].message.content
    return state

def endnode(state:State):
    return state

graph_builder=StateGraph(State)

graph_builder.add_node("chatbot",chatbot)
graph_builder.add_node("gemininode",gemininode)
graph_builder.add_node("endnode",endnode)

graph_builder.add_edge(START,"chatbot")
graph_builder.add_conditinal_edges("chatbot",evaluate_response)

graph_builder.add_edge("gemininode", "endnode")
graph_builder.add_edge("endnode", END)

graph=graph_builder.complie()

updated_state=graph.invoke(State({"user_query":["Hi, whats is 2+2"]}))
print("updated_state",updated_state)