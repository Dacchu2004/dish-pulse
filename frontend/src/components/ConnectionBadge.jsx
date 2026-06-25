export default function ConnectionBadge({ connected }) {
  return (
    <div
      className={`inline-flex items-center gap-2 rounded-full border px-3 py-1 text-sm font-medium ${
        connected
          ? 'border-emerald-200 bg-emerald-50 text-emerald-700'
          : 'border-accent-200 bg-accent-50 text-accent-700'
      }`}
    >
      <span
        className={`h-2 w-2 rounded-full ${
          connected ? 'bg-emerald-500' : 'animate-pulse bg-accent-500'
        }`}
      />
      {connected ? 'Live' : 'Reconnecting…'}
    </div>
  )
}
