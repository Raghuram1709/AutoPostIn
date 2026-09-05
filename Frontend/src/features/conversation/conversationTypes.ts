import {type Message } from "../message/messageTypes";

export interface Conversation {
  id: string;
  user_id: string;
  code: string;
  title: string | null;
  attachments: unknown[];
}

export interface ConversationResponse extends Conversation {
  messages: Message[];
}

export interface ConversationState {
  conversations: Conversation[];

  activeConversation: Conversation | null;

  activeConversationCode: string | null;

  loading: boolean;

  error: string | null;
}
