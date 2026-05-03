import "./globals.css";
import React from "react";

export const metadata = {
  title: "Agentic Graph RAG",
  description: "Agentic Graph RAG as a Service"
};

export default function RootLayout({
  children
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="en">
      <body
        style={{
          fontFamily: "Arial, sans-serif",
          margin: 0,
          padding: "20px",
          backgroundColor: "#f7f7f7"
        }}
      >
        <header style={{ marginBottom: "20px" }}>
          <h1>Agentic Graph RAG</h1>
        </header>

        <main>{children}</main>
      </body>
    </html>
  );
}