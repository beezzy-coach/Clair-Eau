import type { Commune, Restriction, WaterQuality } from "../types/api";
import { withFallback } from "./http";
import { mockCommunes, mockRestriction, mockWater } from "./mockData";

export const api = {
  search: (q: string) =>
    withFallback<Commune[]>(`/api/communes?q=${encodeURIComponent(q)}`, () =>
      mockCommunes.filter((c) => c.name.toLowerCase().startsWith(q.toLowerCase())),
    ),
  commune: (insee: string) =>
    withFallback<Commune>(`/api/communes/${insee}`, () => mockCommunes.find((c) => c.insee === insee) ?? mockCommunes[0]),
  water: (insee: string) => withFallback<WaterQuality>(`/api/communes/${insee}/eau-potable`, () => mockWater(insee)),
  restriction: (insee: string) =>
    withFallback<Restriction>(`/api/communes/${insee}/restrictions`, () => mockRestriction(insee)),
};
