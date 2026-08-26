
import { apiFetch } from "../../services/axiosInstance";
import type { Conversation } from "./conversationTypes";

const BASE_URL = "http://localhost:8000";

export const conversationService = {
  async getConversations(): Promise<Conversation[]> {
    const response = await apiFetch("/conversation", {
      method:'GET'
    });
    console.log(await response.json())

    if (!response.ok) {
      throw new Error("Failed to load conversations.");
    }

    return await response.json();
  },

  async createConversation(): Promise<Conversation> {
    const response = await apiFetch("/conversation", {
      method: 'POST'
    })
    
    if (!response.ok) {
      throw new Error("Failed to create conversation.");
    }

    return await response.json();
  },

  async deleteConversation(id: string): Promise<void> {
    const response = await fetch(`${BASE_URL}/conversations/${id}`, {
      method: "DELETE",
    });

    if (!response.ok) {
      throw new Error("Failed to delete conversation.");
    }
  },
};
