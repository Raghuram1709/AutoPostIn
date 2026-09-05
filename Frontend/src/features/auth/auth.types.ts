export interface User {
  id: string 
  username: string
  email: string
}

export interface authState {
  user: User | null;
  isAuthenticated: boolean
  loading: boolean;
  error: string | null;
}