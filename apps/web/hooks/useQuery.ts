// apps/web/hooks/useQuery.ts

import { useState, useCallback } from "react";
import { apiClient } from "@/lib/api-client";

export interface QueryResult {
  query: string;
  results: any[];
  reflection: {
    confidence: number;
    needs_refinement: boolean;
  };
}

export function useQuery() {
  const [data, setData] = useState<QueryResult | null>(null);
  const [loading, setLoading] = useState<boolean>(false);
  const [error, setError] = useState<string | null>(null);

  const runQuery = useCallback(async (query: string, top_k: number = 10) => {
    if (!query) return;

    setLoading(true);
    setError(null);

    try {
      const response = await apiClient.query(query, top_k);
      setData(response);
    } catch (err: any) {
      setError(err?.message || "Query failed");
    } finally {
      setLoading(false);
    }
  }, []);

  return {
    data,
    loading,
    error,
    runQuery
  };
}