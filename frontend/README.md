# UAE Labour Law Database - Frontend

This is the Next.js frontend for the UAE Labour Law Database, built with a luxurious "golden black" UI and integrated with CopilotKit to seamlessly query your Python RAG backend.

## Prerequisites

1. Ensure the Python RAG backend (FastAPI) is running at `http://localhost:8000`. 
2. Ensure you have added your Azure OpenAI credentials to the `.env.local` file located in this `frontend` directory:
   ```env
   OPENAI_API_KEY=YOUR_ACTUAL_AZURE_KEY_HERE
   OPENAI_API_BASE=https://iceip-mf6ooyd8-eastus2.cognitiveservices.azure.com/openai/v1/
   ```

## Installation

To install all Node dependencies, navigate into the `frontend` directory and run:

```bash
npm install
```

## Running the Development Server

To start the frontend UI locally, use the following command:

```bash
npm run dev
```

Once the server builds successfully, open [http://localhost:3000](http://localhost:3000) in your browser. 
You will see the interface, and you can access the Copilot legal concierge by clicking the golden chat bubble in the bottom right corner!

## Building for Production

To build the optimized production application:

```bash
npm run build
```

And to start the production server:

```bash
npm start
```
