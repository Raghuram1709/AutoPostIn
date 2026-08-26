import { configureStore } from "@reduxjs/toolkit";
import authReducer from "../features/auth/authSlice";
import conversationReducer from '../features/conversation/conversationSlice'
import messageReducer from '../features/message/messageSlice'
export const store = configureStore({
  reducer: {
    conversation: conversationReducer,
    message: messageReducer,
    auth: authReducer,
    // roadmap: roadmapReducer,
  },
});

// Types
export type RootState = ReturnType<typeof store.getState>;
export type AppDispatch = typeof store.dispatch;
