import { useState } from 'react';
import { Play, Settings, Brain, Loader2 } from 'lucide-react';
import { MetricCard } from './components/MetricCard';
import { DisruptionPanel } from './components/DisruptionPanel';
import { DecisionPanel } from './components/DecisionPanel';
import { ComparisonChart } from './components/ComparisonChart';
import { api } from './services/api';
import { SimulationResult } from './types';

function App() {
  const [result, setResult] = useState<SimulationResult | null>(null);
  const [loading, setLoading] = useState(false);
  const [showConfig, setShowConfig] = useState(false);
  const [geminiApiKey, setGeminiApiKey] = useState('');
  const [disruptionType, setDisruptionType] = useState<string>('');
  const [error, setError] = useState<string | null>(null);

  const handleRunSimulation = async () => {
    setLoading(true);
    setError(null);

    try {
      const simulationResult = await api.runSimulation(
        disruptionType || undefined,
        geminiApiKey || undefined
      );

      setResult(simulationResult);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Simulation failed');
      console.error('Simulation error:', err);
    } finally {
      setLoading(false);
    }
  };

  const formatCurrency = (value: number) => {
    if (value >= 1000) {
      return `$${(value / 1000).toFixed(1)}K`;
    }
    return `$${value.toFixed(0)}`;
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-gray-900 via-gray-800 to-gray-900">
      <div className="max-w-7xl mx-auto px-4 py-8">
        <header className="mb-8">
          <div className="flex items-center justify-between">
            <div>
              <div className="flex items-center gap-3 mb-2">
                <div className="w-12 h-12 rounded-xl bg-gradient-to-br from-blue-500 to-purple-600 flex items-center justify-center">
                  <Brain className="w-7 h-7 text-white" />
                </div>
                <div>
                  <h1 className="text-4xl font-bold text-white">ChainSense AI</h1>
                  <p className="text-gray-400">Autonomous Supply Chain Decision System</p>
                </div>
              </div>
              <div className="flex items-center gap-2 mt-2">
                <span className="px-3 py-1 rounded-full text-xs font-medium bg-blue-500/20 text-blue-300 border border-blue-500/30">
                  Gemini 3 Powered
                </span>
                <span className="px-3 py-1 rounded-full text-xs font-medium bg-green-500/20 text-green-300 border border-green-500/30">
                  Multi-Objective Optimization
                </span>
                <span className="px-3 py-1 rounded-full text-xs font-medium bg-purple-500/20 text-purple-300 border border-purple-500/30">
                  Action Era AI
                </span>
              </div>
            </div>

            <div className="flex gap-3">
              <button
                onClick={() => setShowConfig(!showConfig)}
                className="px-4 py-2 rounded-lg bg-gray-800 text-white border border-gray-700 hover:border-gray-600 transition-colors flex items-center gap-2"
              >
                <Settings className="w-4 h-4" />
                Configure
              </button>

              <button
                onClick={handleRunSimulation}
                disabled={loading}
                className="px-6 py-2 rounded-lg bg-gradient-to-r from-blue-500 to-purple-600 text-white font-semibold hover:from-blue-600 hover:to-purple-700 transition-all disabled:opacity-50 disabled:cursor-not-allowed flex items-center gap-2 shadow-lg"
              >
                {loading ? (
                  <>
                    <Loader2 className="w-5 h-5 animate-spin" />
                    Running...
                  </>
                ) : (
                  <>
                    <Play className="w-5 h-5" />
                    Run Simulation
                  </>
                )}
              </button>
            </div>
          </div>

          {showConfig && (
            <div className="mt-4 bg-gray-800 rounded-lg p-6 border border-gray-700">
              <h3 className="text-lg font-semibold text-white mb-4">Configuration</h3>

              <div className="grid grid-cols-2 gap-4">
                <div>
                  <label className="block text-sm font-medium text-gray-300 mb-2">
                    Gemini API Key
                  </label>
                  <input
                    type="password"
                    value={geminiApiKey}
                    onChange={(e) => setGeminiApiKey(e.target.value)}
                    placeholder="Enter your Gemini API key"
                    className="w-full px-4 py-2 rounded-lg bg-gray-900 text-white border border-gray-700 focus:border-blue-500 focus:outline-none"
                  />
                  <p className="text-xs text-gray-500 mt-1">
                    Get your API key from{' '}
                    <a
                      href="https://aistudio.google.com/apikey"
                      target="_blank"
                      rel="noopener noreferrer"
                      className="text-blue-400 hover:underline"
                    >
                      Google AI Studio
                    </a>
                  </p>
                </div>

                <div>
                  <label className="block text-sm font-medium text-gray-300 mb-2">
                    Disruption Type
                  </label>
                  <select
                    value={disruptionType}
                    onChange={(e) => setDisruptionType(e.target.value)}
                    className="w-full px-4 py-2 rounded-lg bg-gray-900 text-white border border-gray-700 focus:border-blue-500 focus:outline-none"
                  >
                    <option value="">Random</option>
                    <option value="weather">Weather Event</option>
                    <option value="capacity_loss">Capacity Loss</option>
                    <option value="route_failure">Route Failure</option>
                    <option value="demand_surge">Demand Surge</option>
                    <option value="supplier_delay">Supplier Delay</option>
                  </select>
                </div>
              </div>
            </div>
          )}

          {error && (
            <div className="mt-4 bg-red-900/20 border border-red-900/50 rounded-lg p-4">
              <p className="text-red-300 text-sm">{error}</p>
            </div>
          )}
        </header>

        {result ? (
          <div className="space-y-6">
            <div className="grid grid-cols-4 gap-4">
              <MetricCard
                title="Total Cost"
                value={formatCurrency(result.final_metrics.cost.total_cost)}
                change={result.metrics_delta.cost_change_pct}
                color="blue"
              />
              <MetricCard
                title="Service Level"
                value={result.final_metrics.service.service_level_pct.toFixed(1)}
                change={result.metrics_delta.service_change_pct}
                suffix="%"
                color="green"
              />
              <MetricCard
                title="Resilience Score"
                value={result.final_metrics.resilience.resilience_score.toFixed(1)}
                change={result.metrics_delta.resilience_change_pct}
                color="orange"
              />
              <MetricCard
                title="Sustainability"
                value={result.final_metrics.sustainability.sustainability_score.toFixed(1)}
                change={result.metrics_delta.sustainability_change_pct}
                color="teal"
              />
            </div>

            <div className="grid grid-cols-2 gap-6">
              <DisruptionPanel disruption={result.disruption} />
              <DecisionPanel decision={result.decision} />
            </div>

            <ComparisonChart
              baseline={result.baseline_metrics}
              disrupted={result.disrupted_metrics}
              final={result.final_metrics}
            />

            <div className="bg-gray-800 rounded-lg p-6 border border-gray-700">
              <h2 className="text-xl font-semibold text-white mb-4">System Explanation</h2>

              <div className="space-y-4 text-gray-300 text-sm leading-relaxed">
                <p>
                  <strong className="text-white">ChainSense AI</strong> is an autonomous AI decision
                  agent that monitors supply chains, detects disruptions, and selects optimal
                  recovery strategies using multi-objective optimization.
                </p>

                <div className="bg-gray-900/50 rounded-lg p-4 border border-gray-700">
                  <h3 className="font-semibold text-white mb-2">How Gemini 3 is Used</h3>
                  <p>
                    Gemini 3 acts as a <strong>strategic reasoning engine</strong>, not a calculator
                    or chatbot. It receives:
                  </p>
                  <ul className="list-disc list-inside mt-2 space-y-1 text-gray-400">
                    <li>Summarized system state and metrics</li>
                    <li>Before/after disruption analysis</li>
                    <li>Available recovery actions</li>
                    <li>Multi-objective priorities</li>
                  </ul>
                  <p className="mt-2">
                    Gemini analyzes trade-offs and selects the optimal strategy (REROUTE, REALLOCATE,
                    BUFFER, or HOLD) based on balancing cost, service, resilience, and sustainability.
                  </p>
                </div>

                <div className="bg-gray-900/50 rounded-lg p-4 border border-gray-700">
                  <h3 className="font-semibold text-white mb-2">Why This is Action Era AI</h3>
                  <p>
                    This system demonstrates autonomous decision-making with multi-step reasoning:
                  </p>
                  <ul className="list-disc list-inside mt-2 space-y-1 text-gray-400">
                    <li>Detects disruptions and calculates impact</li>
                    <li>Evaluates multi-objective trade-offs</li>
                    <li>Selects and applies recovery strategies</li>
                    <li>Explains decisions transparently</li>
                    <li>Handles failures with fallback logic</li>
                  </ul>
                </div>
              </div>
            </div>
          </div>
        ) : (
          <div className="bg-gray-800 rounded-lg p-12 border border-gray-700 text-center">
            <div className="w-20 h-20 rounded-2xl bg-gradient-to-br from-blue-500 to-purple-600 flex items-center justify-center mx-auto mb-6">
              <Brain className="w-10 h-10 text-white" />
            </div>
            <h2 className="text-2xl font-semibold text-white mb-2">
              Ready to Demonstrate Autonomous AI
            </h2>
            <p className="text-gray-400 mb-6 max-w-2xl mx-auto">
              Click "Run Simulation" to see ChainSense AI detect a disruption, analyze
              multi-objective trade-offs, and autonomously select an optimal recovery strategy using
              Gemini 3's strategic reasoning capabilities.
            </p>
            <div className="flex items-center justify-center gap-4 text-sm text-gray-500">
              <span>✓ Multi-objective optimization</span>
              <span>✓ Autonomous decision-making</span>
              <span>✓ Transparent explanations</span>
            </div>
          </div>
        )}
      </div>
    </div>
  );
}

export default App;
