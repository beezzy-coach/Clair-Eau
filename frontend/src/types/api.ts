export interface Commune {
  insee: string;
  name: string;
  postcode: string;
  department: string;
  population: number | null;
  lat: number;
  lon: number;
}

export type Verdict = "bonne" | "a_surveiller" | "non_conforme" | "inconnue";

export interface ParameterResult {
  code: string;
  label: string;
  value: number | null;
  unit: string;
  limit_value: number | null;
  sampled_at: string;
  status: "conforme" | "non_conforme" | "sans_limite";
  explanation: string;
}

export interface WaterQuality {
  insee: string;
  network_name: string | null;
  last_sample: string | null;
  verdict: Verdict;
  verdict_text: string;
  parameters: ParameterResult[];
  source: string;
}

export interface Restriction {
  insee: string;
  level: "aucune" | "vigilance" | "alerte" | "alerte_renforcee" | "crise";
  label: string;
  mock: boolean;
}
