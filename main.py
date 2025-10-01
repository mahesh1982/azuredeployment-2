from fastapi import FastAPI, Request
#from model import get_response

app = FastAPI()
#Mahesh - updated comment
@app.get("/")
def root():
    return {"message": "LLM FastAPI is running"}

'''@app.post("/query")
async def query(request: Request):
    data = await request.json()
    question = data.get("question", "")
    prompt = f"Answer this clearly:\n{question}"
    answer = get_response(prompt)
    return {"answer": answer}'''
