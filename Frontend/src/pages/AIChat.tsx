import { ChatMessages } from "../components/ai/ChatMessages";
import { ChatInput } from "../components/ai/ChatInput/ChatInput";
import { useParams } from "react-router-dom";
import { useEffect } from "react";
import { loadConversation } from "../features/conversation/conversationThunk";
import { useAppDispatch } from "../store/hooks";

const AIChat = () => {
  const code = useParams();
  const dispatch = useAppDispatch()
  console.log(code.conversationCode)

  useEffect( () => {
    const getConversation = async () => {
      if (code.conversationCode) {
        await dispatch(loadConversation(code.conversationCode))
      }
    }
    getConversation();
  }, [code, dispatch])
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
