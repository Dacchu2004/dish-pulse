import { useState } from 'react'
import { Check, X } from 'lucide-react'

export default function DishCard({ dish, onToggle }) {
  const [imageFailed, setImageFailed] = useState(false)
  const { dishId, dishName, imageUrl, isPublished } = dish

  return (
    <div className="overflow-hidden rounded-2xl border border-stone-200 bg-white shadow-sm transition-shadow hover:shadow-md">
      <div className="relative h-40 w-full bg-stone-100">
        {!imageFailed ? (
          <img
            src={imageUrl}
            alt={dishName}
            onError={() => setImageFailed(true)}
            className="h-full w-full object-cover"
          />
        ) : (
          <div className="flex h-full w-full items-center justify-center bg-accent-100 px-4 text-center text-accent-700">
            <span className="text-sm font-medium">{dishName}</span>
          </div>
        )}
      </div>

      <div className="flex items-center justify-between gap-3 p-4">
        <div>
          <h3 className="font-semibold text-stone-900">{dishName}</h3>
          <span
            className={`mt-1 inline-flex items-center gap-1 rounded-full px-2 py-0.5 text-xs font-medium ${
              isPublished
                ? 'bg-accent-100 text-accent-700'
                : 'bg-stone-100 text-stone-500'
            }`}
          >
            {isPublished ? <Check size={12} /> : <X size={12} />}
            {isPublished ? 'Published' : 'Unpublished'}
          </span>
        </div>

        <button
          type="button"
          role="switch"
          aria-checked={isPublished}
          aria-label={`Toggle published status for ${dishName}`}
          onClick={() => onToggle(dishId)}
          className={`relative h-7 w-12 flex-shrink-0 rounded-full transition-colors focus:outline-none focus-visible:ring-2 focus-visible:ring-accent-500 focus-visible:ring-offset-2 ${
            isPublished ? 'bg-accent-600' : 'bg-stone-300'
          }`}
        >
          <span
            className={`absolute left-0.5 top-0.5 h-6 w-6 rounded-full bg-white shadow transition-transform ${
              isPublished ? 'translate-x-5' : 'translate-x-0'
            }`}
          />
        </button>
      </div>
    </div>
  )
}
