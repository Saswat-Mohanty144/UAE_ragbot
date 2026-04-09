"use client";

import { CopilotPopup } from "@copilotkit/react-ui";
import { useCopilotAction } from "@copilotkit/react-core";

export default function ChatInterface() {
  useCopilotAction({
    name: "queryRAG",
    description: "Query the UAE legal document via the RAG API.",
    parameters: [
      {
        name: "query",
        type: "string",
        description: "The question to ask the RAG backend system.",
        required: true,
      },
    ],
    handler: async ({ query }) => {
      try {
        const response = await fetch("http://localhost:8000/query", {
          method: "POST",
          headers: {
            "Content-Type": "application/json",
          },
          body: JSON.stringify({ query }),
        });

        if (!response.ok) {
          throw new Error("Failed to query the RAG backend");
        }

        const data = await response.json();
        return JSON.stringify(data); 
      } catch (error: any) {
        return `Error: ${error.message}`;
      }
    },
  });

  return (
    <div style={{ position: "relative", zIndex: 50 }}>
      <CopilotPopup
        instructions="You are a sophisticated AI assistant specializing in UAE law. You have access to a RAG backend to query legal documents. Always use the 'queryRAG' action to find accurate information. Present answers with a tone of luxurious professionalism."
        labels={{
          title: "Legal Concierge",
          initial: "Welcome. How may I assist you with UAE legal inquiries today?",
        }}
      />
    </div>
  );
}
