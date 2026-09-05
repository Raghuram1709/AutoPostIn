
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

    const data = await response.json();
    return data
  },

  async getConversation(conversationCode: string): Promise<Conversation> {
    console.log("loading conversation....")
    const response = await apiFetch(`/conversation/${conversationCode}/messages`, {
      method:'GET'
    });
    
    if (!response.ok) {
      throw new Error("Failed to load conversations.");
    }

    const data = await response.json();
    console.log("loaded data:", data)
    return data
  },
  
  async createConversation(): Promise<Conversation> {
    const response = await apiFetch("/conversation", {
      method: 'POST'
    })
    
    if (!response.ok) {
      throw new Error("Failed to create conversation.");
    }

    const data = await response.json();
    console.log("create con respone: ", data);
    return data;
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
