import React from "react";

import { Paperclip, FolderOpen, FileText } from "lucide-react";
import { FileUpload } from "./FileUpload";
import { AttachmentMenuItem } from "./AttachmentMenuItem";

interface AttachmentMenuProps {
  open: boolean;
  onFilesSelected: (files: File[]) => void;
  // onRoadmapsClick: () => void;
  onDraftsClick: () => void;
}

export const AttachmentMenu: React.FC<AttachmentMenuProps> = ({
  open,
  onFilesSelected,
  // onRoadmapsClick,
  onDraftsClick,
}) => {
  return (
    <div>
      {open && (
        <ul className="attachment-menu">
          <FileUpload accept=".pdf,.doc,.docx,.jpg,.png" onSelect={onFilesSelected}>
            {(openPicker) => (
              <AttachmentMenuItem
                icon={Paperclip}
                label="Upload File"
                onClick={openPicker}
              />
            )}
          </FileUpload>

          {/* <AttachmentMenuItem
            icon={FolderOpen}
            label="Roadmaps"
            onClick={onRoadmapsClick}
          /> */}

          <AttachmentMenuItem
            icon={FileText}
            label="Drafts"
            onClick={onDraftsClick}
          />
        </ul>
      )}
    </div>
  );
};
