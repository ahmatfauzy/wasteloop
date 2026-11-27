export interface HealthResponse {
  status: "ok";
  database: "connected";
}

export interface UploadResponse {
  public_id: string;
  secure_url: string;
  resource_type: string;
}
