import { apiRequest } from './client'

export interface Movie {
  id: number
  tmdb_id: number
  title: string
  overview: string | null
  poster_path: string | null
  poster_url: string | null
  release_year: number | null
  elo_rating: number
  match_count: number
  created_at: string
}

export interface MovieSearchResult {
  tmdb_id: number
  title: string
  overview: string | null
  poster_path: string | null
  poster_url: string | null
  release_year: number | null
}

export async function searchMovies(query: string): Promise<MovieSearchResult[]> {
  return apiRequest<MovieSearchResult[]>(`/movies/search?query=${encodeURIComponent(query)}`)
}

export async function addMovie(tmdbId: number): Promise<Movie> {
  return apiRequest<Movie>('/movies/', {
    method: 'POST',
    body: JSON.stringify({ tmdb_id: tmdbId }),
  })
}

export async function listMovies(): Promise<Movie[]> {
  return apiRequest<Movie[]>('/movies/')
}
