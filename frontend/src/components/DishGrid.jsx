import DishCard from './DishCard'

export default function DishGrid({ dishes, onToggle }) {
  if (dishes.length === 0) {
    return (
      <div className="flex flex-col items-center justify-center rounded-2xl border border-dashed border-stone-300 bg-white py-16 text-center">
        <p className="text-stone-500">No dishes yet — seed the database to get started.</p>
      </div>
    )
  }

  return (
    <div className="grid grid-cols-1 gap-6 sm:grid-cols-2 lg:grid-cols-3">
      {dishes.map((dish) => (
        <DishCard key={dish.dishId} dish={dish} onToggle={onToggle} />
      ))}
    </div>
  )
}
