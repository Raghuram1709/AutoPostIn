import { Navigate } from "react-router-dom";
import { useContext } from "react";

import { AuthContext } from "../context/AuthContext";

interface Props {
  children: React.ReactNode;
}

export default function ProtectedRoute({ children }: Props) {
  const { session, loading } = useContext(AuthContext);

  // Supabase is still restoring/checking the session.
  if (loading) {
    return <div>Checking authentication...</div>;
  }

  // Authentication check has finished and no session exists.
  if (!session) {
    return <Navigate to="/signin" replace />;
  }

  // User is authenticated.
  return children;
}
