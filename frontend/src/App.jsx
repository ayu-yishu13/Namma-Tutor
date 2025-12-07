import { useState } from "react";

// Components
import Controls from "./components/Controls";
import ChatWindow from "./components/ChatWindow";
import InputBox from "./components/InputBox";

// 🔁 Change this to your friend’s IP if needed, e.g.
// const API_URL = "http://172.16.xx.xx:5000/ask";
const API_URL = "http://172.16.150.172:8000/ask";

function App() {
  const [stage, setStage] = useState("start");
  const [level, setLevel] = useState("");
  const [quizCorrect, setQuizCorrect] = useState("a");

  // 🔥 Hidden topic state (no UI, but we track it)
  const [topic, setTopic] = useState("");

  const [messages, setMessages] = useState([
    {
      sender: "tutor",
      text:
        "Namma Tutor ge swagata! 🧑‍🏫\n" +
        "Start press mādi. Nantara subject, topic, doubt ellavannu chat box nalli bari. 🙂",
    },
  ]);

  const [input, setInput] = useState("");
  const [loading, setLoading] = useState(false);

  const addMessage = (sender, text) => {
    setMessages((prev) => [...prev, { sender, text }]);
  };

  const callBackend = async (body) => {
    const res = await fetch(API_URL, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(body),
    });
    return res.json();
  };

  // ------------------------------------------------------------
  // START → triggers initial agent message
  // ------------------------------------------------------------
  const handleStart = async () => {
    setMessages([]);
    setStage("start");
    setLevel("");
    setTopic("");       // reset stored topic
    setInput("");
    setLoading(true);

    try {
      const data = await callBackend({
        message: "",
        level: null,
        stage: "start",
        topic: null,      // no topic yet
      });

      data.messages?.forEach((m) => addMessage(m.sender, m.text));
      setStage(data.next_stage || "ask_level");

      if (data.quiz_correct_answer) {
        setQuizCorrect(data.quiz_correct_answer);
      }
    } catch (err) {
      console.error(err);
      addMessage(
        "tutor",
        "Connection problem. Swalpa nantara try mādi."
      );
    } finally {
      setLoading(false);
    }
  };

  // ------------------------------------------------------------
  // SEND → sends student chat messages to backend
  // ------------------------------------------------------------
  const handleSend = async () => {
    if (!input.trim()) return;

    // show student's message in chat
    addMessage("student", input);
    setLoading(true);

    try {
      // 🔥 If agent is asking for topic, treat this message as topic
      let topicToSend = topic;
      if (stage === "ask_topic") {
        topicToSend = input;
      }

      const data = await callBackend({
        message: input,
        level: level || null,
        stage,
        quiz_correct_answer: quizCorrect,
        topic: topicToSend || null,   // always send whatever topic we know
      });

      // show tutor's replies
      data.messages?.forEach((m) => addMessage(m.sender, m.text));
      setStage(data.next_stage || "end");

      // if we just replied with level, save it
      if (stage === "ask_level") {
        setLevel(input);
      }

      // if we just replied with topic, save topic internally
      if (stage === "ask_topic") {
        setTopic(input);
      }

      if (data.quiz_correct_answer) {
        setQuizCorrect(data.quiz_correct_answer);
      }

      setInput("");
    } catch (err) {
      console.error(err);
      addMessage("tutor", "Error āytu. Swalpa nantara try mādi.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div
      style={{
        minHeight: "100vh",
        width: "100%",
        background:
          "linear-gradient(to bottom right, #dbeafe, #eff6ff, #ffffff)",
        display: "flex",
        justifyContent: "center",
        alignItems: "center",
        padding: "24px",
      }}
    >
      <div
        style={{
          width: "100%",
          maxWidth: "900px",
          background: "rgba(255, 255, 255, 0.85)",
          backdropFilter: "blur(12px)",
          borderRadius: "20px",
          padding: "28px",
          boxShadow:
            "0 12px 32px rgba(0,0,0,0.12), 0 4px 12px rgba(0,0,0,0.06)",
          display: "flex",
          flexDirection: "column",
          gap: "18px",
        }}
      >
        <h1
          style={{
            textAlign: "center",
            fontSize: "28px",
            fontWeight: "800",
            color: "#1e3a8a",
          }}
        >
          Namma Tutor — Learn in Kannada 🇮🇳
        </h1>

        <p
          style={{
            textAlign: "center",
            fontSize: "14px",
            color: "#475569",
            marginTop: "-8px",
          }}
        >
          Physics, Chemistry, Maths, Biology, Coding — ella doubts annu simple
          Kannada nalli heluva AI tutor. ✨
        </p>

        {/* Only Start button at top */}
        <Controls onStart={handleStart} />

        {/* Chat area */}
        <ChatWindow messages={messages} loading={loading} />

        {/* Input box */}
        <InputBox
          input={input}
          setInput={setInput}
          loading={loading}
          onSend={handleSend}
          stage={stage}
        />
      </div>
    </div>
  );
}

export default App;
