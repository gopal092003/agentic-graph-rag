import axios, { AxiosInstance } from "axios";

const API_BASE_URL =
  process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000/api";

class APIClient {
  private client: AxiosInstance;

  constructor() {
    this.client = axios.create({
      baseURL: API_BASE_URL,
      headers: {
        "Content-Type": "application/json"
      }
    });
  }

  // --- Query ---
  async query(query: string, top_k: number = 10) {
    const response = await this.client.post("/query", {
      query,
      top_k
    });
    return response.data;
  }

  // --- Ontology ---
  async generateOntology(text: string) {
    const response = await this.client.post("/ontology/generate", {
      text
    });
    return response.data;
  }

  async updateOntology(base: any, newOntology: any) {
    const response = await this.client.post("/ontology/update", {
      base,
      new: newOntology
    });
    return response.data;
  }

  // --- Ingestion ---
  async ingest(text: string) {
    const response = await this.client.post("/ingest", {
      text
    });
    return response.data;
  }

  // --- Health ---
  async health() {
    const response = await this.client.get("/health");
    return response.data;
  }
}

export const apiClient = new APIClient();