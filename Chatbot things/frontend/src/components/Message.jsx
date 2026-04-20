import React from "react";

export default function Message({ from, text }) {
  return (
    <div className={`message ${from}`}>
      <div className="bubble">{text}</div>
    </div>
  );
}
