import { AlertTriangle, Cloud, TrendingDown, X, Package, Clock } from 'lucide-react';
import { Disruption } from '../types';

interface DisruptionPanelProps {
  disruption: Disruption | null;
}

export function DisruptionPanel({ disruption }: DisruptionPanelProps) {
  if (!disruption) {
    return (
      <div className="bg-gray-800 rounded-lg p-6 border border-gray-700">
        <div className="flex items-center gap-3 mb-4">
          <div className="w-10 h-10 rounded-lg bg-gray-700 flex items-center justify-center">
            <AlertTriangle className="w-5 h-5 text-gray-400" />
          </div>
          <div>
            <h2 className="text-xl font-semibold text-white">Disruption Monitor</h2>
            <p className="text-gray-400 text-sm">No active disruptions</p>
          </div>
        </div>
        <p className="text-gray-500">Supply chain operating normally</p>
      </div>
    );
  }

  const getDisruptionIcon = (type: string) => {
    switch (type) {
      case 'weather':
        return <Cloud className="w-5 h-5" />;
      case 'capacity_loss':
        return <TrendingDown className="w-5 h-5" />;
      case 'route_failure':
        return <X className="w-5 h-5" />;
      case 'demand_surge':
        return <Package className="w-5 h-5" />;
      case 'supplier_delay':
        return <Clock className="w-5 h-5" />;
      default:
        return <AlertTriangle className="w-5 h-5" />;
    }
  };

  const getSeverityColor = (severity: string) => {
    switch (severity) {
      case 'HIGH':
        return 'from-red-500 to-red-600';
      case 'MEDIUM':
        return 'from-orange-500 to-orange-600';
      case 'LOW':
        return 'from-yellow-500 to-yellow-600';
      default:
        return 'from-gray-500 to-gray-600';
    }
  };

  return (
    <div className="bg-gray-800 rounded-lg p-6 border border-red-900/50">
      <div className="flex items-center gap-3 mb-4">
        <div className={`w-10 h-10 rounded-lg bg-gradient-to-br ${getSeverityColor(disruption.severity)} flex items-center justify-center`}>
          {getDisruptionIcon(disruption.type)}
        </div>
        <div>
          <h2 className="text-xl font-semibold text-white">{disruption.name}</h2>
          <div className="flex items-center gap-2 mt-1">
            <span className={`px-2 py-0.5 rounded text-xs font-medium ${
              disruption.severity === 'HIGH' ? 'bg-red-500/20 text-red-300' :
              disruption.severity === 'MEDIUM' ? 'bg-orange-500/20 text-orange-300' :
              'bg-yellow-500/20 text-yellow-300'
            }`}>
              {disruption.severity}
            </span>
            <span className="text-gray-400 text-sm">Impact: {disruption.impact_pct.toFixed(1)}%</span>
          </div>
        </div>
      </div>

      <div className="bg-gray-900/50 rounded-lg p-4 border border-gray-700">
        <p className="text-gray-300 text-sm leading-relaxed">{disruption.description}</p>
      </div>
    </div>
  );
}
