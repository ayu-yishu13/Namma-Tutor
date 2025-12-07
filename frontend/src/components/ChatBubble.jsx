function ChatBubble({ sender, text }) {
  const isStudent = sender === "student";

  // ---------------------------------------------------------
  // QUIZ DETECTION LOGIC
  // Detect if message is quiz (Q1, Q2, Q3...)
  // ---------------------------------------------------------
  const isQuiz =
    text.trim().startsWith("Q1") ||
    text.trim().startsWith("Q2") ||
    text.trim().startsWith("Q3");

  // ---------------------------------------------------------
  // QUIZ BUBBLE (Beautiful Yellow Card)
  // ---------------------------------------------------------
  if (isQuiz) {
    return (
      <div
        style={{
          width: "100%",
          display: "flex",
          justifyContent: "flex-start",
          marginBottom: "14px",
        }}
      >
        <div
          style={{
            background: "linear-gradient(to right, #fef9c3, #fef08a)",
            border: "1px solid #facc15",
            borderRadius: "14px",
            padding: "14px",
            whiteSpace: "pre-line",
            maxWidth: "90%",
            fontSize: "14px",
            color: "#3f3f46",
            fontWeight: "500",
            boxShadow: "0 6px 14px rgba(234, 179, 8, 0.3)",
            lineHeight: "1.4",
          }}
        >
          <div style={{ marginBottom: "8px", fontWeight: "600" }}>📝 Quiz Time!</div>
          {text}
        </div>
      </div>
    );
  }

  // ---------------------------------------------------------
  // NORMAL CHAT MESSAGE BUBBLE
  // ---------------------------------------------------------
  const bubbleStyle = {
    padding: "10px 14px",
    borderRadius: "14px",
    background: isStudent
      ? "linear-gradient(to right, #3b82f6, #2563eb)"
      : "#f1f5f9",
    color: isStudent ? "white" : "#1f2937",
    whiteSpace: "pre-line",
    maxWidth: "75%",
    fontSize: "14px",
    boxShadow: isStudent
      ? "0 4px 12px rgba(37, 99, 235, 0.25)"
      : "0 2px 8px rgba(0,0,0,0.08)",
    lineHeight: "1.4",
  };

  const containerStyle = {
    display: "flex",
    justifyContent: isStudent ? "flex-end" : "flex-start",
    marginBottom: "10px",
    width: "100%",
  };

  return (
    <div style={containerStyle}>
      <div style={bubbleStyle}>{text}</div>
    </div>
  );
}

export default ChatBubble;
