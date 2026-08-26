import type { AppDispatch, RootState } from "../../store/store";

import type { SendMessagePayload } from "./messageTypes";

import {
  addAssistantMessage,
  addUserMessage,
  appendAssistantChunk,
  setMessageError,
  setMessageLoading,
  setStreaming,
} from "./messageSlice";

import { messageService } from "./messageService";

import { createConversation } from "../conversation/conversationThunk";

export const sendMessage =
  ({ message, attachments }: SendMessagePayload) =>
    async (dispatch: AppDispatch, getState: () => RootState) => {
    const userMessageId = crypto.randomUUID();
    const assistantMessageId = crypto.randomUUID();

    
    dispatch(setMessageError(null));
    dispatch(setMessageLoading(true));

    try {
      //--------------------------------------------------
      // Ensure conversation exists
      //--------------------------------------------------

      let conversationId = getState().conversation.activeConversationId;

      if (!conversationId) {
        const conversation = await createConversation()(dispatch, getState);

        conversationId = conversation.id;
      }

      dispatch(
        addUserMessage({
          id: userMessageId,
          role: "user",
          content: message,
        }),
      );


    dispatch(
      addAssistantMessage({
        id: assistantMessageId,
        role: "assistant",
        content: "",
      }),
    );

      //--------------------------------------------------
      // Ready to stream
      //--------------------------------------------------

      dispatch(setMessageLoading(false));
      dispatch(setStreaming(true));

      await messageService.streamMessage(
        {
          conversationId,
          message,
          attachments,
        },
        (chunk) => {
          dispatch(
            appendAssistantChunk({
              id: assistantMessageId,
              chunk,
            }),
          );
        },
      );
    } catch (error) {
      dispatch(
        setMessageError(
          error instanceof Error ? error.message : "Something went wrong.",
        ),
      );
    } finally {
      dispatch(setStreaming(false));
      dispatch(setMessageLoading(false));
    }
  };
