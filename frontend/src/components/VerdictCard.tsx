import type { WaterQuality } from "../types/api";

const STYLES: Record<WaterQuality["verdict"], [string, string, string]> = {
  bonne: ["💧", "Eau de bonne qualité", "verdict-ok"],
  a_surveiller: ["👀", "À surveiller", "verdict-warn"],
  non_conforme: ["⚠️", "Eau non conforme", "verdict-danger"],
  inconnue: ["❔", "Qualité inconnue", "verdict-muted"],
};

export default function VerdictCard({ water }: { water: WaterQuality }) {
  const [icon, title, cls] = STYLES[water.verdict];
  return (
    <section className={`card verdict ${cls}`} aria-live="polite">
      <span className="verdict-icon" aria-hidden>
        {icon}
      </span>
      <div>
        <h2>{title}</h2>
        <p>{water.verdict_text}</p>
        <p className="muted">
          {water.network_name} · dernière analyse le{" "}
          {water.last_sample ? new Date(water.last_sample).toLocaleDateString("fr-FR") : "—"} · Source : {water.source}
        </p>
      </div>
    </section>
  );
}
