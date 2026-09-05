export type MessageType = "message" | "generated_post";

export interface Message {
  id: string;
  role: "user" | "assistant";
  type?: MessageType;
  content: string;
  hashtags?: string[];
}

export interface MessageEvent {
  type: "message";
  content: string;
}

export interface GeneratedPostEvent {
  type: "generated_post";
  content: string;
  hashtags: string[];
}

export type StreamEvent = MessageEvent | GeneratedPostEvent;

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
  id: string ;
  name: string;
  url: string;
  mimeType: string;
  size: number;
}
