import { useEffect, useRef } from "react";
import { useAppSelector } from "../../store/hooks";
import { AIMessage } from "./AIMessage";
import { UserMessage } from "./UserMessage";
import '../../styles/chatmessage.css'
export const ChatMessages = () => {
  const messages = useAppSelector((state) => state.message.messages);

  const containerRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    const container = containerRef.current;

    if (!container) return;

    container.scrollTop = container.scrollHeight;
  }, [messages]);

  return (
    <div ref={containerRef} className="chat-container">
      <div className="">
        {messages.map((message) =>
          message.role === "user" ? (
            <UserMessage key={message.id} message={message.content} />
          ) : (
            <AIMessage key={message.id} message={message} />
          ),
        )}
      </div>
    </div>
  );
};