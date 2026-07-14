import { useEffect, useRef } from "react";

interface JobUpdateMessage {
  job_id: number;
  status: string;
}

export function useJobSocket(onUpdate: (update: JobUpdateMessage) => void) {
  const wsRef = useRef<WebSocket | null>(null);

  useEffect(() => {
    let reconnectTimer: ReturnType<typeof setTimeout>;

    function connect() {
      const ws = new WebSocket(import.meta.env.VITE_WS_URL);
      wsRef.current = ws;

      ws.onmessage = (event) => {
        try {
          const data = JSON.parse(event.data);
          if ("job_id" in data && "status" in data) {
            onUpdate(data as JobUpdateMessage);
          }
        } catch {
          /* ignore non-JSON messages */
        }
      };

      ws.onclose = () => {
        reconnectTimer = setTimeout(connect, 2000);
      };
    }

    connect();
    return () => {
      clearTimeout(reconnectTimer);
      wsRef.current?.close();
    };
  }, [onUpdate]);
}