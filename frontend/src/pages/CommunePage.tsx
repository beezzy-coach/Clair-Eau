import { useEffect, useState } from "react";
import { useParams } from "react-router-dom";
import MockDataNotice from "../components/MockDataNotice";
import VerdictCard from "../components/VerdictCard";
import { api } from "../lib/api";
import type { Commune, Restriction, WaterQuality } from "../types/api";

const STATUS: Record<string, [string, string]> = {
  conforme: ["Conforme", "badge-ok"],
  non_conforme: ["Dépassement", "badge-danger"],
  sans_limite: ["Pas de limite", "badge-muted"],
};

export default function CommunePage() {
  const { insee = "" } = useParams();
  const [commune, setCommune] = useState<Commune | null>(null);
  const [water, setWater] = useState<WaterQuality | null>(null);
  const [restriction, setRestriction] = useState<Restriction | null>(null);
  const [mock, setMock] = useState(false);

  useEffect(() => {
    api.commune(insee).then((r) => setCommune(r.data));
    api.water(insee).then((r) => {
      setWater(r.data);
      setMock(r.mock);
    });
    api.restriction(insee).then((r) => setRestriction(r.data));
  }, [insee]);

  if (!commune || !water) return <p className="muted">Chargement…</p>;
  return (
    <>
      <MockDataNotice visible={mock} />
      <h1>
        {commune.name} <span className="muted">({commune.postcode})</span>
      </h1>
      {restriction && restriction.level !== "aucune" && (
        <div className={`notice restriction-${restriction.level}`} role="status">
          🌵 <strong>Sécheresse</strong> — {restriction.label}
          {/* TODO: À implémenter par le développeur (EAU-025) — détail des usages interdits / autorisés */}
        </div>
      )}
      <VerdictCard water={water} />
      <section className="card">
        <h2>Détail de la dernière analyse</h2>
        <table className="table">
          <thead>
            <tr>
              <th>Paramètre</th>
              <th>Résultat</th>
              <th>Limite</th>
              <th>Statut</th>
            </tr>
          </thead>
          <tbody>
            {water.parameters.map((p) => (
              <tr key={p.code}>
                <td>
                  <strong>{p.label}</strong>
                  <br />
                  <span className="muted">{p.explanation}</span>
                </td>
                <td>
                  {p.value ?? "—"} {p.unit}
                </td>
                <td>{p.limit_value ?? "—"}</td>
                <td>
                  <span className={`badge ${STATUS[p.status][1]}`}>{STATUS[p.status][0]}</span>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
        {/* TODO: À implémenter par le développeur (EAU-009) — clic sur un paramètre : courbe sur 12 mois */}
      </section>
      {/* TODO: À implémenter par le développeur (EAU-016) — carte de la commune avec les stations de mesure */}
      {/* TODO: À implémenter par le développeur (EAU-018) — encart « Rivières et nappes » */}
    </>
  );
}
