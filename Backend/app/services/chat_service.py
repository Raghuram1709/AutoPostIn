from fastapi import UploadFile

from app.ai.agent import agent
from app.services.conversation_service import ConversationService
from app.services.document_service import DocumentService
from app.services.stroage_service import storage_service
from app.runtime.attachment import Attachment
from app.tools.context import ToolContext


class ChatService:

    def __init__(
        self,
        conversation_service: ConversationService,
        document_service: DocumentService,
    ):
        self.conversation_service = conversation_service
        self.document_service = document_service

    async def chat(
        self,
        *,
        user_id: str,
        conversation_id: str | None,
        message: str,
        attachments: list[UploadFile],
    ):


        if conversation_id:

            conversation = self.conversation_service.load(
                conversation_id=conversation_id,
            )

        else:

            conversation = self.conversation_service.create(
                user_id=user_id,
            )

        parsed_attachments = []

        for file in attachments:
            print("enter into for loop for attachments")
            data = await file.read()

            parsed = await self.document_service.extract_document(
                filename=file.filename,
                data=data
            )
            print("parsed document result:",parsed)


            storage_path = await storage_service.upload(
                data=data,
                filename=file.filename,
                mime_type=parsed.mime_type,
                user_id=user_id
            )

            print("storage_path:", storage_path)

            parsed_attachments.append(
                Attachment(
                    id="",
                    filename=parsed.filename,
                    mime_type=parsed.mime_type,
                    storage_path=storage_path,
                    extracted_text=parsed.text,
                )
            )
        self.conversation_service.add_user_turn(
            conversation=conversation,
            message=message,
            attachments=parsed_attachments
        )

        context = ToolContext(
            db=self.conversation_service.db,
            user_id=user_id,
            conversation=conversation,
            conversation_service=self.conversation_service,
        )
        async for chunk in agent.run(context=context
        ):
            yield chunk