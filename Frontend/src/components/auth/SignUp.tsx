import React, { useState } from "react";
import type { SignUp } from "../../types/auth";
import { signUp } from "../../services/auth.service";
import { useNavigate } from "react-router-dom";

export const SignUpForm: React.FC = () => {
  const navigate = useNavigate()
  const [formData, setFormData] = useState<SignUp>({
    name: "",
    mail: "",
    password: "",
  });

  const [error, setError] = useState<string | null>(null);
  const [isLoading, setIsLoading] = useState<boolean>(false);
  const [isSuccess, setIsSuccess] = useState<boolean>(false);

  // Tracks typing changes and maintains type safety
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
      const { data, error } = await signUp(formData.name,formData.mail, formData.password);

      if (error) {
        throw error;
      }
      if (data) {
        console.log(data)
        navigate("/chat")
      }
      

      setIsSuccess(true);
    } catch (err: any) {
      setError(err.message);
    } finally {
      setIsLoading(false);
    }
  };

  if (isSuccess) {
    return <div className="success-msg">Account created successfully!</div>;
  }


  return (
    <form onSubmit={handleSubmit} className="signup-form">
      <h2>Create Account</h2>

      {error && (
        <div className="error-msg" style={{ color: "red" }}>
          {error}
        </div>
      )}

      <div className="form-group">
        <input
          id="name"
          type="text"
          name="name"
          value={formData.name}
          onChange={handleChange}
          required
        />
        <label htmlFor="name">username</label>
      </div>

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
          type="text"
          name="password"
          value={formData.password}
          onChange={handleChange}
          required
        />
        <label htmlFor="password">Password</label>
      </div>

      <button type="submit" disabled={isLoading}>
        {isLoading ? "Creating Account..." : "Sign Up"}
      </button>
    </form>
  );
};
