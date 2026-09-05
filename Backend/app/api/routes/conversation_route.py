from fastapi import APIRouter, Depends, HTTPException
from app.dependencies.auth import get_current_user
from app.schemas.auth import CurrentUser
from app.dependencies.services import (
    get_conversation_service,
)
from app.services.conversation_service import ConversationService

router = APIRouter()


@router.post("/")
def create(
    current_user: CurrentUser = Depends(get_current_user),
    conversation_service: ConversationService = Depends(
        get_conversation_service
    ),
):

    conversation = conversation_service.create(
        user_id=current_user.id,
    )

    return {
        "id": conversation.id,
        "title": conversation.title,
        "code": conversation.code
    }


@router.get("/")
def list_conversations(
    current_user: CurrentUser = Depends(get_current_user),
    conversation_service: ConversationService = Depends(
        get_conversation_service
    ),
):
    return conversation_service.list(
        user_id=current_user.id,
    )

@router.get("/{conversation_code}/messages")
def get_conversation(
    conversation_code: str,
    current_user: CurrentUser = Depends(get_current_user),
   conversation_service: ConversationService = Depends(
           get_conversation_service
    ),
):

    conversation = conversation_service.load(
        conversation_code=conversation_code,
        user_id=current_user.id
    )
    
    return conversation


@router.delete("/{conversation_id}")
def delete_conversation(
    conversation_id: str,
    current_user: CurrentUser = Depends(get_current_user),
    conversation_service: ConversationService = Depends(
        get_conversation_service
        
    ),
):
    

    conversation = conversation_service.load(
        conversation_id=conversation_id,
    )

    if conversation.user_id != str(current_user.id):
        raise HTTPException(
            status_code=403,
            detail="You don't have access to this conversation.",
        )

    conversation_service.delete(
        conversation_id=conversation_id,
    )

    return {
        "message": "Conversation deleted successfully."
    }