import uuid
from pathlib import Path
from uuid import UUID

from app.core.supabase import storage_client


class StorageService:
    def __init__(self, storage):
        self.storage = storage

    async def upload(
        self,
        *,
        data: bytes,
        filename: str,
        mime_type: str,
        user_id: UUID,
    ) -> str:
        """
        Upload a document to Supabase Storage.

        Returns the storage path.
        """

        extension = Path(filename).suffix

        storage_path = (
            f"{user_id}/{uuid.uuid4()}{extension}"
        )

        self.storage.upload(
            path=storage_path,
            file=data,
            file_options={
                "content-type": mime_type,
            },
        )

        return storage_path

    async def delete(
        self,
        storage_path: str,
    ) -> None:
        """
        Delete a document from Supabase Storage.
        """

        self.storage.remove(
            [storage_path],
        )


storage_service = StorageService(storage_client)