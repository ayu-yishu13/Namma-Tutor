function Controls({ onStart }) {
  const buttonStyle = {
    padding: "12px 24px",
    borderRadius: "12px",
    border: "none",
    background: "linear-gradient(to right, #3b82f6, #2563eb)",
    color: "white",
    fontWeight: "700",
    fontSize: "16px",
    cursor: "pointer",
    boxShadow: "0 4px 14px rgba(37,99,235,0.35)",
    transition: "0.2s",
  };

  return (
    <div
      style={{
        display: "flex",
        justifyContent: "center",
        marginTop: "12px",
      }}
    >
      <button
        style={buttonStyle}
        onClick={onStart}
        onMouseEnter={(e) => (e.target.style.transform = "scale(1.05)")}
        onMouseLeave={(e) => (e.target.style.transform = "scale(1)")}
      >
        Start
      </button>
    </div>
  );
}

export default Controls;
