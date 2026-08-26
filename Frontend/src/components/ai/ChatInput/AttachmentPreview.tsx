import React from "react";
import {
  File,
  FileText,
  FileImage,
  FileArchive,
  FileSpreadsheet,
  X,
} from "lucide-react";
import Button from "../../common/Button";

interface AttachmentPreviewProps {
  attachments: File[];
  onRemove?: (index: number) => void;
  readonly?: boolean

}

const truncateFileName = (name: string, max = 24) => {
  if (name.length <= max) return name;

  const dotIndex = name.lastIndexOf(".");

  if (dotIndex === -1) {
    return `${name.slice(0, max)}...`;
  }

  const extension = name.slice(dotIndex);
  const baseName = name.slice(0, dotIndex);

  return `${baseName.slice(0, max)}...${extension}`;
};

const getFileIcon = (file: File) => {
  const type = file.type;

  if (type.startsWith("image/")) {
    return <FileImage />;
  }

  if (type === "application/pdf") {
    return <FileText />;
  }

  if (
    type.includes("sheet") ||
    file.name.endsWith(".xlsx") ||
    file.name.endsWith(".csv")
  ) {
    return <FileSpreadsheet  />;
  }

  if (
    file.name.endsWith(".zip") ||
    file.name.endsWith(".rar") ||
    file.name.endsWith(".7z")
  ) {
    return <FileArchive />;
  }

  return <File/>;
};

export const AttachmentPreview: React.FC<AttachmentPreviewProps> = ({
  attachments,
  onRemove,
  readonly = false
}: AttachmentPreviewProps) => {
  if (!attachments.length) return null;

  return (
    <>
      <div
      >
        {attachments.map((file, index) => (
          <div
            key={`${file.name}-${file.lastModified}-${index}`}
          >
            {getFileIcon(file)}

            <span        
              title={file.name}
            >
              {truncateFileName(file.name)}
            </span>
            {!readonly && onRemove && (
              <Button icon={X} iconSize={15} onClick={() => onRemove(index)} />
            )}
          </div>
        ))}
      </div>
    </>
  );
};
