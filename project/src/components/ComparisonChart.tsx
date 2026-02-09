import { Metrics } from '../types';

interface ComparisonChartProps {
  baseline: Metrics | null;
  disrupted: Metrics | null;
  final: Metrics | null;
}

export function ComparisonChart({ baseline, disrupted, final }: ComparisonChartProps) {
  if (!baseline || !disrupted || !final) {
    return (
      <div className="bg-gray-800 rounded-lg p-6 border border-gray-700">
        <h2 className="text-xl font-semibold text-white mb-4">Performance Comparison</h2>
        <p className="text-gray-500">Run simulation to see comparison</p>
      </div>
    );
  }

  const metrics = [
    {
      name: 'Cost',
      baseline: baseline.cost.total_cost,
      disrupted: disrupted.cost.total_cost,
      final: final.cost.total_cost,
      format: (v: number) => `$${(v / 1000).toFixed(1)}K`,
      inverse: true,
    },
    {
      name: 'Service',
      baseline: baseline.service.service_level_pct,
      disrupted: disrupted.service.service_level_pct,
      final: final.service.service_level_pct,
      format: (v: number) => `${v.toFixed(1)}%`,
      inverse: false,
    },
    {
      name: 'Resilience',
      baseline: baseline.resilience.resilience_score,
      disrupted: disrupted.resilience.resilience_score,
      final: final.resilience.resilience_score,
      format: (v: number) => v.toFixed(1),
      inverse: false,
    },
    {
      name: 'Sustainability',
      baseline: baseline.sustainability.sustainability_score,
      disrupted: disrupted.sustainability.sustainability_score,
      final: final.sustainability.sustainability_score,
      format: (v: number) => v.toFixed(1),
      inverse: false,
    },
  ];

  return (
    <div className="bg-gray-800 rounded-lg p-6 border border-gray-700">
      <h2 className="text-xl font-semibold text-white mb-6">Performance Comparison</h2>

      <div className="space-y-6">
        {metrics.map((metric) => {
          const maxVal = Math.max(metric.baseline, metric.disrupted, metric.final);
          const minVal = Math.min(metric.baseline, metric.disrupted, metric.final);
          const range = maxVal - minVal || 1;

          const getWidth = (value: number) => {
            return ((value - minVal) / range * 80 + 10);
          };

          const recovery = ((metric.final - metric.disrupted) / (metric.baseline - metric.disrupted) * 100);
          const recoveryColor = recovery >= 80 ? 'text-green-400' : recovery >= 50 ? 'text-yellow-400' : 'text-orange-400';

          return (
            <div key={metric.name}>
              <div className="flex items-center justify-between mb-2">
                <h3 className="text-sm font-medium text-gray-300">{metric.name}</h3>
                <span className={`text-sm font-semibold ${recoveryColor}`}>
                  {recovery.toFixed(0)}% recovery
                </span>
              </div>

              <div className="space-y-2">
                <div className="flex items-center gap-3">
                  <span className="text-xs text-gray-500 w-20">Baseline</span>
                  <div className="flex-1 bg-gray-900 rounded-full h-6 relative overflow-hidden">
                    <div
                      className="absolute left-0 top-0 h-full bg-gradient-to-r from-gray-600 to-gray-500 rounded-full transition-all"
                      style={{ width: `${getWidth(metric.baseline)}%` }}
                    />
                    <span className="absolute inset-0 flex items-center justify-end pr-2 text-xs font-medium text-white">
                      {metric.format(metric.baseline)}
                    </span>
                  </div>
                </div>

                <div className="flex items-center gap-3">
                  <span className="text-xs text-gray-500 w-20">Disrupted</span>
                  <div className="flex-1 bg-gray-900 rounded-full h-6 relative overflow-hidden">
                    <div
                      className="absolute left-0 top-0 h-full bg-gradient-to-r from-red-600 to-red-500 rounded-full transition-all"
                      style={{ width: `${getWidth(metric.disrupted)}%` }}
                    />
                    <span className="absolute inset-0 flex items-center justify-end pr-2 text-xs font-medium text-white">
                      {metric.format(metric.disrupted)}
                    </span>
                  </div>
                </div>

                <div className="flex items-center gap-3">
                  <span className="text-xs text-gray-500 w-20">Final</span>
                  <div className="flex-1 bg-gray-900 rounded-full h-6 relative overflow-hidden">
                    <div
                      className="absolute left-0 top-0 h-full bg-gradient-to-r from-blue-600 to-blue-500 rounded-full transition-all"
                      style={{ width: `${getWidth(metric.final)}%` }}
                    />
                    <span className="absolute inset-0 flex items-center justify-end pr-2 text-xs font-medium text-white">
                      {metric.format(metric.final)}
                    </span>
                  </div>
                </div>
              </div>
            </div>
          );
        })}
      </div>
    </div>
  );
}
