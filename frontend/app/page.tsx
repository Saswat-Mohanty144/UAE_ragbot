"use client";

import { CopilotKit } from "@copilotkit/react-core";
import ChatInterface from "@/components/ChatInterface";
import "@copilotkit/react-ui/styles.css";

export default function Home() {
  return (
    <CopilotKit runtimeUrl="/api/copilotkit">
      <main style={{ minHeight: "100vh", display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center", padding: "2rem", position: "relative", overflowX: "hidden" }}>
        
        {/* Background glow effects */}
        <div style={{ position: "absolute", top: "-10%", left: "-10%", width: "50%", height: "50%", background: "radial-gradient(circle, rgba(212,175,55,0.15) 0%, rgba(0,0,0,0) 70%)", zIndex: 0 }} />
        <div style={{ position: "absolute", bottom: "-10%", right: "-10%", width: "50%", height: "50%", background: "radial-gradient(circle, rgba(212,175,55,0.08) 0%, rgba(0,0,0,0) 70%)", zIndex: 0 }} />

        <div className="glass-panel" style={{ zIndex: 10, padding: "4rem", textAlign: "center", maxWidth: "800px", width: "100%" }}>
          <h1 style={{ fontSize: "2.8rem", marginBottom: "1rem", letterSpacing: "2px", fontWeight: 800 }}>
            UAE LABOUR LAW <span className="gold-gradient-text" style={{ marginLeft: "5px" }}>DATABASE</span>
          </h1>
          <h2 style={{ fontSize: "1.5rem", fontWeight: 300, marginBottom: "2rem", color: "var(--color-gold-light)" }}>
            The Premier Legal Intelligence Assistant
          </h2>
          
          <p style={{ fontSize: "1.1rem", marginBottom: "3rem", color: "#a0a0a0", lineHeight: "1.8", maxWidth: "600px", margin: "0 auto 3rem auto" }}>
            Experience an elite AI companion powered by sophisticated architecture.
            Click the golden concierge icon to begin your inquiry.
          </p>
          
          <div style={{ display: "flex", justifyContent: "center", gap: "1rem" }}>
            <div style={{ width: "8px", height: "8px", borderRadius: "50%", backgroundColor: "var(--color-gold)", animation: "pulse 2s infinite" }}></div>
            <div style={{ width: "8px", height: "8px", borderRadius: "50%", backgroundColor: "var(--color-gold)", animation: "pulse 2s infinite 0.3s" }}></div>
            <div style={{ width: "8px", height: "8px", borderRadius: "50%", backgroundColor: "var(--color-gold)", animation: "pulse 2s infinite 0.6s" }}></div>
          </div>
        </div>
        
        {/* Copilot Chat Interface */}
        <ChatInterface />
        
        <style jsx global>{`
          @keyframes pulse {
            0% { transform: scale(0.95); box-shadow: 0 0 0 0 rgba(212, 175, 55, 0.7); }
            70% { transform: scale(1); box-shadow: 0 0 0 10px rgba(212, 175, 55, 0); }
            100% { transform: scale(0.95); box-shadow: 0 0 0 0 rgba(212, 175, 55, 0); }
          }
        `}</style>
      </main>
    </CopilotKit>
  );
}
