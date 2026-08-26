import { ChatMessages } from "../components/ai/ChatMessages";
import { ChatInput } from "../components/ai/ChatInput/ChatInput";
import { useAppSelector } from "../store/hooks";

const AIChat = () => {

  const { isAuthenticated } = useAppSelector((state) => state.auth);
  console.log(isAuthenticated)
  if (isAuthenticated) console.log("user is authenticated")
  return (
    <div>
      {/* Messages */}
      <div>
        <ChatMessages />
      </div>

      {/* Input */}
      <div>
        <ChatInput />

      </div>
    </div>
  );
};

export default AIChat;
