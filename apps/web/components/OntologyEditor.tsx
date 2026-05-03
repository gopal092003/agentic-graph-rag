"use client";

import { useState } from "react";

interface Entity {
  name: string;
  properties: string[];
}

interface Relationship {
  type: string;
  source: string;
  target: string;
  properties: string[];
}

interface Props {
  initialOntology?: {
    entities: Entity[];
    relationships: Relationship[];
  };
  onSave: (ontology: any) => void;
}

export default function OntologyEditor({ initialOntology, onSave }: Props) {
  const [ontology, setOntology] = useState(
    initialOntology || { entities: [], relationships: [] }
  );

  const addEntity = () => {
    setOntology((prev: any) => ({
      ...prev,
      entities: [...prev.entities, { name: "", properties: [] }]
    }));
  };

  const addRelationship = () => {
    setOntology((prev: any) => ({
      ...prev,
      relationships: [
        ...prev.relationships,
        { type: "", source: "", target: "", properties: [] }
      ]
    }));
  };

  return (
    <div>
      <h3>Ontology Editor</h3>

      <button onClick={addEntity}>Add Entity</button>
      <button onClick={addRelationship}>Add Relationship</button>

      <div>
        <h4>Entities</h4>
        {ontology.entities.map((e: Entity, idx: number) => (
          <input
            key={idx}
            value={e.name}
            placeholder="Entity name"
            onChange={(ev) => {
              const value = ev.target.value;
              setOntology((prev: any) => {
                const updated = [...prev.entities];
                updated[idx].name = value;
                return { ...prev, entities: updated };
              });
            }}
          />
        ))}
      </div>

      <div>
        <h4>Relationships</h4>
        {ontology.relationships.map((r: Relationship, idx: number) => (
          <div key={idx}>
            <input
              placeholder="Type"
              value={r.type}
              onChange={(ev) => {
                const value = ev.target.value;
                setOntology((prev: any) => {
                  const updated = [...prev.relationships];
                  updated[idx].type = value;
                  return { ...prev, relationships: updated };
                });
              }}
            />
            <input
              placeholder="Source"
              value={r.source}
              onChange={(ev) => {
                const value = ev.target.value;
                setOntology((prev: any) => {
                  const updated = [...prev.relationships];
                  updated[idx].source = value;
                  return { ...prev, relationships: updated };
                });
              }}
            />
            <input
              placeholder="Target"
              value={r.target}
              onChange={(ev) => {
                const value = ev.target.value;
                setOntology((prev: any) => {
                  const updated = [...prev.relationships];
                  updated[idx].target = value;
                  return { ...prev, relationships: updated };
                });
              }}
            />
          </div>
        ))}
      </div>

      <button onClick={() => onSave(ontology)}>Save</button>
    </div>
  );
}