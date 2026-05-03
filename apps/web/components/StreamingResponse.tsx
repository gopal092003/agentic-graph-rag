"use client";

import { useEffect, useState } from "react";
import { streamFetch } from "@/lib/stream";

interface Props {
  url: string;
  body: any;
}

export default function StreamingResponse({ url, body }: Props) {
  const [content, setContent] = useState("");

  useEffect(() => {
    let isMounted = true;

    const run = async () => {
      await streamFetch(
        url,
        {
          method: "POST",
          body: JSON.stringify(body)
        },
        (chunk) => {
          if (isMounted) {
            setContent((prev) => prev + chunk);
          }
        }
      );
    };

    run();

    return () => {
      isMounted = false;
    };
  }, [url, body]);

  return (
    <div style={{ whiteSpace: "pre-wrap", marginTop: "16px" }}>
      {content}
    </div>
  );
}