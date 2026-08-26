export interface Conversation {
  id: string;
  title: string;
  createdAt: string;
  updatedAt: string;
}

export interface ConversationState {
  conversations: Conversation[];

  activeConversationId: string | null;

  loading: boolean;

  error: string | null;
}
