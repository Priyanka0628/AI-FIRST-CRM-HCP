import React from "react";
import { useSelector } from "react-redux";

export default function InteractionList() {
  const interactions = useSelector((state) => state.interactions.list);

  return (
    <div className="interaction-list">
      <h2>Logged Interactions</h2>
      {interactions.length === 0 ? (
        <p>No interactions logged yet.</p>
      ) : (
        <ul>
          {interactions.map((interaction, idx) => (
            <li key={idx}>
              <strong>{interaction.hcp_name}</strong> ({interaction.hospital})  
              - {interaction.interaction_type}
              <p>{interaction.notes}</p>
            </li>
          ))}
        </ul>
      )}
    </div>
  );
}
