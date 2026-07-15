import React from "react";
import { useState } from "react";
import { useDispatch, useSelector } from "react-redux";
import { chatWithAgent } from "../features/interactions/interactionSlice";

export default function ChatBox() {
  const dispatch = useDispatch();
  const [message, setMessage] = useState("");
  const response = useSelector((state) => state.interactions.chatResponse);

  const handleSend = () => {
    dispatch(chatWithAgent(message));
    setMessage("");
  };

  return (
    <div className="chat-box">
      <textarea value={message} onChange={(e) => setMessage(e.target.value)} placeholder="Describe interaction..." />
      <button onClick={handleSend}>Send</button>
      {response && <div className="chat-response">AI: {response}</div>}
    </div>
  );
}
