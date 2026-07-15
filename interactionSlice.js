import { createSlice, createAsyncThunk } from "@reduxjs/toolkit";
import axios from "axios";

const API_URL = "http://localhost:8000";

export const logInteraction = createAsyncThunk(
  "interactions/log",
  async (interactionData) => {
    const response = await axios.post(
      `${API_URL}/interactions`,
      interactionData
    );
    return response.data;
  }
);

export const chatWithAgent = createAsyncThunk(
  "interactions/chat",
  async (message) => {
    const response = await axios.post(
      `${API_URL}/agent/chat`,
      { message }
    );

    return response.data.response;
  }
);

const interactionSlice = createSlice({
  name: "interactions",

  initialState: {
    list: [],
    chatResponse: {},   // changed from "" to {}
    status: "idle",
  },

  reducers: {},

  extraReducers: (builder) => {
    builder

      .addCase(logInteraction.fulfilled, (state, action) => {
        state.list.push(action.payload);
      })

      .addCase(chatWithAgent.fulfilled, (state, action) => {
        state.chatResponse = action.payload;
      });
  },
});

export default interactionSlice.reducer;