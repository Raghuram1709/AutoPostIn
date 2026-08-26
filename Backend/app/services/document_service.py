from io import BytesIO

import filetype
import fitz
from docx import Document
from pydantic import BaseModel


SUPPORTED_MIMES = {
    "application/pdf",
    "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
    "text/plain",
}


class ParsedDocument(BaseModel):
    filename: str
    mime_type: str
    text: str


class DocumentService:

    async def extract_document(
        self,
        *,
        filename: str,
        data: bytes,
    ) -> ParsedDocument:
        """
        Validate a document and extract its text.
        """

        kind = filetype.guess(data)

        if kind is None:
            raise ValueError("Unknown file type.")

        mime_type = kind.mime

        if mime_type not in SUPPORTED_MIMES:
            raise ValueError(
                f"Unsupported file type: {mime_type}"
            )

        if mime_type == "application/pdf":
            text = self._extract_pdf(data)

        elif (
            mime_type
            == "application/vnd.openxmlformats-officedocument.wordprocessingml.document"
        ):
            text = self._extract_docx(data)

        elif mime_type == "text/plain":
            text = self._extract_txt(data)

        else:
            raise ValueError("Unsupported document.")

        if not text.strip():
            raise ValueError(
                f"{filename} contains no readable text."
            )

        return ParsedDocument(
            filename=filename,
            mime_type=mime_type,
            text=text,
        )

    def _extract_pdf(
        self,
        data: bytes,
    ) -> str:

        pdf = fitz.open(
            stream=data,
            filetype="pdf",
        )

        try:
            pages: list[str] = []

            for page in pdf:
                text = page.get_text()

                if text.strip():
                    pages.append(text)

            return "\n".join(pages)

        finally:
            pdf.close()

    def _extract_docx(
        self,
        data: bytes,
    ) -> str:

        document = Document(BytesIO(data))

        paragraphs = [
            paragraph.text
            for paragraph in document.paragraphs
            if paragraph.text.strip()
        ]

        return "\n".join(paragraphs)

    def _extract_txt(
        self,
        data: bytes,
    ) -> str:

        return data.decode(
            "utf-8",
            errors="ignore",
        )


document_service = DocumentService()