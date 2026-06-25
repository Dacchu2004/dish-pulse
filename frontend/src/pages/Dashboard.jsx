import { useCallback, useEffect, useState } from 'react'
import toast from 'react-hot-toast'

import client from '../api/client'
import ConnectionBadge from '../components/ConnectionBadge'
import DishGrid from '../components/DishGrid'
import useDishesSocket from '../hooks/useDishesSocket'

export default function Dashboard() {
  const [dishes, setDishes] = useState([])
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    let cancelled = false

    async function loadDishes() {
      try {
        const response = await client.get('/dishes')
        if (!cancelled) {
          setDishes(response.data.dishes)
        }
      } catch {
        if (!cancelled) {
          toast.error('Could not load dishes. Is the backend running?')
        }
      } finally {
        if (!cancelled) {
          setLoading(false)
        }
      }
    }

    loadDishes()
    return () => {
      cancelled = true
    }
  }, [])

  const handleSocketUpdate = useCallback((incomingDish) => {
    setDishes((current) => {
      const index = current.findIndex((d) => d.dishId === incomingDish.dishId)
      if (index === -1) {
        // Unknown dishId -- this dashboard only renders the already-seeded
        // set, so ignore it rather than grow the grid on the fly.
        return current
      }
      const next = [...current]
      next[index] = incomingDish
      return next
    })
  }, [])

  const { connected } = useDishesSocket(handleSocketUpdate)

  const handleToggleClick = useCallback(
    async (dishId) => {
      const target = dishes.find((dish) => dish.dishId === dishId)
      if (!target) return
      const previousState = target.isPublished

      // Flip immediately so the click feels instant; the WebSocket message
      // that follows a moment later is the authoritative state and will
      // silently correct this if it ever disagrees.
      setDishes((current) =>
        current.map((dish) =>
          dish.dishId === dishId ? { ...dish, isPublished: !dish.isPublished } : dish
        )
      )

      try {
        await client.patch(`/dishes/${dishId}/toggle`)
      } catch {
        setDishes((current) =>
          current.map((dish) =>
            dish.dishId === dishId ? { ...dish, isPublished: previousState } : dish
          )
        )
        toast.error('Could not update status. Try again.')
      }
    },
    [dishes]
  )

  return (
    <div>
      <div className="mb-6 flex items-center justify-between">
        <p className="text-stone-500">{dishes.length} dishes</p>
        <ConnectionBadge connected={connected} />
      </div>

      {loading ? (
        <div className="grid grid-cols-1 gap-6 sm:grid-cols-2 lg:grid-cols-3">
          {Array.from({ length: 3 }).map((_, i) => (
            <div
              key={i}
              className="h-64 animate-pulse rounded-2xl border border-stone-200 bg-stone-100"
            />
          ))}
        </div>
      ) : (
        <DishGrid dishes={dishes} onToggle={handleToggleClick} />
      )}
    </div>
  )
}
