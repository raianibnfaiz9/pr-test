import { useCallback, useState } from "react";
import BirdGrid from "./components/BirdGrid";
import BirdDetailsModal from "./components/BirdDetailsModal";


export default function App() {
  const [selectedId, setSelectedId] = useState<number | null>(null);
  const handleClose = useCallback(() => setSelectedId(null), []);

  return (
    <main className="app">
      <h1>Birds</h1>
      <p className="app-intro">Pick two bird to see its details.</p>

      <section className="app-about">
        <h2>About birds</h2>
        <p>
          Birds are warm-blooded vertebrates with feathers, wings and beaks.
          Most species can fly, and all of them lay eggs. There are more than
          10,000 species, from tiny hummingbirds to the ostrich, the largest
          living bird. Birds live on every continent and are known for their
          songs, migration and nest-building.
        </p>
      </section>

      <BirdGrid onSelect={setSelectedId} />
      {selectedId !== null && (
        <BirdDetailsModal birdId={selectedId} onClose={handleClose} />
      )}
    </main>
  );
}
