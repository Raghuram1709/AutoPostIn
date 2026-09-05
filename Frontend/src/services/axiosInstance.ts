import { supabase } from "../lib/supabase";

const BASE_URL = import.meta.env.VITE_API_URL || "http://localhost:8000";

export async function apiFetch(
  path: string,
  init: RequestInit = {},
): Promise<Response> {
  try {
    const {
      data: { session },
    } = await supabase.auth.getSession();

    console.log("Session:", session);

    const headers = new Headers(init.headers);

    if (!headers.has("Content-Type") && !(init.body instanceof FormData)) {
      headers.set("Content-Type", "application/json");
    }

    if (session?.access_token) {
      headers.set("Authorization", `Bearer ${session.access_token}`);
    }
    
    const response = await fetch(`${BASE_URL}${path}`, {
      ...init,
      headers,
    });

    console.log("Response status:", response.status);
    console.log("Response OK:", response.ok);

    if (response.status === 401) {
      console.error("Unauthorized response from backend");

      await supabase.auth.signOut();

      throw new Error("Unauthorized");
    }

    return response;
  } catch (error) {
    console.error("apiFetch error:", error);

    throw error;
  }
}
