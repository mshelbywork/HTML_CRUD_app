from fastapi import FastAPI
from pydantic import BaseModel
import uuid 
from app.schemas import CreateLead


app = FastAPI()

storage = {}

@app.post('/leads')
def create_lead(lead: CreateLead):
    lead_id = str(uuid.uuid())[:8]

    storage[lead_id]=lead

    return {'id': lead_id, 'lead':lead}

@app.get('/all_leads')
def find_lead():
    return storage

@app.delete('/remove')
def remove_lead(lead_id: str):
    storage.pop(lead_id)
    return 'message_deleted'

    