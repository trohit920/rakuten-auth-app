import type { AuthResponse, SignInRequest, SignUpRequest, UserProfile } from "../types/auth";

const API_BASE = "http://localhost:8080";

const TOKEN_KEY = "auth_token";

export function getStoredToken(): string | null {
  return localStorage.getItem(TOKEN_KEY);
}

export function setStoredToken(token: string): void {
  localStorage.setItem(TOKEN_KEY, token);
}

export function clearStoredToken(): void {
  localStorage.removeItem(TOKEN_KEY);
}

async function handleResponse<T>(response: Response): Promise<T> {
  if (!response.ok) {
    const body = await response.json().catch(() => ({ detail: "Unknown error" }));
    throw new Error(body.detail || `Request failed with status ${response.status}`);
  }
  return response.json() as Promise<T>;
}

export async function signUp(data: SignUpRequest): Promise<AuthResponse> {
  const response = await fetch(`${API_BASE}/api/auth/signup`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(data),
  });
  return handleResponse<AuthResponse>(response);
}

export async function signIn(data: SignInRequest): Promise<AuthResponse> {
  const response = await fetch(`${API_BASE}/api/auth/signin`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(data),
  });
  return handleResponse<AuthResponse>(response);
}

export async function getMe(): Promise<UserProfile> {
  const token = getStoredToken();
  const response = await fetch(`${API_BASE}/api/me`, {
    headers: { Authorization: `Bearer ${token}` },
  });
  return handleResponse<UserProfile>(response);
}

export async function signOut(): Promise<void> {
  const token = getStoredToken();
  await fetch(`${API_BASE}/api/auth/signout`, {
    method: "POST",
    headers: { Authorization: `Bearer ${token}` },
  });
  clearStoredToken();
}
