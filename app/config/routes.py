from fastapi import APIRouter
from app.services.chat import chatBot
from app.models.schema import UserChat

router = APIRouter()

@router.post('/chat')
def chat(request: UserChat):
    text = request.text
    response = chatBot(text)
    return response

@router.get('/train_model_on_data')
def trainModel():
    response = chatBot()
    return response
