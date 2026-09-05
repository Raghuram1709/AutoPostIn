// features/conversation/conversationThunk.ts

import type { AppDispatch, RootState } from "../../store/store";
import { clearMessages } from "../message/messageSlice";
import { conversationService } from "./conversationService";

import {
  addConversation,
  removeConversation,
  setActiveConversationCode,
  setConversationError,
  setConversationLoading,
  setConversations,
  setActiveConversation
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

export const loadConversation = (conversationCode: string) => async (dispatch: AppDispatch) => {
  dispatch(setConversationLoading(true));
  dispatch(setConversationError(null));
  dispatch(setActiveConversationCode(conversationCode));


  try {
    const data = await conversationService.getConversation(conversationCode);
    console.log("conversation in load conversation: ", data)
    dispatch(
      setActiveConversation({
        id: data.id,
        user_id: data.user_id,
        code: data.code,
        title: data.title,
        attachments: data.attachments,
      }),
    );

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
    console.log("conversation inside conversation thunk after creating the conversation: ",conversation)
    dispatch(addConversation(conversation));
    console.log("conversation code in conversation thunk:", conversation.code)
    dispatch(setActiveConversationCode(conversation.code));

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
