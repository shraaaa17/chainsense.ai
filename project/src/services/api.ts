import { SimulationResult } from '../types';

const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000';

export const api = {
  async runSimulation(
    disruptionType?: string,
    geminiApiKey?: string
  ): Promise<SimulationResult> {
    const response = await fetch(`${API_BASE_URL}/api/simulation/run`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({
        disruption_type: disruptionType,
        gemini_api_key: geminiApiKey,
      }),
    });

    if (!response.ok) {
      const error = await response.json();
      throw new Error(error.detail || 'Simulation failed');
    }

    const result = await response.json();
    return result.data;
  },

  async getHealth() {
    const response = await fetch(`${API_BASE_URL}/api/health`);
    return response.json();
  },

  async getDisruptionTypes() {
    const response = await fetch(`${API_BASE_URL}/api/disruption-types`);
    return response.json();
  },
};
