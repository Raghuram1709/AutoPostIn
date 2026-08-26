import React, { useRef } from "react";

interface FileUploadProps {
  accept?: string;
  multiple?: boolean;
  onSelect: (files: File[]) => void;
  children: (openPicker: () => void) => React.ReactNode;
}

export const FileUpload: React.FC<FileUploadProps> = ({
  accept,
  multiple = true,
  onSelect,
  children,
}) => {
  const inputRef = useRef<HTMLInputElement>(null);

  const openPicker = () => {
    inputRef.current?.click();
  };

  const handleChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    const files = e.target.files;

    if (!files) return;

    onSelect(Array.from(files));

    e.target.value = "";
  };

  return (
    <>
      <input
        ref={inputRef}
        hidden
        type="file"
        accept={accept}
        multiple={multiple}
        onChange={handleChange}
      />

      {children(openPicker)}
    </>
  );
};
