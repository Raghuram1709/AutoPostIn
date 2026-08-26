import { AttachmentButton } from "./AttachmentButton";
import { AttachmentPreview } from "./AttachmentPreview";
import { MessageInput } from "./MessageInput";
import { useChatInput } from "./hooks/useChatInput";
import Button from "../../common/Button";
import { Send } from "lucide-react";
import "../../../styles/chatinput.css"

export const ChatInput = () => {
  const {
    message,
    attachments,
    disabled,

    setMessage,

    handleSend,
    handleFilesSelected,
    removeAttachment,
    handleRoadmapsClick,
    handleDraftsClick,
  } = useChatInput();

  return (
    <div className="chat-input-container"
    >
      <AttachmentPreview
        attachments={attachments}
        onRemove={removeAttachment}
      />

      <div
        className="chat-input"
      >
        <AttachmentButton
          onFilesSelected={handleFilesSelected}
          onRoadmapsClick={handleRoadmapsClick}
          onDraftsClick={handleDraftsClick}
        />

        <MessageInput
          value={message}
          onChange={setMessage}
          onSend={handleSend}
        />

        <Button disabled={disabled} onClick={handleSend} variant="send-btn"  icon={Send}/>
      </div>
    </div>
  );
};
