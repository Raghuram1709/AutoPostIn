import React from "react";

interface MessageInputProps {
  value: string;
  onChange: (value: string) => void;
  onSend: () => void;
}

export const MessageInput: React.FC<MessageInputProps> = ({
  value,
  onChange,
  onSend,
}) => {
  const handleKeyDown = (e: React.KeyboardEvent<HTMLInputElement>) => {
    if (e.key === "Enter" && !e.shiftKey) {
      e.preventDefault();
      onSend();
      onChange(" ")
    }
  };

  return (
    <input
      type="text"
      value={value}
      placeholder="Ask anything"
      onChange={(e) => onChange(e.target.value)}
      onKeyDown={handleKeyDown}
      className="message-input"
    />
  );
};
