import { useEffect, useRef, useState } from 'react'

const WS_URL = `ws://${window.location.host}/ws/dishes`
const RECONNECT_DELAY_MS = 2000

export default function useDishesSocket(onUpdate) {
  const [connected, setConnected] = useState(false)
  const socketRef = useRef(null)
  const reconnectTimer = useRef(null)
  const onUpdateRef = useRef(onUpdate)

  // Keep the latest callback available to the socket handlers without
  // tearing down and reopening the connection every time the parent
  // re-renders with a new inline function reference.
  useEffect(() => {
    onUpdateRef.current = onUpdate
  }, [onUpdate])

  useEffect(() => {
    let cancelled = false

    function connect() {
      const socket = new WebSocket(WS_URL)
      socketRef.current = socket

      socket.onopen = () => {
        setConnected(true)
      }

      socket.onmessage = (event) => {
        try {
          const parsed = JSON.parse(event.data)
          if (parsed.type === 'dish_updated' && parsed.dish) {
            onUpdateRef.current(parsed.dish)
          }
        } catch {
          // Malformed frame -- ignore it rather than crash the handler.
        }
      }

      socket.onclose = () => {
        setConnected(false)
        if (!cancelled) {
          reconnectTimer.current = setTimeout(connect, RECONNECT_DELAY_MS)
        }
      }

      socket.onerror = () => {
        socket.close()
      }
    }

    connect()

    return () => {
      cancelled = true
      if (reconnectTimer.current) {
        clearTimeout(reconnectTimer.current)
      }
      if (socketRef.current) {
        socketRef.current.close()
      }
    }
  }, [])

  return { connected }
}
