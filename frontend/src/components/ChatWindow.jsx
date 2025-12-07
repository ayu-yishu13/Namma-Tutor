import ChatBubble from "./ChatBubble";

function ChatWindow({ messages, loading }) {
  const windowStyle = {
    marginTop: "8px",
    borderRadius: "12px",
    border: "1px solid #cbd5e1",
    padding: "8px",
    background: "#f8fafc",
    maxHeight: "420px",
    overflowY: "auto",
  };

  return (
    <div style={windowStyle}>
      {messages.map((msg, index) => (
        <ChatBubble key={index} sender={msg.sender} text={msg.text} />
      ))}

      {loading && (
        <div style={{ fontSize: "12px", color: "#6b7280", marginTop: "4px" }}>
          Thinking…
        </div>
      )}
    </div>
  );
}

export default ChatWindow;
