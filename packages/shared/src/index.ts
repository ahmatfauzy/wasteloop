export interface HealthResponse {
  status: "ok";
  database: "connected";
}

export interface UploadResponse {
  id: string;
  public_id: string;
  secure_url: string;
  resource_type: string;
  original_name: string | null;
  mime_type: string | null;
  bytes: number | null;
  created_at: string;
}
