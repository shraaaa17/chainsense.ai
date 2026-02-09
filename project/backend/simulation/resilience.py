"""
Resilience simulation module - calculates supply chain resilience metrics
"""

def calculate_redundancy_score(scenario):
    """Calculate network redundancy based on alternative routes and capacity"""
    routes = scenario.get('supply_chain', {}).get('routes', [])
    warehouses = scenario.get('supply_chain', {}).get('warehouses', [])

    active_routes = [r for r in routes if r.get('active', False)]
    inactive_routes = [r for r in routes if not r.get('active', False)]

    route_redundancy = len(active_routes) / len(routes) * 100 if routes else 0

    warehouse_connections = {}
    for route in active_routes:
        from_wh = route.get('from')
        to_wh = route.get('to')

        if from_wh not in warehouse_connections:
            warehouse_connections[from_wh] = set()
        if to_wh not in warehouse_connections:
            warehouse_connections[to_wh] = set()

        warehouse_connections[from_wh].add(to_wh)
        warehouse_connections[to_wh].add(from_wh)

    avg_connections = sum(len(conns) for conns in warehouse_connections.values()) / len(warehouses) if warehouses else 0
    connectivity_score = min(100, avg_connections / len(warehouses) * 100) if warehouses else 0

    return {
        'redundancy_score': round((route_redundancy + connectivity_score) / 2, 2),
        'route_redundancy_pct': round(route_redundancy, 2),
        'connectivity_score': round(connectivity_score, 2),
        'active_routes': len(active_routes),
        'inactive_routes': len(inactive_routes),
        'avg_connections_per_warehouse': round(avg_connections, 2)
    }


def calculate_capacity_resilience(scenario):
    """Calculate resilience based on spare capacity"""
    warehouses = scenario.get('supply_chain', {}).get('warehouses', [])
    routes = scenario.get('supply_chain', {}).get('routes', [])

    total_wh_capacity = sum(w.get('capacity', 0) for w in warehouses)
    total_wh_inventory = sum(w.get('current_inventory', 0) for w in warehouses)
    spare_wh_capacity = total_wh_capacity - total_wh_inventory

    wh_buffer_pct = (spare_wh_capacity / total_wh_capacity * 100) if total_wh_capacity > 0 else 0

    active_routes = [r for r in routes if r.get('active', False)]
    total_route_capacity = sum(r.get('capacity', 0) for r in active_routes)

    route_capacity_score = min(100, (total_route_capacity / 20000) * 100) if total_route_capacity > 0 else 0

    return {
        'capacity_resilience_score': round((wh_buffer_pct + route_capacity_score) / 2, 2),
        'warehouse_buffer_pct': round(wh_buffer_pct, 2),
        'spare_capacity': spare_wh_capacity,
        'total_capacity': total_wh_capacity,
        'route_capacity_score': round(route_capacity_score, 2)
    }


def calculate_disruption_impact(scenario, disruption_info=None):
    """Calculate impact score of current or potential disruptions"""
    if not disruption_info:
        return {
            'impact_score': 0.0,
            'affected_routes': 0,
            'affected_capacity': 0,
            'recovery_potential': 100.0
        }

    affected_routes = disruption_info.get('affected_routes', [])
    capacity_loss = disruption_info.get('capacity_loss_pct', 0)

    routes = scenario.get('supply_chain', {}).get('routes', [])
    total_routes = len(routes)

    route_impact = (len(affected_routes) / total_routes * 100) if total_routes > 0 else 0

    impact_score = (route_impact + capacity_loss) / 2

    active_routes = [r for r in routes if r.get('active', False)]
    recovery_potential = (len(active_routes) / total_routes * 100) if total_routes > 0 else 0

    return {
        'impact_score': round(impact_score, 2),
        'affected_routes': len(affected_routes),
        'capacity_loss_pct': capacity_loss,
        'recovery_potential': round(recovery_potential, 2),
        'severity': 'HIGH' if impact_score > 50 else 'MEDIUM' if impact_score > 25 else 'LOW'
    }


def calculate_resilience_metrics(scenario, disruption_info=None):
    """Calculate comprehensive resilience metrics"""
    redundancy = calculate_redundancy_score(scenario)
    capacity = calculate_capacity_resilience(scenario)
    impact = calculate_disruption_impact(scenario, disruption_info)

    overall_score = (redundancy['redundancy_score'] + capacity['capacity_resilience_score']) / 2

    if disruption_info:
        overall_score = overall_score * (1 - impact['impact_score'] / 100)

    return {
        'resilience_score': round(overall_score, 2),
        'redundancy': redundancy,
        'capacity': capacity,
        'disruption_impact': impact
    }
