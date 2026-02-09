import { Brain, CheckCircle, AlertCircle, TrendingUp, RotateCcw, Package, PauseCircle } from 'lucide-react';
import { Decision } from '../types';

interface DecisionPanelProps {
  decision: Decision | null;
}

export function DecisionPanel({ decision }: DecisionPanelProps) {
  if (!decision) {
    return (
      <div className="bg-gray-800 rounded-lg p-6 border border-gray-700">
        <div className="flex items-center gap-3 mb-4">
          <div className="w-10 h-10 rounded-lg bg-gradient-to-br from-purple-500 to-purple-600 flex items-center justify-center">
            <Brain className="w-5 h-5" />
          </div>
          <div>
            <h2 className="text-xl font-semibold text-white">AI Decision Engine</h2>
            <p className="text-gray-400 text-sm">Gemini 3 Strategic Reasoning</p>
          </div>
        </div>
        <p className="text-gray-500">Awaiting disruption event...</p>
      </div>
    );
  }

  const getDecisionIcon = (decisionType: string) => {
    switch (decisionType) {
      case 'REROUTE':
        return <TrendingUp className="w-5 h-5" />;
      case 'REALLOCATE':
        return <RotateCcw className="w-5 h-5" />;
      case 'BUFFER':
        return <Package className="w-5 h-5" />;
      case 'HOLD':
        return <PauseCircle className="w-5 h-5" />;
      default:
        return <Brain className="w-5 h-5" />;
    }
  };

  const getDecisionColor = (decisionType: string) => {
    switch (decisionType) {
      case 'REROUTE':
        return 'from-blue-500 to-blue-600';
      case 'REALLOCATE':
        return 'from-green-500 to-green-600';
      case 'BUFFER':
        return 'from-orange-500 to-orange-600';
      case 'HOLD':
        return 'from-gray-500 to-gray-600';
      default:
        return 'from-purple-500 to-purple-600';
    }
  };

  const confidenceColor = decision.confidence >= 0.8 ? 'text-green-400' : decision.confidence >= 0.6 ? 'text-yellow-400' : 'text-orange-400';

  return (
    <div className="bg-gray-800 rounded-lg p-6 border border-purple-900/50">
      <div className="flex items-center gap-3 mb-4">
        <div className={`w-10 h-10 rounded-lg bg-gradient-to-br ${getDecisionColor(decision.decision)} flex items-center justify-center`}>
          {getDecisionIcon(decision.decision)}
        </div>
        <div className="flex-1">
          <h2 className="text-xl font-semibold text-white">{decision.decision}</h2>
          <div className="flex items-center gap-3 mt-1">
            <div className="flex items-center gap-1">
              <span className="text-gray-400 text-sm">Confidence:</span>
              <span className={`font-semibold ${confidenceColor}`}>
                {(decision.confidence * 100).toFixed(0)}%
              </span>
            </div>
            {decision.fallback && (
              <span className="px-2 py-0.5 rounded text-xs font-medium bg-yellow-500/20 text-yellow-300">
                Fallback
              </span>
            )}
          </div>
        </div>
        <div className="flex items-center gap-2">
          {decision.risk_acknowledged ? (
            <CheckCircle className="w-5 h-5 text-green-400" />
          ) : (
            <AlertCircle className="w-5 h-5 text-yellow-400" />
          )}
        </div>
      </div>

      <div className="bg-gray-900/50 rounded-lg p-4 border border-gray-700">
        <h3 className="text-sm font-medium text-gray-400 mb-2">Strategic Rationale</h3>
        <p className="text-gray-300 text-sm leading-relaxed">{decision.rationale}</p>
      </div>

      <div className="mt-4 flex items-center gap-2 text-xs text-gray-500">
        <Brain className="w-4 h-4" />
        <span>Powered by Gemini 3 Strategic Reasoning Engine</span>
      </div>
    </div>
  );
}
