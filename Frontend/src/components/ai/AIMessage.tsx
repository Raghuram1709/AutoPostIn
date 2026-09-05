
import type { Message } from "../../features/message/messageTypes";

interface Props {
  message: Message;
}

export const AIMessage = ({ message }: Props) => {
  const isGeneratedPost = message.type === "generated_post"
  return (
    <div className="ai-message">
      <div
        className="ai-content"
      >
        {message.content}
      </div>

      {isGeneratedPost && (
        <div className="action-btns">
          <button onClick={() => console.log("saved to drafts")}>save</button>
          <button>post</button>
        </div>
      )}
    </div>
  );
};