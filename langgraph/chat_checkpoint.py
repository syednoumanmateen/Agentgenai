from typing_extensions import TypeDist
from typing import Annotated
from langgraph.graph.message import add_messages
from langgraph.graph import StateGraph, START, END
from langchain import init_chat_model
from langgraph.checpoint.mongodb import MongoDBSaver

llm=init_chat_model(
    model="gpt-4.1-mini",
    model_provider="openai"
)

class State(TypeDist):
    messages: Annotated[list,add_messages]

def chatbot(state:State):
    response=llm.invoke(state.get("messages"))
    return {"messages":[response]}

graph_builder=StateGraph(State)
graph_builder.add_node("chatbot",chatbot)

graph_builder.add_edge(START,"chatbot")
graph_builder.add_edge("chatbot", END)

graph=graph_builder.complie()

def compile_graph_with_checkpointer(checkpointer):
    graph=graph_builder.complie(checkpointer=checkpointer)
    return graph

DB_URI="mongodb://admin:admin@localhost:27017"
with MongoDBSaver.from_conn_string(DB_URI) as checkpointer:
    graph_with_checkpointer=compile_graph_with_checkpointer(checkpointer)

    config={
        "configurable":{
            "thead_id":"syed"
        }
    }
    for chunk in graph_with_checkpointer.stream(
        State({"message":["Hi, My name is Syed"]}),
        config,
        stream_mode="values"
        ):
            chunk["messages"][-1].pretty_print()
