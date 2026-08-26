import React, { useState } from "react";
import { Plus } from "lucide-react";

import { AttachmentMenu } from "./AttachmentMenu";
import Button from "../../common/Button";

interface AttachmentButtonProps {
  onFilesSelected: (files: File[]) => void;
  onRoadmapsClick: () => void;
  onDraftsClick: () => void;
}

export const AttachmentButton: React.FC<AttachmentButtonProps> = ({
  onFilesSelected,
  // onRoadmapsClick,
  onDraftsClick,
}) => {
  const [open, setOpen] = useState(false);

  const toggleMenu = () => {
    setOpen((prev) => !prev);
  };

  const handleFilesSelected = (files: File[]) => {
    onFilesSelected(files);
    setOpen(false);
  };

  // const handleRoadmapsClick = () => {
  //   onRoadmapsClick();
  //   setOpen(false);
  // };

  const handleDraftsClick = () => {
    onDraftsClick();
    setOpen(false);
  };

  return (
    <>
      <Button onClick={toggleMenu} icon={Plus} iconSize={25} variant="attachment-btn"/>
      <AttachmentMenu
        open={open}
        onFilesSelected={handleFilesSelected}
        // onRoadmapsClick={handleRoadmapsClick}
        onDraftsClick={handleDraftsClick}
      />
    </>
  );
};
