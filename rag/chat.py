from langchain_openai import OpenAIEmbeddings
from Langchain_qdrant import QdrantVectorStore
from openai import OpenAI

openai_client=OpenAI()

# vector embadding
embadding_model=OpenAIEmbeddings(
    model="text-embedding-3-large"
)

# get data from vector DB
vector_store=QdrantVectorStore.from_existing_collection(
    embadding=embadding_model,
    url="http://localhost:6333",
    collection_name="learning_rag"
)

# take user input
user_query=input("input ")

# relevent chunks based on user input
search_results=vector_store.similarity_search(query=user_query)

context="\n\n\n".join([f"Page Content: {result.page_content}\nPage Number:{result.metadata['page_label']}\nFile Location:{result.metadata['source']}" for result in search_results])

SYSTEM_PROMPT=f"""
    You are a helpfull AI Assistant who answeres user query based on the available context related from a PDF file along with page_contents and page_number,

    You should only ans the user based on the following context and navigate the user to open the right page number to know more.

    Context:
    {context}
"""

response=openai_client.chat.completions.create(
    model="gpt-5",
    messages=[
        {"role":"system","content":SYSTEM_PROMPT},
        {"role":"user","content":user_query}
    ]
)

print(f"output: {response.choices[0].message.content}")