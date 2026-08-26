import React from "react";
import type { LucideIcon } from "lucide-react";

import Button from "../../common/Button";

interface AttachmentMenuItemProps {
  icon: LucideIcon;
  label: string;
  onClick?: () => void;
}

export const AttachmentMenuItem: React.FC<AttachmentMenuItemProps> = ({
  icon: Icon,
  label,
  onClick,
}) => {
  return (
    <li className="attachment-menu-list">
      <Button icon={Icon} label={label} variant="attachment-list-btn" onClick={onClick} iconSize={20} />
    </li>
  );
};
