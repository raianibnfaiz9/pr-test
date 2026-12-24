import { useCallback, useState } from "react";


export default function App() {
  const [selectedId, setSelectedId] = useState<number | null>(null);
  const handleClose = useCallback(() => setSelectedId(null), []);

  return (
    <main className="app">
      <h1>Birds</h1>
      <p className="app-intro">Select a bird to see its details.</p>
    </main>
  );
}
