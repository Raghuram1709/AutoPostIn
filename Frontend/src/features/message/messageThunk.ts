import type { AppDispatch, RootState } from "../../store/store";
import type { SendMessagePayload } from "./messageTypes";

import {
  addAssistantMessage,
  addUserMessage,
  appendAssistantChunk,
  setMessageError,
  setMessageLoading,
  setStreaming,
  setGeneratedPost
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

      let conversationCode = getState().conversation.activeConversationCode;
      console.log("conversation code inside msg thunk:", conversationCode);
      if (!conversationCode) {
        const conversation = await createConversation()(dispatch, getState);
        conversationCode = conversation.code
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
          conversationCode,
          message,
          attachments,
        },

        (event) => {
          if (event.type === "message") {
            dispatch(
              appendAssistantChunk({
                id: assistantMessageId,
                chunk: event.content,
              }),
            );

            return;
          }

          if (event.type === "generated_post") {
            dispatch(
              setGeneratedPost({
                id: assistantMessageId,
                content: event.content,
                hashtags: event.hashtags,
              }),
            );

            return;
          }
        },
      );
      return conversationCode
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
