import { apiFetch } from "../../services/axiosInstance";

export const verifyUser = async () => {
  try {
    console.log("verifyUser started");

    const response = await apiFetch("/auth/me", {
      method: "GET",
    });

    console.log("verifyUser response:", response);

    const data = await response.json();

    console.log("verifyUser data:", data);

    if (!response.ok) {
      throw new Error(data?.detail || data?.message || "Failed to verify user");
    }

    return data;
  } catch (error) {
    console.error("verifyUser error:", error);

    throw error;
  }
};
