"""
Sustainability simulation module - calculates environmental impact metrics
"""

def calculate_transport_emissions(scenario):
    """Calculate CO2 emissions from transportation"""
    total_emissions = 0.0
    details = []

    for route in scenario.get('supply_chain', {}).get('routes', []):
        if route.get('active', False):
            distance = route.get('distance_km', 0)
            co2_per_km = route.get('co2_per_km', 0)
            emissions = distance * co2_per_km
            total_emissions += emissions

            details.append({
                'route_id': route.get('id'),
                'transport_mode': route.get('transport_mode'),
                'distance_km': distance,
                'co2_kg': round(emissions, 2)
            })

    return {
        'total_co2_kg': round(total_emissions, 2),
        'details': details
    }


def calculate_mode_efficiency(scenario):
    """Calculate transport mode efficiency scores"""
    routes = scenario.get('supply_chain', {}).get('routes', [])
    active_routes = [r for r in routes if r.get('active', False)]

    mode_stats = {}
    for route in active_routes:
        mode = route.get('transport_mode', 'unknown')
        if mode not in mode_stats:
            mode_stats[mode] = {
                'count': 0,
                'total_distance': 0,
                'total_emissions': 0,
                'avg_co2_per_km': 0
            }

        distance = route.get('distance_km', 0)
        co2_per_km = route.get('co2_per_km', 0)
        emissions = distance * co2_per_km

        mode_stats[mode]['count'] += 1
        mode_stats[mode]['total_distance'] += distance
        mode_stats[mode]['total_emissions'] += emissions
        mode_stats[mode]['avg_co2_per_km'] = co2_per_km

    mode_breakdown = []
    for mode, stats in mode_stats.items():
        efficiency_score = 100 - (stats['avg_co2_per_km'] * 100)
        mode_breakdown.append({
            'mode': mode,
            'route_count': stats['count'],
            'total_distance_km': stats['total_distance'],
            'total_co2_kg': round(stats['total_emissions'], 2),
            'avg_co2_per_km': stats['avg_co2_per_km'],
            'efficiency_score': round(max(0, efficiency_score), 2)
        })

    return {
        'mode_breakdown': mode_breakdown,
        'total_modes_used': len(mode_stats)
    }


def calculate_carbon_footprint_score(scenario):
    """Calculate overall carbon footprint score (0-100, higher is better)"""
    emissions_data = calculate_transport_emissions(scenario)
    total_emissions = emissions_data['total_co2_kg']

    routes = scenario.get('supply_chain', {}).get('routes', [])
    active_routes = [r for r in routes if r.get('active', False)]

    total_distance = sum(r.get('distance_km', 0) for r in active_routes)

    avg_emissions_per_km = total_emissions / total_distance if total_distance > 0 else 0

    baseline_emissions = 0.3

    if avg_emissions_per_km <= 0.05:
        score = 100
    elif avg_emissions_per_km >= baseline_emissions:
        score = 0
    else:
        score = 100 - ((avg_emissions_per_km - 0.05) / (baseline_emissions - 0.05) * 100)

    return {
        'carbon_score': round(max(0, min(100, score)), 2),
        'total_emissions_kg': total_emissions,
        'total_distance_km': total_distance,
        'avg_emissions_per_km': round(avg_emissions_per_km, 3),
        'rating': 'EXCELLENT' if score >= 80 else 'GOOD' if score >= 60 else 'FAIR' if score >= 40 else 'POOR'
    }


def calculate_sustainability_metrics(scenario):
    """Calculate comprehensive sustainability metrics"""
    emissions = calculate_transport_emissions(scenario)
    mode_efficiency = calculate_mode_efficiency(scenario)
    footprint = calculate_carbon_footprint_score(scenario)

    return {
        'sustainability_score': footprint['carbon_score'],
        'emissions': emissions,
        'mode_efficiency': mode_efficiency,
        'carbon_footprint': footprint
    }
