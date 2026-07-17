import type { Movie } from '../api/movies'

interface BattleCardProps {
  movie: Movie
  onPick: (movieId: number) => void
  disabled?: boolean
}

const POSTER_PLACEHOLDER = 'https://placehold.co/300x450/1f2937/9ca3af?text=No+Poster'

export default function BattleCard({ movie, onPick, disabled = false }: BattleCardProps) {
  const posterSrc = movie.poster_url ?? POSTER_PLACEHOLDER

  return (
    <button
      id={`battle-card-${movie.id}`}
      onClick={() => onPick(movie.id)}
      disabled={disabled}
      className={[
        'group relative flex flex-col overflow-hidden rounded-2xl',
        'bg-gray-900 border border-gray-800 transition-all duration-200',
        'hover:border-indigo-500 hover:shadow-lg hover:shadow-indigo-500/20 hover:scale-[1.02]',
        'focus:outline-none focus:ring-2 focus:ring-indigo-500 focus:ring-offset-2 focus:ring-offset-gray-950',
        'disabled:opacity-50 disabled:cursor-not-allowed disabled:hover:scale-100',
        'cursor-pointer',
      ].join(' ')}
      aria-label={`Vote for ${movie.title}`}
    >
      {/* Poster */}
      <div className="relative aspect-[2/3] w-full overflow-hidden bg-gray-800">
        <img
          src={posterSrc}
          alt={`${movie.title} poster`}
          className="h-full w-full object-cover transition-transform duration-300 group-hover:scale-105"
          loading="lazy"
        />
        {/* Overlay on hover */}
        <div className="absolute inset-0 bg-indigo-600/0 group-hover:bg-indigo-600/10 transition-colors duration-200" />
      </div>

      {/* Info */}
      <div className="flex flex-col gap-1 p-4">
        <h2 className="text-base font-semibold leading-tight line-clamp-2">{movie.title}</h2>
        <div className="flex items-center justify-between text-xs text-gray-400">
          {movie.release_year && <span>{movie.release_year}</span>}
          <span className="font-mono">{movie.elo_rating.toFixed(0)} pts</span>
        </div>
      </div>

      {/* Pick indicator */}
      <div className="absolute inset-0 flex items-center justify-center opacity-0 group-hover:opacity-100 transition-opacity duration-200 pointer-events-none">
        <span className="bg-indigo-600 text-white text-sm font-bold px-4 py-2 rounded-full shadow-lg">
          Pick this one ✓
        </span>
      </div>
    </button>
  )
}
