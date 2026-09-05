import { apiFetch } from "../../services/axiosInstance";

export const loadDraftAPI = async () => {
  const response = await apiFetch("/drafts", { method: "GET" });

  if (!response.ok) {
    throw new Error("Failed to load conversations.");
  }

  const data = await response.json();
  return data;
};
