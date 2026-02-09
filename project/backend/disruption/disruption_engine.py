"""
Disruption engine - simulates real-world supply chain disruptions
"""
import random
import copy


class DisruptionEngine:
    """Generates and applies supply chain disruptions"""

    DISRUPTION_TYPES = {
        'weather': {
            'name': 'Severe Weather Event',
            'probability': 0.3,
            'impact_range': (20, 60)
        },
        'capacity_loss': {
            'name': 'Capacity Reduction',
            'probability': 0.25,
            'impact_range': (15, 50)
        },
        'route_failure': {
            'name': 'Route Disruption',
            'probability': 0.2,
            'impact_range': (30, 70)
        },
        'demand_surge': {
            'name': 'Unexpected Demand Surge',
            'probability': 0.15,
            'impact_range': (10, 40)
        },
        'supplier_delay': {
            'name': 'Supplier Delay',
            'probability': 0.1,
            'impact_range': (20, 50)
        }
    }

    def __init__(self, seed=None):
        if seed:
            random.seed(seed)

    def generate_disruption(self, scenario, disruption_type=None):
        """Generate a random or specific disruption"""
        if disruption_type and disruption_type not in self.DISRUPTION_TYPES:
            disruption_type = None

        if not disruption_type:
            disruption_type = random.choice(list(self.DISRUPTION_TYPES.keys()))

        disruption_config = self.DISRUPTION_TYPES[disruption_type]

        impact_pct = random.uniform(*disruption_config['impact_range'])

        disruption = {
            'type': disruption_type,
            'name': disruption_config['name'],
            'severity': 'HIGH' if impact_pct > 50 else 'MEDIUM' if impact_pct > 30 else 'LOW',
            'impact_pct': round(impact_pct, 2),
            'description': self._generate_description(disruption_type, impact_pct)
        }

        if disruption_type == 'weather':
            disruption['affected_routes'] = self._select_affected_routes(scenario, impact_pct)
            disruption['capacity_loss_pct'] = impact_pct
        elif disruption_type == 'capacity_loss':
            disruption['affected_warehouses'] = self._select_affected_warehouses(scenario, impact_pct)
            disruption['capacity_loss_pct'] = impact_pct
        elif disruption_type == 'route_failure':
            disruption['affected_routes'] = self._select_affected_routes(scenario, impact_pct, min_routes=1)
            disruption['capacity_loss_pct'] = impact_pct
        elif disruption_type == 'demand_surge':
            disruption['demand_increase_pct'] = impact_pct
            disruption['affected_warehouses'] = self._select_affected_warehouses(scenario, impact_pct)
        elif disruption_type == 'supplier_delay':
            disruption['delay_days'] = int(impact_pct / 10) + 1
            disruption['affected_routes'] = self._select_affected_routes(scenario, impact_pct)

        return disruption

    def apply_disruption(self, scenario, disruption):
        """Apply disruption to scenario and return modified scenario"""
        scenario_copy = copy.deepcopy(scenario)

        disruption_type = disruption['type']

        if disruption_type == 'weather' or disruption_type == 'route_failure':
            affected_routes = disruption.get('affected_routes', [])
            for route_id in affected_routes:
                for route in scenario_copy['supply_chain']['routes']:
                    if route['id'] == route_id:
                        route['active'] = False

        elif disruption_type == 'capacity_loss':
            affected_warehouses = disruption.get('affected_warehouses', [])
            capacity_loss_pct = disruption.get('capacity_loss_pct', 0)

            for wh_id in affected_warehouses:
                for warehouse in scenario_copy['supply_chain']['warehouses']:
                    if warehouse['id'] == wh_id:
                        reduction = int(warehouse['capacity'] * capacity_loss_pct / 100)
                        warehouse['capacity'] = max(0, warehouse['capacity'] - reduction)
                        warehouse['current_inventory'] = min(warehouse['current_inventory'], warehouse['capacity'])

        elif disruption_type == 'demand_surge':
            affected_warehouses = disruption.get('affected_warehouses', [])
            increase_pct = disruption.get('demand_increase_pct', 0)

            for wh_id in affected_warehouses:
                for demand in scenario_copy['supply_chain']['demand']:
                    if demand['warehouse_id'] == wh_id:
                        increase = int(demand['required_units'] * increase_pct / 100)
                        demand['required_units'] += increase

        elif disruption_type == 'supplier_delay':
            affected_routes = disruption.get('affected_routes', [])
            for route_id in affected_routes:
                for route in scenario_copy['supply_chain']['routes']:
                    if route['id'] == route_id:
                        route['cost_per_km'] *= 1.5

        return scenario_copy

    def _select_affected_routes(self, scenario, impact_pct, min_routes=0):
        """Select routes to be affected based on impact percentage"""
        routes = scenario['supply_chain']['routes']
        num_routes = len(routes)

        num_affected = max(min_routes, int(num_routes * impact_pct / 100))
        num_affected = min(num_affected, num_routes)

        affected = random.sample([r['id'] for r in routes], num_affected)

        return affected

    def _select_affected_warehouses(self, scenario, impact_pct):
        """Select warehouses to be affected based on impact percentage"""
        warehouses = scenario['supply_chain']['warehouses']
        num_warehouses = len(warehouses)

        num_affected = max(1, int(num_warehouses * impact_pct / 100))
        num_affected = min(num_affected, num_warehouses)

        affected = random.sample([w['id'] for w in warehouses], num_affected)

        return affected

    def _generate_description(self, disruption_type, impact_pct):
        """Generate human-readable description of disruption"""
        descriptions = {
            'weather': f'Severe weather conditions have impacted transportation routes, causing {impact_pct:.0f}% reduction in capacity.',
            'capacity_loss': f'Warehouse capacity has been reduced by {impact_pct:.0f}% due to operational constraints.',
            'route_failure': f'Critical transportation routes have failed, affecting {impact_pct:.0f}% of network capacity.',
            'demand_surge': f'Unexpected demand surge of {impact_pct:.0f}% detected across distribution centers.',
            'supplier_delay': f'Supplier delays are causing {impact_pct:.0f}% impact on delivery schedules.'
        }

        return descriptions.get(disruption_type, 'Supply chain disruption detected.')


def create_disruption_engine(seed=None):
    """Factory function to create disruption engine"""
    return DisruptionEngine(seed=seed)
