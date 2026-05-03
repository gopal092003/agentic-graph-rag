"use client";

import { useState } from "react";
import QueryBox from "@/components/QueryBox";
import GraphViewer from "@/components/GraphViewer";
import { useGraph } from "@/hooks/useGraph";

export default function GraphPage() {
  const { graph, loading, error, fetchGraph } = useGraph();
  const [query, setQuery] = useState("");

  const handleSubmit = (q: string) => {
    setQuery(q);
    fetchGraph(q);
  };

  return (
    <div>
      <h2>Graph Explorer</h2>

      <QueryBox onSubmit={handleSubmit} loading={loading} />

      {error && (
        <div style={{ color: "red", marginTop: "10px" }}>{error}</div>
      )}

      {graph && (
        <div style={{ marginTop: "20px" }}>
          <GraphViewer nodes={graph.nodes} edges={graph.edges} />
        </div>
      )}
    </div>
  );
}