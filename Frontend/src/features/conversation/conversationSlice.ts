import { createSlice, type PayloadAction } from "@reduxjs/toolkit";
import type { Conversation, ConversationState } from "./conversationTypes";

const initialState: ConversationState = {
  conversations: [],
  activeConversationId: null,
  loading: false,
  error: null,
};

const conversationSlice = createSlice({
  name: "conversation",
  initialState,
  reducers: {
    setConversations(state, action: PayloadAction<Conversation[]>) {
      state.conversations = action.payload;
    },

    addConversation(state, action: PayloadAction<Conversation>) {
      state.conversations.unshift(action.payload);
    },

    updateConversation(state, action: PayloadAction<Conversation>) {
      const index = state.conversations.findIndex(
        (c) => c.id === action.payload.id,
      );

      if (index !== -1) {
        state.conversations[index] = action.payload;
      }
    },

    removeConversation(state, action: PayloadAction<string>) {
      state.conversations = state.conversations.filter(
        (c) => c.id !== action.payload,
      );

      if (state.activeConversationId === action.payload) {
        state.activeConversationId = null;
      }
    },

    setActiveConversation(state, action: PayloadAction<string | null>) {
      state.activeConversationId = action.payload;
    },

    setConversationLoading(state, action: PayloadAction<boolean>) {
      state.loading = action.payload;
    },

    setConversationError(state, action: PayloadAction<string | null>) {
      state.error = action.payload;
    },

    clearConversations(state) {
      state.conversations = [];
      state.activeConversationId = null;
    },
  },
});

export const {
  setConversations,
  addConversation,
  updateConversation,
  removeConversation,
  setActiveConversation,
  setConversationLoading,
  setConversationError,
  clearConversations,
} = conversationSlice.actions;

export default conversationSlice.reducer;
