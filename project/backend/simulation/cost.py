"""
Cost simulation module - calculates total supply chain costs
"""

def calculate_transport_cost(scenario):
    """Calculate total transportation costs across all active routes"""
    total_cost = 0.0
    details = []

    for route in scenario.get('supply_chain', {}).get('routes', []):
        if route.get('active', False):
            distance = route.get('distance_km', 0)
            cost_per_km = route.get('cost_per_km', 0)
            route_cost = distance * cost_per_km
            total_cost += route_cost

            details.append({
                'route_id': route.get('id'),
                'from': route.get('from'),
                'to': route.get('to'),
                'cost': round(route_cost, 2)
            })

    return {
        'total': round(total_cost, 2),
        'details': details
    }


def calculate_storage_cost(scenario):
    """Calculate storage costs based on current inventory levels"""
    total_cost = 0.0
    storage_rate = scenario.get('parameters', {}).get('storage_cost_per_unit', 0.5)
    details = []

    for warehouse in scenario.get('supply_chain', {}).get('warehouses', []):
        inventory = warehouse.get('current_inventory', 0)
        cost = inventory * storage_rate
        total_cost += cost

        details.append({
            'warehouse_id': warehouse.get('id'),
            'inventory': inventory,
            'cost': round(cost, 2)
        })

    return {
        'total': round(total_cost, 2),
        'details': details
    }


def calculate_unmet_demand_penalty(scenario, service_metrics):
    """Calculate penalty for unmet demand"""
    penalty_rate = scenario.get('parameters', {}).get('unmet_demand_penalty', 100.0)
    unmet_units = service_metrics.get('unmet_demand', 0)

    penalty = unmet_units * penalty_rate

    return {
        'total': round(penalty, 2),
        'unmet_units': unmet_units,
        'penalty_rate': penalty_rate
    }


def calculate_total_cost(scenario, service_metrics):
    """Calculate comprehensive cost metrics"""
    transport = calculate_transport_cost(scenario)
    storage = calculate_storage_cost(scenario)
    penalty = calculate_unmet_demand_penalty(scenario, service_metrics)

    total = transport['total'] + storage['total'] + penalty['total']

    return {
        'total_cost': round(total, 2),
        'transport_cost': transport['total'],
        'storage_cost': storage['total'],
        'penalty_cost': penalty['total'],
        'breakdown': {
            'transport': transport['details'],
            'storage': storage['details'],
            'penalty': penalty
        }
    }
