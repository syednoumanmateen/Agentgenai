from fastapi import FastAPI,Query
from .client.rq_client import queue
from .queues.worker import process_query

app=FastAPI()

@app.get("/")
def root():
    return {"status":"server in up and running"}

@app.post("/chat")
def chat(query:str=Query(...,description="The Chat query of user")):
    job=queue.enqueue(process_query,query)
    return {"status":"queued","job_id":job.id}

def get_result(job_id:str=Query(...,description="job ID")):
    job=queue.fetch_job(job_id=job_id)
    result=job.return_value()
    return {"result":result}