import Dashboard from './pages/Dashboard'

export default function App() {
  return (
    <div className="min-h-screen bg-stone-50">
      <header className="border-b border-stone-200 bg-white">
        <div className="mx-auto max-w-6xl px-6 py-5">
          <h1 className="text-xl font-semibold text-stone-900">Nosh — Dish Management</h1>
          <p className="text-sm text-stone-500">Review what's on the menu and control what's published.</p>
        </div>
      </header>

      <main className="mx-auto max-w-6xl px-6 py-8">
        <Dashboard />
      </main>
    </div>
  )
}
