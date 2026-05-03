"use client";

import React from "react";

interface Node {
  id: string;
  name?: string;
}

interface Edge {
  source: string;
  target: string | null;
  type?: string;
}

interface Props {
  nodes: Node[];
  edges: Edge[];
}

export default function GraphViewer({ nodes, edges }: Props) {
  return (
    <div>
      <h3>Graph</h3>

      <div>
        <h4>Nodes</h4>
        <ul>
          {nodes.map((node) => (
            <li key={node.id}>
              {node.id} {node.name ? `(${node.name})` : ""}
            </li>
          ))}
        </ul>
      </div>

      <div>
        <h4>Edges</h4>
        <ul>
          {edges.map((edge, idx) => (
            <li key={idx}>
              {edge.source} → {edge.target} {edge.type ? `(${edge.type})` : ""}
            </li>
          ))}
        </ul>
      </div>
    </div>
  );
}