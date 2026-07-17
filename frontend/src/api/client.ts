/**
 * Centralised API client.
 *
 * All fetch calls in the app go through `apiRequest` so that:
 *   - The base URL is configured in one place.
 *   - Non-2xx responses throw a typed ApiError instead of silently returning.
 *   - Auth headers / tokens can be added here later without touching every caller.
 */

const BASE_URL = '/api'

export interface ApiError {
  status: number
  message: string
}

function isApiError(e: unknown): e is ApiError {
  return typeof e === 'object' && e !== null && 'status' in e && 'message' in e
}

export { isApiError }

export async function apiRequest<T>(
  path: string,
  options?: RequestInit,
): Promise<T> {
  const response = await fetch(`${BASE_URL}${path}`, {
    headers: {
      'Content-Type': 'application/json',
      ...options?.headers,
    },
    ...options,
  })

  if (!response.ok) {
    let message = `HTTP ${response.status}`
    try {
      const body = await response.json()
      message = body?.detail ?? message
    } catch {
      // response body is not JSON — keep the default message
    }
    const error: ApiError = { status: response.status, message }
    throw error
  }

  return response.json() as Promise<T>
}
