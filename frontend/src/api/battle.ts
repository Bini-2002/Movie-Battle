import { apiRequest } from './client'
import type { Movie } from './movies'

export interface BattlePair {
  movie_a: Movie
  movie_b: Movie
}

export interface BattlePickResponse {
  winner: Movie
  loser: Movie
  winner_new_elo: number
  loser_new_elo: number
}

export async function getNextBattle(): Promise<BattlePair> {
  return apiRequest<BattlePair>('/battle/next')
}

export async function submitPick(
  movieAId: number,
  movieBId: number,
  winnerId: number,
): Promise<BattlePickResponse> {
  return apiRequest<BattlePickResponse>('/battle/pick', {
    method: 'POST',
    body: JSON.stringify({
      movie_a_id: movieAId,
      movie_b_id: movieBId,
      winner_id: winnerId,
    }),
  })
}
