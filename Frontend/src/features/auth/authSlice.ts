import { createSlice, type PayloadAction } from "@reduxjs/toolkit";
import type { authState, User } from "./auth.types";

const initialState: authState = {
  user: null,
  isAuthenticated: false,
  loading: false,
  error: null,
};

const authSlice = createSlice({
  name: "auth",
  initialState,
  reducers: {
    authStart: (state) => {
      state.loading = true
      state.error = null
    },
    authSuccess: (state, action: PayloadAction<User>) => {
      state.user = action.payload
      state.isAuthenticated = true
      state.loading = false
      state.error = null
    },
    authFailure: (state, action: PayloadAction<string>) => {
      state.user = null
      state.isAuthenticated = false
      state.loading = false
      state.error = action.payload
    },
    logout: (state) => {
      state.user = null
      state.loading = false
      state.error = null
      state.isAuthenticated = false
    }
  },
});

export const {
  authStart,
  authSuccess, 
  authFailure,
  logout
} = authSlice.actions;

export default authSlice.reducer;