"use client";

import { useState } from "react";
import OntologyEditor from "@/components/OntologyEditor";
import { apiClient } from "@/lib/api-client";

export default function OntologyPage() {
  const [text, setText] = useState("");
  const [ontology, setOntology] = useState<any | null>(null);
  const [loading, setLoading] = useState(false);

  const generate = async () => {
    if (!text.trim()) return;

    setLoading(true);
    try {
      const res = await apiClient.generateOntology(text);
      setOntology(res.ontology);
    } catch (e) {
      console.error(e);
    } finally {
      setLoading(false);
    }
  };

  const save = async (updated: any) => {
    if (!ontology) return;

    try {
      const res = await apiClient.updateOntology(ontology, updated);
      setOntology(res.ontology);
    } catch (e) {
      console.error(e);
    }
  };

  return (
    <div>
      <h2>Ontology Editor</h2>

      <textarea
        placeholder="Paste text to generate ontology..."
        value={text}
        onChange={(e) => setText(e.target.value)}
        style={{ width: "100%", height: "120px" }}
      />

      <button onClick={generate} disabled={loading}>
        {loading ? "Generating..." : "Generate Ontology"}
      </button>

      {ontology && (
        <div style={{ marginTop: "20px" }}>
          <OntologyEditor
            initialOntology={ontology}
            onSave={save}
          />
        </div>
      )}
    </div>
  );
}