import { AttachmentPreview } from "./ChatInput/AttachmentPreview";
import { useChatInput } from "./ChatInput/hooks/useChatInput";

interface Props {
  message: string;
}

export const UserMessage = ({ message }: Props) => {
  const {attachments} = useChatInput()
  return (
    <div className="flex justify-end">
      <AttachmentPreview attachments={attachments} readonly/>
      <div
        className="
          max-w-[80%]
          rounded-full
          bg-accent
          px-5
          py-3
          text-white
          shadow-card
          font-heading
        "
      >
        {message}
      </div>
    </div>
  );
};