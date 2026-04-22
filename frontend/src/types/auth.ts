/** Request payload for POST /api/auth/signup */
export interface SignUpRequest {
  email: string;
  password: string;
}

/** Request payload for POST /api/auth/signin */
export interface SignInRequest {
  email: string;
  password: string;
}

/** Response from signup and signin endpoints */
export interface AuthResponse {
  token: string;
  token_type: string;
}

/** User profile returned by GET /api/me */
export interface UserProfile {
  id: number;
  email: string;
  created_at: string;
}

/** Standard error response from the API */
export interface ApiError {
  detail: string;
}
