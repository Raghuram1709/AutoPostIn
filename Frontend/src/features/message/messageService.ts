import { apiFetch } from "../../services/axiosInstance";
import type { StreamEvent } from "./messageTypes";

interface StreamMessageParams {
  conversationCode: string;
  message: string;
  attachments: File[];
}

export const messageService = {
  async streamMessage(
    { conversationCode, message, attachments }: StreamMessageParams,
    onEvent: (event: StreamEvent) => void,
  ) {
    console.log("message service called..");

    const formData = new FormData();
    console.log("conversation code in frontend:", conversationCode);
    formData.append("conversation_code", conversationCode);

    formData.append("message", message);

    attachments.forEach((file) => {
      formData.append("attachments", file);
    });

    const response = await apiFetch("/chat", {
      method: "POST",
      body: formData,
    });

    if (!response.ok) {
      throw new Error("Failed to send message.");
    }

    if (!response.body) {
      throw new Error("Streaming not supported.");
    }

    const reader = response.body.getReader();
    const decoder = new TextDecoder();

    let buffer = "";

    while (true) {
      const { value, done } = await reader.read();

      if (done) {
        break;
      }

      buffer += decoder.decode(value, {
        stream: true,
      });

      const lines = buffer.split("\n");

      // Keep incomplete line
      buffer = lines.pop() ?? "";

      for (const line of lines) {
        if (!line.trim()) {
          continue;
        }

        const event: StreamEvent = JSON.parse(line);

        

        onEvent(event);
      }
    }

    // Handle remaining buffered data
    if (buffer.trim()) {
      const event: StreamEvent = JSON.parse(buffer);

      onEvent(event);
    }
  },
};
