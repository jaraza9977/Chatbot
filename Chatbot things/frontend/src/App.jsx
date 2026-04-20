import React, { useState, useRef } from "react";
import ChatWindow from "./components/ChatWindow";
import InputBar from "./components/InputBar";

const SYSTEM_PROMPT = { role: "system", content: "You are a helpful assistant." };

export default function App() {
  const [messages, setMessages] = useState([]);
  const [loading, setLoading] = useState(false);
  const historyRef = useRef([SYSTEM_PROMPT]);

  const sendMessage = async (text) => {
    const userMsg = { role: "user", content: text };
    historyRef.current = [...historyRef.current, userMsg];
    setMessages((prev) => [...prev, { from: "user", text }]);
    setLoading(true);

    try {
      const res = await fetch("/chat", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ messages: historyRef.current }),
      });
      const data = await res.json();
      const botMsg = { role: "assistant", content: data.reply };
      historyRef.current = [...historyRef.current, botMsg];
      setMessages((prev) => [...prev, { from: "bot", text: data.reply }]);
    } catch {
      setMessages((prev) => [...prev, { from: "bot", text: "Something went wrong. Try again." }]);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="app">
      <div className="header">
        <div className="avatar">🤖</div>
        <div>
          <div className="header-name">AI Assistant</div>
          <div className="header-status">Online</div>
        </div>
      </div>
      <ChatWindow messages={messages} loading={loading} />
      <InputBar onSend={sendMessage} loading={loading} />
    </div>
  );
}
