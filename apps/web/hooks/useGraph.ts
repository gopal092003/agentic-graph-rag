// apps/web/hooks/useGraph.ts

import { useState, useCallback } from "react";
import { apiClient } from "@/lib/api-client";

export interface GraphData {
  nodes: any[];
  edges: any[];
}

export function useGraph() {
  const [graph, setGraph] = useState<GraphData | null>(null);
  const [loading, setLoading] = useState<boolean>(false);
  const [error, setError] = useState<string | null>(null);

  const fetchGraph = useCallback(async (query: string) => {
    if (!query) return;

    setLoading(true);
    setError(null);

    try {
      const response = await apiClient.query(query);

      const nodesMap = new Map<string, any>();
      const edges: any[] = [];

      (response.results || []).forEach((item: any) => {
        const node = item.node;
        const rel = item.relationship;

        if (node && node.id) {
          nodesMap.set(node.id, node);
        }

        if (rel && item.node && item.relationship) {
          edges.push({
            source: item.node?.id,
            target: item.relationship?.target?.id || null,
            type: rel.type
          });
        }
      });

      setGraph({
        nodes: Array.from(nodesMap.values()),
        edges
      });
    } catch (err: any) {
      setError(err?.message || "Graph fetch failed");
    } finally {
      setLoading(false);
    }
  }, []);

  return {
    graph,
    loading,
    error,
    fetchGraph
  };
}