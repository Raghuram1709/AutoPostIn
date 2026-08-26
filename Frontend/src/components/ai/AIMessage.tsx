interface Props {
  message: string;
}

export const AIMessage = ({ message }: Props) => {
  return (
    <div className="flex justify-start">
      <div
        className="
          max-w-[900px]
          rounded-3xl
          bg-surface
          px-5
          py-3
          shadow-card
          font-body
        "
      >
        {message}
      </div>
    </div>
  );
};
