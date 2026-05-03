"use client";

import { useQuery } from "@/hooks/useQuery";
import QueryBox from "@/components/QueryBox";

export default function HomePage() {
  const { data, loading, error, runQuery } = useQuery();

  return (
    <div>
      <QueryBox onSubmit={runQuery} loading={loading} />

      {error && (
        <div style={{ color: "red", marginTop: "10px" }}>{error}</div>
      )}

      {data && (
        <div style={{ marginTop: "20px" }}>
          <h3>Results</h3>

          <div>
            <strong>Confidence:</strong> {data.reflection?.confidence}
          </div>

          <ul>
            {data.results.map((r, idx) => (
              <li key={idx}>
                <pre style={{ whiteSpace: "pre-wrap" }}>
                  {JSON.stringify(r, null, 2)}
                </pre>
              </li>
            ))}
          </ul>
        </div>
      )}
    </div>
  );
}