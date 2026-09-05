// features/message/messageSlice.ts

import { createSlice, type PayloadAction } from "@reduxjs/toolkit";
import type { Message, MessageState } from "./messageTypes";

const initialState: MessageState = {
  messages: [],
  loading: false,
  streaming: false,
  error: null,
};

const messageSlice = createSlice({
  name: "message",
  initialState,
  reducers: {
    setMessages(state, action: PayloadAction<Message[]>) {
      state.messages = action.payload;
    },

    clearMessages(state) {
      state.messages = [];
    },

    addUserMessage(state, action: PayloadAction<Message>) {
      state.messages.push(action.payload);
    },

    addAssistantMessage(state, action: PayloadAction<Message>) {
      state.messages.push(action.payload);
    },

    appendAssistantChunk(
      state,
      action: PayloadAction<{
        id: string;
        chunk: string;
      }>,
    ) {
      const message = state.messages.find((m) => m.id === action.payload.id);

      if (message) {
        message.content += action.payload.chunk;
      }
    },

    setMessageLoading(state, action: PayloadAction<boolean>) {
      state.loading = action.payload;
    },

    setStreaming(state, action: PayloadAction<boolean>) {
      state.streaming = action.payload;
    },

    setMessageError(state, action: PayloadAction<string | null>) {
      state.error = action.payload;
    },
    setGeneratedPost(
      state,
      action: PayloadAction<{
        id: string;
        content: string;
        hashtags: string[];
      }>,
    ) {
      const message = state.messages.find(
        (message) => message.id === action.payload.id,
      );

      if (!message) {
        return;
      }

      message.type = "generated_post";

      message.content = action.payload.content;

      message.hashtags = action.payload.hashtags;
    },
  },
});

export const {
  setMessages,
  clearMessages,
  addUserMessage,
  addAssistantMessage,
  appendAssistantChunk,
  setMessageLoading,
  setStreaming,
  setMessageError,
  setGeneratedPost
} = messageSlice.actions;

export default messageSlice.reducer;
