import { createSlice, type PayloadAction } from "@reduxjs/toolkit";
import type { Drafts, DraftsState } from "./DraftsTypes";
const initialState: DraftsState = {
  drafts: [],
  activeDraftId: null,
  loading: false,
  error: null,
};

const draftSlice = createSlice({
  name: "draft",
  initialState,
  reducers: {
    setDrafts(state, action: PayloadAction<Drafts[]>) {
      state.drafts = action.payload;
    },
    setDraftError(state, action: PayloadAction<string | null>) {
      state.error = action.payload;
      },
      setDraftLoading(state, action: PayloadAction<boolean>) {
        state.loading = action.payload
    }
  },
});

export const { setDrafts, setDraftError, setDraftLoading } = draftSlice.actions;

export default draftSlice.reducer;
