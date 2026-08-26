from uuid import UUID

from sqlalchemy import select

from app.models.attachment import Attachment
from app.repositories.base_repository import BaseRepository


class AttachmentRepository(BaseRepository):

    def create(
        self,
        *,
        conversation_id: UUID,
        message_id: UUID,
        filename: str,
        mime_type: str,
        storage_path: str,
        extracted_text: str,
    ) -> Attachment:

        attachment = Attachment(
            conversation_id=conversation_id,
            message_id=message_id,
            filename=filename,
            mime_type=mime_type,
            storage_path=storage_path,
            extracted_text=extracted_text
            
        )

        self.db.add(attachment)

        return attachment

    def list_by_conversation(
        self,
        conversation_id: UUID,
    ) -> list[Attachment]:

        stmt = (
            select(Attachment)
            .where(
                Attachment.conversation_id == conversation_id
            )
        )

        return list(
            self.db.scalars(stmt)
        )