import type {RiskLevel} from '../../types/legal';
export function RiskScoreBadge({level}:{level:RiskLevel}){return <span className="inline-flex rounded-full border px-3 py-1 text-xs font-semibold">{level}</span>}
