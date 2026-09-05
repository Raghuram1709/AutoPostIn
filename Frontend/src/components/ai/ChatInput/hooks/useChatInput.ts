import { useState } from "react";
import { useAppDispatch } from "../../../../store/hooks";
import { sendMessage } from "../../../../features/message/messageThunk";
import { useNavigate } from "react-router-dom";

export const useChatInput = () => {
  const dispatch = useAppDispatch();
  const navigate = useNavigate();
  const [attachments, setAttachments] = useState<File[]>([]);
  const [message, setMessage] = useState("");

  const disabled = message.trim().length === 0;

  const handleSend = async () => {
    if (disabled) return;

    try {
     const conversationCode =  await dispatch(
        sendMessage({
          message,
          attachments,
        }),
      );
      if (conversationCode) {
        navigate(`/chat/${conversationCode}`)
      }

      setMessage("");
      setAttachments([]);
    } catch (error) {
      console.error(error);
    }
  };

  const handleFilesSelected = (files: File[]) => {
    setAttachments((prev) => [...prev, ...files]);
  };

  const removeAttachment = (index: number) => {
    setAttachments((prev) => prev.filter((_, i) => i !== index));
  };

  const handleRoadmapsClick = () => {
    console.log("Roadmaps");
  };

  const handleDraftsClick = () => {
    console.log("Drafts");
  };

  return {
    message,
    attachments,
    disabled,
    setMessage,
    handleSend,
    handleFilesSelected,
    removeAttachment,
    handleRoadmapsClick,
    handleDraftsClick,
  };
};
