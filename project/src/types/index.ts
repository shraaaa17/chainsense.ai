export interface SimulationResult {
  baseline_metrics: Metrics;
  disrupted_metrics: Metrics;
  final_metrics: Metrics;
  disruption: Disruption;
  decision: Decision;
  metrics_delta: MetricsDelta;
}

export interface Metrics {
  cost: CostMetrics;
  service: ServiceMetrics;
  resilience: ResilienceMetrics;
  sustainability: SustainabilityMetrics;
  capacity: CapacityMetrics;
}

export interface CostMetrics {
  total_cost: number;
  transport_cost: number;
  storage_cost: number;
  penalty_cost: number;
}

export interface ServiceMetrics {
  service_level_pct: number;
  total_demand: number;
  fulfilled_demand: number;
  unmet_demand: number;
}

export interface ResilienceMetrics {
  resilience_score: number;
  redundancy: {
    redundancy_score: number;
    active_routes: number;
    inactive_routes: number;
  };
}

export interface SustainabilityMetrics {
  sustainability_score: number;
  carbon_footprint: {
    carbon_score: number;
    total_emissions_kg: number;
    rating: string;
  };
}

export interface CapacityMetrics {
  route_utilization_pct: number;
  warehouse_utilization_pct: number;
  active_routes: number;
  total_routes: number;
}

export interface Disruption {
  type: string;
  name: string;
  severity: string;
  impact_pct: number;
  description: string;
}

export interface Decision {
  decision: string;
  confidence: number;
  rationale: string;
  risk_acknowledged: boolean;
  fallback?: boolean;
}

export interface MetricsDelta {
  cost_before: number;
  cost_after: number;
  cost_change_pct: number;
  service_before: number;
  service_after: number;
  service_change_pct: number;
  resilience_before: number;
  resilience_after: number;
  resilience_change_pct: number;
  sustainability_before: number;
  sustainability_after: number;
  sustainability_change_pct: number;
}
