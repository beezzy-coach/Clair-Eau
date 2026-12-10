export default function AboutPage() {
  return (
    <>
      <h1>Les données</h1>
      <section className="card">
        <h2>D'où viennent les chiffres ?</h2>
        <ul>
          <li>
            <strong>Qualité de l'eau du robinet</strong> : contrôle sanitaire des Agences régionales de santé, diffusé par
            l'API Hub'Eau (eaufrance).
          </li>
          <li>
            <strong>Rivières et nappes</strong> : API Hub'Eau « Hydrométrie » et « Piézométrie ».
          </li>
          <li>
            <strong>Sécheresse</strong> : arrêtés de restriction publiés sur VigiEau.
          </li>
          <li>
            <strong>Communes</strong> : API Géo (geo.api.gouv.fr).
          </li>
        </ul>
        <p className="muted">
          Clair'Eau n'est pas un service officiel. En cas de doute sur l'eau de votre commune, suivez les consignes de votre
          mairie et de l'ARS.
        </p>
        {/* TODO: À implémenter par le développeur (EAU-021) — date de dernière mise à jour de chaque source */}
      </section>
    </>
  );
}
