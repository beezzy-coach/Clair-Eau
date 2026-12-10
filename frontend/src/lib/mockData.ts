import type { Commune, Restriction, WaterQuality } from "../types/api";

export const mockCommunes: Commune[] = [
  { insee: "35238", name: "Rennes", postcode: "35000", department: "35", population: 225081, lat: 48.11, lon: -1.68 },
  { insee: "28088", name: "Châteaudun", postcode: "28200", department: "28", population: 12802, lat: 48.07, lon: 1.34 },
  { insee: "69123", name: "Lyon", postcode: "69001", department: "69", population: 520774, lat: 45.76, lon: 4.83 },
];

export function mockWater(insee: string): WaterQuality {
  const date = new Date(Date.now() - 12 * 86400_000).toISOString();
  return {
    insee,
    network_name: "Réseau de démonstration",
    last_sample: date,
    verdict: "bonne",
    verdict_text: "L'eau respecte toutes les limites de qualité lors de la dernière analyse.",
    source: "Données factices de démonstration",
    parameters: [
      { code: "1340", label: "Nitrates (en NO3)", value: 14.2, unit: "mg/L", limit_value: 50, sampled_at: date, status: "conforme",
        explanation: "Les nitrates viennent surtout des engrais agricoles." },
      { code: "1506", label: "Chlore libre", value: 0.24, unit: "mg(Cl2)/L", limit_value: null, sampled_at: date, status: "sans_limite",
        explanation: "Le chlore libre est ajouté volontairement pour désinfecter l'eau." },
      { code: "6276", label: "Total des pesticides analysés", value: 0.05, unit: "µg/L", limit_value: 0.5, sampled_at: date,
        status: "conforme", explanation: "Limite de précaution, très basse." },
    ],
  };
}

export function mockRestriction(insee: string): Restriction {
  return { insee, level: "vigilance", label: "Vigilance : économisez l'eau", mock: true };
}
