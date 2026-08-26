import { signOut } from "../../services/auth.service";
import type { AppDispatch } from "../../store/store";
import { verifyUser } from "./authAPI";
import { logout, authFailure, authStart, authSuccess } from "./authSlice";

export const initializeUser = () => async (dispatch: AppDispatch) => {
  try {
    console.log("initializeUser started");

    dispatch(authStart());

    const user = await verifyUser();

    console.log("initializeUser received user:", user);

    dispatch(authSuccess(user));

    console.log("authSuccess dispatched");
  } catch (error: any) {
    console.error("initializeUser error:", error);

    dispatch(authFailure(error?.message || "Failed to initialize user"));
  }
};

export const logoutUser = () => async (dispatch: AppDispatch) => {
  try {
    await signOut();

    dispatch(logout());
  } catch (error: any) {
    console.error("logout error:", error);

    dispatch(authFailure(error?.message || "Failed to logout"));
  }
};
