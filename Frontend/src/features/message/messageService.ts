import { apiFetch } from "../../services/axiosInstance";

interface StreamMessageParams {
  conversationId: string;
  message: string;
  attachments: File[];
}

export const messageService = {
  async streamMessage(
    { conversationId, message, attachments }: StreamMessageParams,
    onChunk: (chunk: string) => void,
  ) { 
    console.log("message service called..")
    const formData = new FormData();

    formData.append("conversation_id", conversationId);
    formData.append("message", message);

    attachments.forEach((file) => {
      formData.append("attachments", file);
    });
    console.log(formData);
    console.log("Sending body:", formData);

    for (const [key, value] of formData.entries()) {
      console.log(key, value);
    }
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

    while (true) {
      const { value, done } = await reader.read();

      if (done) {
        break;
      }
      console.log(decoder.decode(value));
      onChunk(decoder.decode(value));
    }
  },
};
