import { type LucideIcon } from "lucide-react";
type BtnType = "submit" | "reset" | "button";
interface ButtonProps {
  type?: BtnType;
  label?: string;
  variant?: string;
  icon?: LucideIcon;
  iconSize?: number;
  onClick?: () => void;
  disabled?: boolean;
  color?: string
}
const Button = ({
  type = "button",
  label,
  variant,
  icon: Icon,
  iconSize,
  onClick,
  disabled,
  color
}: ButtonProps) => {
  return (
    <button
      type={type}
      disabled={disabled}
      className={variant ? variant : "btn"}
      onClick={onClick}
    >
      {Icon && <Icon size={iconSize} color={color} />}
      {label}
    </button>
  );
};

export default Button;
