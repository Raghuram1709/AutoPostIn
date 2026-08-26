// features/message/messageTypes.ts

export interface Message {
  id: string;
  role: "user" | "assistant";
  content: string;
}

export interface MessageState {
  messages: Message[];

  loading: boolean;

  streaming: boolean;

  error: string | null;
}

export interface SendMessagePayload {
  message: string;

  attachments: File[];
}

export interface AttachmentMetadata {
  id: string;
  name: string;
  url: string;
  mimeType: string;
  size: number;
}
