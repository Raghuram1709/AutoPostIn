import { useEffect, useState } from "react";
import { AuthContext } from "../context/AuthContext";
import { getSession, onAuthStateChange } from "../services/auth.service";
import type { Session } from "@supabase/supabase-js";
import { initializeUser } from "../features/auth/authThunk";
import { logout } from "../features/auth/authSlice";
import { useAppDispatch } from "../store/hooks";
interface Props {
  children: React.ReactNode;
}

export default function AuthProvider({ children }: Props) {
  const dispatch = useAppDispatch();
  const [session, setSession] = useState<Session | null>(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    async function initialize() {
      const {
        data: { session },
      } = await getSession();
      console.log("Authprovider response:", session);
      if (session) {
        await dispatch(initializeUser());
      }
      setSession(session);
      setLoading(false);
    }
    initialize();
    const {
      data: { subscription },
    } = onAuthStateChange((event, session) => {
      setSession(session);

      if (event === "SIGNED_IN" && session) {
        console.log(event);
        dispatch(initializeUser());
      }

      if (event === "SIGNED_OUT") {
        console.log(event);
        dispatch(logout());
      }
    });

    return () => subscription.unsubscribe();
  }, []);

  return (
    <AuthContext.Provider
      value={{
        session,
        loading,
      }}
    >
      {children}
    </AuthContext.Provider>
  );
}
