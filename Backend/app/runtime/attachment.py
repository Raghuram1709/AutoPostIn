from dataclasses import dataclass


@dataclass
class Attachment:
    id: str
    filename: str
    mime_type: str
    storage_path: str
    extracted_text: str