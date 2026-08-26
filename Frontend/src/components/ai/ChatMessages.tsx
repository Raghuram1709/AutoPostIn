import { useEffect, useRef } from "react";
import { useAppSelector } from "../../store/hooks";
import { AIMessage } from "./AIMessage";
import { UserMessage } from "./UserMessage";

export const ChatMessages = () => {
  const messages = useAppSelector((state) => state.message.messages);

  // Reference to the scrollable container
  const containerRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    const container = containerRef.current;

    if (!container) return;

    container.scrollTop = container.scrollHeight;
  }, [messages]);

  return (
    <div ref={containerRef} className="h-full overflow-y-auto">
      <div className="mx-auto flex w-full max-w-6xl flex-col gap-6 px-8 py-8 pb-48">
        {messages.map((message) =>
          message.role === "user" ? (
            <UserMessage key={message.id} message={message.content} />
          ) : (
            <AIMessage key={message.id} message={message.content} />
          ),
        )}
      </div>
    </div>
  );
};
