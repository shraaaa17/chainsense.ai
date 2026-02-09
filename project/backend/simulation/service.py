"""
Service level simulation module - calculates demand fulfillment metrics
"""

def calculate_service_level(scenario):
    """Calculate service level as fulfilled demand / total demand"""
    warehouses = scenario.get('supply_chain', {}).get('warehouses', [])
    demand_list = scenario.get('supply_chain', {}).get('demand', [])

    total_demand = sum(d.get('required_units', 0) for d in demand_list)
    total_available = sum(w.get('current_inventory', 0) for w in warehouses)

    fulfilled = min(total_available, total_demand)
    unmet = max(0, total_demand - total_available)

    service_level = (fulfilled / total_demand * 100) if total_demand > 0 else 100.0

    warehouse_details = []
    for warehouse in warehouses:
        wh_demand = next(
            (d.get('required_units', 0) for d in demand_list if d.get('warehouse_id') == warehouse.get('id')),
            0
        )
        wh_inventory = warehouse.get('current_inventory', 0)
        wh_fulfilled = min(wh_inventory, wh_demand)
        wh_unmet = max(0, wh_demand - wh_inventory)

        warehouse_details.append({
            'warehouse_id': warehouse.get('id'),
            'demand': wh_demand,
            'inventory': wh_inventory,
            'fulfilled': wh_fulfilled,
            'unmet': wh_unmet,
            'service_level': round((wh_fulfilled / wh_demand * 100) if wh_demand > 0 else 100.0, 2)
        })

    return {
        'service_level_pct': round(service_level, 2),
        'total_demand': total_demand,
        'fulfilled_demand': fulfilled,
        'unmet_demand': unmet,
        'warehouse_details': warehouse_details
    }


def calculate_capacity_utilization(scenario):
    """Calculate capacity utilization across routes and warehouses"""
    routes = scenario.get('supply_chain', {}).get('routes', [])
    warehouses = scenario.get('supply_chain', {}).get('warehouses', [])

    active_routes = [r for r in routes if r.get('active', False)]
    total_route_capacity = sum(r.get('capacity', 0) for r in active_routes)
    avg_route_utilization = len(active_routes) / len(routes) * 100 if routes else 0

    warehouse_utilization = []
    for wh in warehouses:
        capacity = wh.get('capacity', 1)
        inventory = wh.get('current_inventory', 0)
        utilization = (inventory / capacity * 100) if capacity > 0 else 0

        warehouse_utilization.append({
            'warehouse_id': wh.get('id'),
            'utilization_pct': round(utilization, 2),
            'inventory': inventory,
            'capacity': capacity
        })

    avg_wh_utilization = sum(w['utilization_pct'] for w in warehouse_utilization) / len(warehouse_utilization) if warehouse_utilization else 0

    return {
        'route_utilization_pct': round(avg_route_utilization, 2),
        'warehouse_utilization_pct': round(avg_wh_utilization, 2),
        'active_routes': len(active_routes),
        'total_routes': len(routes),
        'warehouse_details': warehouse_utilization
    }
