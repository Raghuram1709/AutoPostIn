import { useEffect, useState } from "react";
import type { Session } from "@supabase/supabase-js";

import { AuthContext } from "../context/AuthContext";
import { getSession, onAuthStateChange } from "../services/auth.service";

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
    let mounted = true;

    const initializeAuth = async () => {
      try {
        const {
          data: { session },
        } = await getSession();

        if (!mounted) return;

        console.log("Initial session:", session);

        setSession(session);

        // User is already logged in
        if (session) {
          await dispatch(initializeUser());
        }
      } catch (error) {
        console.error("Failed to initialize authentication:", error);

        if (mounted) {
          setSession(null);
        }
      } finally {
        if (mounted) {
          setLoading(false);
        }
      }
    };

    initializeAuth();

    const {
      data: { subscription },
    } = onAuthStateChange(async (event, session) => {
      if (!mounted) return;

      console.log("Auth event:", event);

      setSession(session);

      if (event === "SIGNED_IN" && session) {
        await dispatch(initializeUser());
      }

      if (event === "SIGNED_OUT") {
        dispatch(logout());
      }
    });

    return () => {
      mounted = false;
      subscription.unsubscribe();
    };
  }, [dispatch]);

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
