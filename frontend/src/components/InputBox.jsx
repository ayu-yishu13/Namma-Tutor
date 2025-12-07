function InputBox({
  input,
  setInput,
  onSend,
  loading,
  stage,
}) {
  // Dynamic placeholder based on tutoring stage
  const getPlaceholder = () => {
    if (stage === "ask_level") {
      return "Nimma level (8th / 10th / PUC / 1st year) illi type mādi...";
    }
    if (stage === "quiz") {
      return "Quiz answer (a / b / c / d) illi type mādi...";
    }
    if (stage === "check_answer") {
      return "Innu doubt iddare illi type mādi...";
    }
    return "Select Language.";
  };

  const containerStyle = {
    display: "flex",
    gap: "12px",
    marginTop: "12px",
    width: "100%",
  };

  const inputStyle = {
    flex: 1,
    padding: "12px 14px",
    borderRadius: "12px",
    border: "1px solid #e2e8f0",
    background: "white",
    boxShadow: "0 1px 4px rgba(0,0,0,0.06)",
    transition: "0.2s",
    outline: "none",
    fontSize: "14px",
  };

  const sendBtnStyle = {
    padding: "12px 22px",
    borderRadius: "12px",
    border: "none",
    background: loading
      ? "#9ca3af"
      : "linear-gradient(to right, #22c55e, #16a34a)",
    color: "white",
    fontWeight: "600",
    cursor: loading ? "default" : "pointer",
    boxShadow: loading
      ? "none"
      : "0 4px 12px rgba(34,197,94,0.35)",
    transition: "0.2s ease",
    minWidth: "90px",
    fontSize: "14px",
  };

  // Input glow effect
  const addFocusGlow = (e) => {
    e.target.style.boxShadow = "0 0 0 3px rgba(34,197,94,0.25)";
  };

  const removeFocusGlow = (e) => {
    e.target.style.boxShadow = "0 1px 4px rgba(0,0,0,0.06)";
  };

  return (
    <div style={containerStyle}>
      
      {/* Text Input */}
      <input
        value={input}
        onChange={(e) => setInput(e.target.value)}
        placeholder={getPlaceholder()}
        disabled={loading}
        style={inputStyle}
        onFocus={addFocusGlow}
        onBlur={removeFocusGlow}
      />

      {/* Send Button */}
      <button
        style={sendBtnStyle}
        onClick={onSend}
        disabled={loading}
        onMouseEnter={(e) =>
          !loading && (e.target.style.transform = "scale(1.05)")
        }
        onMouseLeave={(e) => (e.target.style.transform = "scale(1)")}
      >
        Send
      </button>

    </div>
  );
}

export default InputBox;
