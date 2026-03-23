from mem0 import Memory
import json
from openai import OpenAI

client=OpenAI()

config={
    "version":"v1.1",
    "embedder":{
        "provider":"openai",
        "config":{"api_key":"OPEN_AI_KEY","model":"text-embedding-3-small"}
    },
    "llm":{
        "provider":"openai",
        "config":{"api_key":"OPEN_AI_KEY","model":"gpt-4.1"}
    },
    "graph_store":{
        "provider":"neo4j",
        "config":{
            "url":"neo4j+s://606410f2.databases.neo4j.io",
            "username":"neo4j",
            "password":"w6Fj6upDfNMMcDbdca_cTgJiGs32r7T6m6XdGmswJ70"
        }
    },
    "vector-store":{
        "provider":"qdrant",
        "config":{"host":"localhost","port":"6333"}
    }
}

mem_client=Memory.from_config(config)
 
while True:
    user_query=input("input")

    search_memory=mem_client.search(query=user_query,user_id="Syed")

    memories=[
        f"ID:{mem.get("id")}\nMemory:{mem.get("memory")}" for mem in search_memory.get("results")
    ]

    SYSTEM_PROMPT=f"""
        Here is the context about the user:
        {json.dumps(memories)}
    """

    response=client.chat.completions.create(
        model="gpt-4.1",
        messages=[
            {"role":"system","content":SYSTEM_PROMPT},
            {"role":"user","content":user_query}
        ]
    )

    ai_response=response.choices[0].messages.content
    print("ai_response",ai_response)
    mem_client.add(
        user_id="Syed",
        messages=[
            {"role":"user","content":user_query},
            {"role":"assistant","content":ai_response}
        ]
    )

    print("memory has been saved")