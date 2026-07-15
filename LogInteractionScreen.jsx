import React, { useState } from "react";
import { useDispatch } from "react-redux";
import { logInteraction } from "./interactionSlice";

export default function LogInteractionScreen() {
  const dispatch = useDispatch();

  const [chatResponse, setChatResponse] = useState("");

  const [formData, setFormData] = useState({
    hcp_name: "",
    interaction_type: "Meeting",
    date: "",
    time: "",
    attendees: "",
    topics: "",
    materials: "",
    samples: "",
    sentiment: "Neutral",
    outcomes: "",
    follow_up: "",
  });

  const [chatMessage, setChatMessage] = useState("");

  const handleChange = (e) => {
    setFormData({
      ...formData,
      [e.target.name]: e.target.value,
    });
  };

  const handleSubmit = (e) => {
    e.preventDefault();
    dispatch(logInteraction(formData));
  };

  const handleChat = async () => {
    try {
      const res = await fetch("http://127.0.0.1:8000/agent/chat", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          message: chatMessage,
        }),
      });

      const data = await res.json();

      if (data.response && typeof data.response === "object") {
        setFormData((prev) => ({
          ...prev,
          ...data.response,
        }));

        setChatResponse("");
      } else if (typeof data.response === "string") {
        setChatResponse(data.response);
      }

      setChatMessage("");
    } catch (error) {
      setChatResponse("Unable to connect to backend.");
    }
  };

  return (
    <div className="log-screen">
      <h1>Log HCP Interaction</h1>

      <section>
        <h2>Interaction Details</h2>

        <input
          name="hcp_name"
          placeholder="HCP Name"
          value={formData.hcp_name}
          onChange={handleChange}
        />

        <select
          name="interaction_type"
          value={formData.interaction_type}
          onChange={handleChange}
        >
          <option>Meeting</option>
          <option>Call</option>
          <option>Email</option>
        </select>

        <input
          type="date"
          name="date"
          value={formData.date}
          onChange={handleChange}
        />

        <input
          type="time"
          name="time"
          value={formData.time}
          onChange={handleChange}
        />

        <input
          name="attendees"
          placeholder="Attendees"
          value={formData.attendees}
          onChange={handleChange}
        />

        <textarea
          name="topics"
          placeholder="Topics Discussed"
          value={formData.topics}
          onChange={handleChange}
        />
      </section>

      <section>
        <h2>Materials Shared / Samples Distributed</h2>

        <input
          name="materials"
          placeholder="Materials Shared"
          value={formData.materials}
          onChange={handleChange}
        />

        <input
          name="samples"
          placeholder="Samples Distributed"
          value={formData.samples}
          onChange={handleChange}
        />
      </section>

      <section>
        <h2>Observed/Inferred HCP Sentiment</h2>

        <div className="sentiment-row">
          <label className="radio-inline">
            <input
              type="radio"
              name="sentiment"
              value="Positive"
              checked={formData.sentiment === "Positive"}
              onChange={handleChange}
            />
            Positive
          </label>

          <label className="radio-inline">
            <input
              type="radio"
              name="sentiment"
              value="Neutral"
              checked={formData.sentiment === "Neutral"}
              onChange={handleChange}
            />
            Neutral
          </label>

          <label className="radio-inline">
            <input
              type="radio"
              name="sentiment"
              value="Negative"
              checked={formData.sentiment === "Negative"}
              onChange={handleChange}
            />
            Negative
          </label>
        </div>
      </section>

      <section>
        <h2>Outcomes</h2>

        <textarea
          name="outcomes"
          placeholder="Key outcomes or agreements..."
          value={formData.outcomes}
          onChange={handleChange}
        />
      </section>

      <section>
        <h2>Follow-up Actions</h2>

        <textarea
          name="follow_up"
          placeholder="Enter next steps or tasks..."
          value={formData.follow_up}
          onChange={handleChange}
        />
      </section>

      <button onClick={handleSubmit}>Log Interaction</button>

      <section>
        <h2>AI Suggested Follow-ups</h2>

        <ul>
          <li>Schedule follow-up meeting in 2 weeks</li>
          <li>Send OncoBoost Phase III PDF</li>
          <li>Add Dr. Sharma to advisory board invite list</li>
        </ul>
      </section>

      <section>
        <h2>AI Assistant</h2>

        <textarea
          rows={5}
          placeholder="Describe interaction..."
          value={chatMessage}
          onChange={(e) => setChatMessage(e.target.value)}
        />

        <button type="button" onClick={handleChat}>
          Log
        </button>

        {chatResponse !== "" && (
          <div className="chat-response">
            <p>{chatResponse}</p>
          </div>
        )}
      </section>
    </div>
  );
}