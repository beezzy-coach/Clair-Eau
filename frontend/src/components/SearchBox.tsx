import { useEffect, useState } from "react";
import { useNavigate } from "react-router-dom";
import { api } from "../lib/api";
import type { Commune } from "../types/api";

export default function SearchBox() {
  const [q, setQ] = useState("");
  const [results, setResults] = useState<Commune[]>([]);
  const navigate = useNavigate();

  useEffect(() => {
    if (q.trim().length < 2) {
      setResults([]);
      return;
    }
    // TODO: À implémenter par le développeur (EAU-003) — anti-rebond (300 ms) et navigation au clavier (↑ ↓ Entrée)
    api.search(q.trim()).then((r) => setResults(r.data));
  }, [q]);

  return (
    <div className="search">
      <label htmlFor="commune">Votre commune</label>
      <input
        id="commune"
        value={q}
        onChange={(e) => setQ(e.target.value)}
        placeholder="Ex. Rennes, Châteaudun…"
        autoComplete="off"
      />
      {results.length > 0 && (
        <ul className="suggestions" role="listbox">
          {results.map((c) => (
            <li key={c.insee}>
              <button type="button" onClick={() => navigate(`/commune/${c.insee}`)}>
                {c.name} <span className="muted">({c.postcode})</span>
              </button>
            </li>
          ))}
        </ul>
      )}
    </div>
  );
}
