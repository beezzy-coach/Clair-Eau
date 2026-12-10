import SearchBox from "../components/SearchBox";

const STEPS = [
  { icon: "🚰", title: "L'eau du robinet", text: "Les dernières analyses de l'ARS, expliquées sans jargon : nitrates, pesticides, bactéries, calcaire." },
  { icon: "🏞️", title: "Rivières et nappes", text: "Le niveau des cours d'eau et des nappes autour de chez vous, comparé aux années passées." },
  { icon: "🌵", title: "Sécheresse", text: "Les restrictions d'eau en vigueur dans votre commune : ce qui est permis, ce qui ne l'est pas." },
];

export default function HomePage() {
  return (
    <section className="hero">
      <h1>
        L'eau de ma commune, <span className="accent">en clair</span>.
      </h1>
      <p className="lead">
        Clair'Eau rassemble les données publiques sur l'eau et les rend compréhensibles par tous, en quelques secondes.
      </p>
      <SearchBox />
      <div className="steps">
        {STEPS.map((s) => (
          <article key={s.title} className="card">
            <span className="step-icon">{s.icon}</span>
            <h2>{s.title}</h2>
            <p>{s.text}</p>
          </article>
        ))}
      </div>
    </section>
  );
}
