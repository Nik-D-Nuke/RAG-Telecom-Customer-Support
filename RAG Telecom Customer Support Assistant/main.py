from fastapi import FastAPI
from pydantic import BaseModel

from rag_pipeline import agent,AgentState

app = FastAPI()

# ------------------------------------- - ------------------------------------ #

class ChatRequest(BaseModel):
    session_id:str
    message:str
    
# ------------------------------------- - ------------------------------------ #

@app.get('/')
def home():
    return 'Welcome to RAG chatbot'

# ------------------------------------- - ------------------------------------ #

@app.post('/chat')
def requestchat(request:ChatRequest):
    
    config = {'configurable':{'thread_id':request.session_id}}
    
    state:AgentState={'messages':[],'query':request.message,'searched':False}
    
    result = agent.invoke(state,config = config)

    return {'session_id':request.session_id,'message':result['messages'][-1].content}

# ------------------------------------- - ------------------------------------ #


    
    
