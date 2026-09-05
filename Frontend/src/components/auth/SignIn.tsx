import React, { useState } from "react";
import type { SignIn } from "../../types/auth";
import { signIn } from "../../services/auth.service";
import { EyeClosed, Eye } from "lucide-react";
import {useNavigate } from "react-router-dom";


export const SignInForm: React.FC = () => {
  const navigate = useNavigate()
  const [show, setShow] = useState(false)
  const [formData, setFormData] = useState<SignIn>({
    mail: "",
    password: "",
  });

  const [error, setError] = useState<string | null>(null);
  const [isLoading, setIsLoading] = useState<boolean>(false);
  const [isSuccess, setIsSuccess] = useState<boolean>(false);

  const handleChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    const { name, value } = e.target;
    setFormData((prev) => ({
      ...prev,
      [name]: value,
    }));
  };

  const handleSubmit = async (e: React.SubmitEvent<HTMLFormElement>) => {
    e.preventDefault();

    setError(null);
    setIsLoading(true);

    try {
      const { data, error } = await signIn(formData.mail, formData.password);
      // console.log(data)
      if (error) {
        console.log("error occured")
        throw error;
      }
      if (data) {
        navigate("/chat")
      }
      // console.log("Login data:",data);
      setIsSuccess(true);
    } catch (err: any) {
      setError(err.message);
    } finally {
      setIsLoading(false);
    }
  };

  if (isSuccess) {
    return <div className="success-msg">Login success!</div>;
  }

  return (
    <form onSubmit={handleSubmit} className="signup-form">
      <h2>Login</h2>

      {error && (
        <div className="error-msg" style={{ color: "red" }}>
          {error}
        </div>
      )}

      <div className="form-group">
        <input
          id="mail"
          type="email"
          name="mail"
          value={formData.mail}
          onChange={handleChange}
          required
        />

        <label htmlFor="mail">Email</label>
      </div>

      <div className="form-group">
        <input
          id="password"
          type={show ? "text" : "password"}
          name="password"
          value={formData.password}
          onChange={handleChange}
          required
        />
        <button type = "button" onClick={() => setShow(prev => !prev)}>
          {show ? <Eye /> : <EyeClosed />}
        </button>
        <label htmlFor="password">Password</label>
      </div>

      <button type="submit" disabled={isLoading}>
        {isLoading ? "signing...." : "Sign In"}
      </button>
    </form>
  );
};
