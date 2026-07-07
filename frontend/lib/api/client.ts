/**
 * API client — all HTTP communication with the FastAPI backend.
 *
 * This is the only file that should know the backend base URL.
 * Components call typed functions; they never build fetch URLs themselves.
 */

const BASE_URL = process.env.NEXT_PUBLIC_API_URL ?? "http://localhost:8000";

// ── Types ─────────────────────────────────────────────────────────────────────

export interface Item {
  id: string;
  name: string;
  description: string;
  created_at: string;
  updated_at: string;
}

export interface ItemListResponse {
  items: Item[];
  total: number;
}

export interface CreateItemPayload {
  name: string;
  description?: string;
}

export interface UpdateItemPayload {
  name?: string;
  description?: string;
}

// ── Helpers ───────────────────────────────────────────────────────────────────

async function request<T>(path: string, init?: RequestInit): Promise<T> {
  const response = await fetch(`${BASE_URL}${path}`, {
    headers: { "Content-Type": "application/json", ...init?.headers },
    ...init,
  });

  if (!response.ok) {
    const error = await response.json().catch(() => ({ detail: response.statusText }));
    throw new ApiError(response.status, error.detail ?? "Unknown error");
  }

  // 204 No Content — return undefined cast to T
  if (response.status === 204) {
    return undefined as unknown as T;
  }

  return response.json() as Promise<T>;
}

export class ApiError extends Error {
  constructor(
    public readonly status: number,
    message: string,
  ) {
    super(message);
    this.name = "ApiError";
  }
}

// ── Item endpoints ────────────────────────────────────────────────────────────

export const itemsApi = {
  list(): Promise<ItemListResponse> {
    return request<ItemListResponse>("/api/v1/items");
  },

  get(id: string): Promise<Item> {
    return request<Item>(`/api/v1/items/${id}`);
  },

  create(payload: CreateItemPayload): Promise<Item> {
    return request<Item>("/api/v1/items", {
      method: "POST",
      body: JSON.stringify(payload),
    });
  },

  update(id: string, payload: UpdateItemPayload): Promise<Item> {
    return request<Item>(`/api/v1/items/${id}`, {
      method: "PATCH",
      body: JSON.stringify(payload),
    });
  },

  delete(id: string): Promise<void> {
    return request<void>(`/api/v1/items/${id}`, { method: "DELETE" });
  },
};
