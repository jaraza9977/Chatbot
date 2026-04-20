import React, { useEffect, useRef } from "react";
import Message from "./Message";

export default function ChatWindow({ messages, loading }) {
  const bottomRef = useRef(null);

  useEffect(() => {
    bottomRef.current?.scrollIntoView({ behavior: "smooth" });
  }, [messages, loading]);

  return (
    <div className="chat-window">
      {messages.length === 0 && (
        <div className="empty-state">Send a message to start chatting 👋</div>
      )}
      {messages.map((msg, i) => (
        <Message key={i} from={msg.from} text={msg.text} />
      ))}
      {loading && (
        <div className="message bot">
          <div className="bubble typing">
            <span /><span /><span />
          </div>
        </div>
      )}
      <div ref={bottomRef} />
    </div>
  );
}
