import React from "react";
import { useState } from "react";
import { useDispatch } from "react-redux";
import { logInteraction } from "./interactionSlice";

export default function InteractionForm() {
  const dispatch = useDispatch();
  const [formData, setFormData] = useState({
    hcp_name: "",
    hospital: "",
    interaction_type: "",
    notes: "",
  });

  const handleChange = (e) => {
    setFormData({ ...formData, [e.target.name]: e.target.value });
  };

  const handleSubmit = (e) => {
    e.preventDefault();
    dispatch(logInteraction(formData));
    setFormData({ hcp_name: "", hospital: "", interaction_type: "", notes: "" });
  };

  return (
    <form onSubmit={handleSubmit} className="form-container">
      <input name="hcp_name" placeholder="HCP Name" value={formData.hcp_name} onChange={handleChange} />
      <input name="hospital" placeholder="Hospital" value={formData.hospital} onChange={handleChange} />
      <input name="interaction_type" placeholder="Interaction Type" value={formData.interaction_type} onChange={handleChange} />
      <textarea name="notes" placeholder="Notes" value={formData.notes} onChange={handleChange}></textarea>
      <button type="submit">Log Interaction</button>
    </form>
  );
}
