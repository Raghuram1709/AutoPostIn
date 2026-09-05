from fastapi import (
    APIRouter,
    Depends,
    File,
    Form,
    UploadFile,
)
from fastapi.responses import StreamingResponse

from app.dependencies.auth import get_current_user
from app.dependencies.services import get_chat_service

from app.schemas.auth import CurrentUser
from app.services.chat_service import ChatService

router = APIRouter()


@router.post("/")
async def chat(
    current_user: CurrentUser = Depends(get_current_user),
    chat_service: ChatService = Depends(get_chat_service),

    conversation_code: str | None = Form(None),
    message: str = Form(...),
    attachments: list[UploadFile] = File(default=[]),
):
    print("in chat Route conversation code:", conversation_code)

    return StreamingResponse(
        chat_service.chat(
            user_id=current_user.id,
            conversation_code=conversation_code,
            message=message,
            attachments=attachments,
        ),
        media_type="application/x-ndjson"
    )