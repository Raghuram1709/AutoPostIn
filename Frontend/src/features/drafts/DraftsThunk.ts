import type { AppDispatch, RootState } from "../../store/store";
import { loadDraftAPI } from "./DraftsAPI";
import { setDrafts, setDraftError, setDraftLoading } from "./DraftsSlice";
export const loadDrafts = () => async (dispatch: AppDispatch) => {
    try {
        console.log(">>> loading Drafts from DB")
        const data = await loadDraftAPI();
        console.log(">>> loaded drafts data", data)
        
      } catch (error) {
        dispatch(
          setDraftError(
            error instanceof Error ? error.message : "Something went wrong.",
          ),
        );
      } finally {
        dispatch(setDraftLoading(false));
      }
}