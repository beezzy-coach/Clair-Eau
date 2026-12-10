const PARAMS = [
  ["Nitrates", "50 mg/L", "Viennent surtout des engrais. Au-delà de la limite, eau déconseillée aux femmes enceintes et aux nourrissons."],
  ["Pesticides", "0,1 µg/L par molécule, 0,5 µg/L au total", "Limites de précaution très basses, bien en dessous des seuils de toxicité."],
  ["E. coli", "0 / 100 mL", "Bactérie d'origine fécale : sa présence signale une contamination. La mairie donne alors des consignes."],
  ["Chlore", "pas de limite", "Ajouté pour désinfecter. Un léger goût est normal ; une carafe au frigo le fait disparaître."],
  ["Dureté (calcaire)", "pas de limite", "Sans effet sur la santé, mais entartre les appareils au-delà de 30 °f."],
];

export default function LearnPage() {
  // TODO: À implémenter par le développeur (EAU-005) — contenu relu, sources (ministère de la Santé, ARS) et ancres
  return (
    <>
      <h1>Comprendre les analyses</h1>
      <p className="lead" style={{ margin: "0 0 1.5rem" }}>
        L'eau du robinet est l'aliment le plus contrôlé en France. Voici comment lire les résultats.
      </p>
      {PARAMS.map(([name, limit, text]) => (
        <article key={name} className="card">
          <h2>{name}</h2>
          <p className="muted">Limite de qualité : {limit}</p>
          <p>{text}</p>
        </article>
      ))}
    </>
  );
}
