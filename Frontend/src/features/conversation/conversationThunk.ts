// features/conversation/conversationThunk.ts

import type { AppDispatch, RootState } from "../../store/store";
import { clearMessages } from "../message/messageSlice";
import { conversationService } from "./conversationService";

import {
  addConversation,
  removeConversation,
  setActiveConversation,
  setConversationError,
  setConversationLoading,
  setConversations,
} from "./conversationSlice";

export const loadConversations = () => async (dispatch: AppDispatch) => {
  dispatch(setConversationLoading(true));
  dispatch(setConversationError(null));

  try {
    const conversations = await conversationService.getConversations();

    dispatch(setConversations(conversations));
  } catch (error) {
    dispatch(
      setConversationError(
        error instanceof Error ? error.message : "Something went wrong.",
      ),
    );
  } finally {
    dispatch(setConversationLoading(false));
  }
};

export const createConversation = () => async (
    dispatch: AppDispatch,
    _getState: () => RootState
) => {
  dispatch(setConversationLoading(true));
  dispatch(setConversationError(null));

  try {
    const conversation = await conversationService.createConversation();
    console.log(conversation)
    dispatch(addConversation(conversation));

    dispatch(setActiveConversation(conversation.id));

    return conversation;
  } catch (error) {
    dispatch(
      setConversationError(
        error instanceof Error ? error.message : "Something went wrong.",
      ),
    );

    throw error;
  } finally {
    dispatch(setConversationLoading(false));
  }
};

export const deleteConversation =
  (conversationId: string) => async (dispatch: AppDispatch) => {
    dispatch(setConversationLoading(true));
    dispatch(setConversationError(null));

    try {
      await conversationService.deleteConversation(conversationId);

        dispatch(removeConversation(conversationId));
        dispatch(clearMessages())
    } catch (error) {
      dispatch(
        setConversationError(
          error instanceof Error ? error.message : "Something went wrong.",
        ),
      );
    } finally {
      dispatch(setConversationLoading(false));
    }
  };
