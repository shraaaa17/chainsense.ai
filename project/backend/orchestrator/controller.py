"""
Orchestrator controller - manages the autonomous decision loop
"""
import json
import copy
from simulation import cost, service, resilience, sustainability
from disruption.disruption_engine import create_disruption_engine
from gemini.agent import create_gemini_agent


class SupplyChainOrchestrator:
    """Main orchestrator for autonomous supply chain decision-making"""

    def __init__(self, scenario_path, gemini_api_key=None):
        self.scenario_path = scenario_path
        self.scenario = self._load_scenario()
        self.disruption_engine = create_disruption_engine()
        self.gemini_agent = create_gemini_agent(api_key=gemini_api_key)

        self.baseline_metrics = None
        self.current_metrics = None
        self.disruption_applied = None
        self.decision_history = []

    def _load_scenario(self):
        """Load supply chain scenario from JSON"""
        with open(self.scenario_path, 'r') as f:
            return json.load(f)

    def run_simulation(self, scenario_data):
        """Run complete simulation and calculate all metrics"""
        service_metrics = service.calculate_service_level(scenario_data)

        cost_metrics = cost.calculate_total_cost(scenario_data, service_metrics)

        resilience_metrics = resilience.calculate_resilience_metrics(
            scenario_data,
            disruption_info=self.disruption_applied if self.disruption_applied else None
        )

        sustainability_metrics = sustainability.calculate_sustainability_metrics(scenario_data)

        capacity_util = service.calculate_capacity_utilization(scenario_data)

        return {
            'cost': cost_metrics,
            'service': service_metrics,
            'resilience': resilience_metrics,
            'sustainability': sustainability_metrics,
            'capacity': capacity_util
        }

    def calculate_baseline(self):
        """Calculate baseline metrics before disruption"""
        print("📊 Calculating baseline metrics...")

        self.baseline_metrics = self.run_simulation(self.scenario)

        print(f"✅ Baseline calculated:")
        print(f"   - Total Cost: ${self.baseline_metrics['cost']['total_cost']:,.2f}")
        print(f"   - Service Level: {self.baseline_metrics['service']['service_level_pct']:.1f}%")
        print(f"   - Resilience Score: {self.baseline_metrics['resilience']['resilience_score']:.1f}")
        print(f"   - Sustainability Score: {self.baseline_metrics['sustainability']['sustainability_score']:.1f}")

        return self.baseline_metrics

    def inject_disruption(self, disruption_type=None):
        """Inject a disruption event"""
        print("\n🌩 Generating disruption event...")

        disruption = self.disruption_engine.generate_disruption(self.scenario, disruption_type)

        print(f"⚠️  Disruption: {disruption['name']}")
        print(f"   - Severity: {disruption['severity']}")
        print(f"   - Impact: {disruption['impact_pct']:.1f}%")
        print(f"   - Description: {disruption['description']}")

        self.disruption_applied = disruption

        disrupted_scenario = self.disruption_engine.apply_disruption(self.scenario, disruption)

        disrupted_metrics = self.run_simulation(disrupted_scenario)

        print(f"\n📉 Post-disruption metrics:")
        print(f"   - Total Cost: ${disrupted_metrics['cost']['total_cost']:,.2f}")
        print(f"   - Service Level: {disrupted_metrics['service']['service_level_pct']:.1f}%")
        print(f"   - Resilience Score: {disrupted_metrics['resilience']['resilience_score']:.1f}")
        print(f"   - Sustainability Score: {disrupted_metrics['sustainability']['sustainability_score']:.1f}")

        self.current_metrics = disrupted_metrics
        self.scenario = disrupted_scenario

        return disruption, disrupted_metrics

    def call_gemini_decision(self):
        """Call Gemini agent to make strategic decision"""
        print("\n🤖 Calling Gemini strategic reasoning agent...")

        system_state = {
            'active_routes': self.current_metrics['capacity']['active_routes'],
            'total_routes': self.current_metrics['capacity']['total_routes'],
            'warehouse_utilization': self.current_metrics['capacity']['warehouse_utilization_pct'],
            'service_level': self.current_metrics['service']['service_level_pct'],
            'disruption_type': self.disruption_applied['type'] if self.disruption_applied else 'None',
            'disruption_severity': self.disruption_applied['severity'] if self.disruption_applied else 'None',
            'disruption_description': self.disruption_applied['description'] if self.disruption_applied else 'No disruption'
        }

        metrics_delta = self._calculate_metrics_delta()

        decision = self.gemini_agent.make_decision(system_state, metrics_delta)

        print(f"✅ Decision received:")
        print(f"   - Action: {decision['decision']}")
        print(f"   - Confidence: {decision['confidence']:.2f}")
        print(f"   - Rationale: {decision['rationale']}")
        print(f"   - Fallback: {decision.get('fallback', False)}")

        self.decision_history.append({
            'disruption': self.disruption_applied,
            'decision': decision,
            'metrics_before': self.current_metrics,
            'system_state': system_state
        })

        return decision

    def apply_decision(self, decision):
        """Apply Gemini's decision to the scenario"""
        print(f"\n⚙️  Applying decision: {decision['decision']}...")

        decision_action = decision['decision']

        if decision_action == 'REROUTE':
            self._apply_reroute()
        elif decision_action == 'REALLOCATE':
            self._apply_reallocate()
        elif decision_action == 'BUFFER':
            self._apply_buffer()
        elif decision_action == 'HOLD':
            self._apply_hold()

        post_decision_metrics = self.run_simulation(self.scenario)

        print(f"✅ Post-decision metrics:")
        print(f"   - Total Cost: ${post_decision_metrics['cost']['total_cost']:,.2f}")
        print(f"   - Service Level: {post_decision_metrics['service']['service_level_pct']:.1f}%")
        print(f"   - Resilience Score: {post_decision_metrics['resilience']['resilience_score']:.1f}")
        print(f"   - Sustainability Score: {post_decision_metrics['sustainability']['sustainability_score']:.1f}")

        self.current_metrics = post_decision_metrics

        return post_decision_metrics

    def _apply_reroute(self):
        """Activate alternative routes"""
        inactive_routes = [r for r in self.scenario['supply_chain']['routes'] if not r['active']]

        if inactive_routes:
            for route in inactive_routes[:2]:
                route['active'] = True
            print(f"   ✓ Activated {min(2, len(inactive_routes))} backup routes")
        else:
            print(f"   ⚠️  No inactive routes available")

    def _apply_reallocate(self):
        """Redistribute inventory across warehouses"""
        warehouses = self.scenario['supply_chain']['warehouses']

        total_inventory = sum(w['current_inventory'] for w in warehouses)
        total_demand = sum(d['required_units'] for d in self.scenario['supply_chain']['demand'])

        for warehouse in warehouses:
            wh_demand = next(
                (d['required_units'] for d in self.scenario['supply_chain']['demand'] if d['warehouse_id'] == warehouse['id']),
                0
            )

            target_inventory = int(total_inventory * (wh_demand / total_demand)) if total_demand > 0 else warehouse['current_inventory']
            target_inventory = min(target_inventory, warehouse['capacity'])

            warehouse['current_inventory'] = target_inventory

        print(f"   ✓ Redistributed inventory across {len(warehouses)} warehouses")

    def _apply_buffer(self):
        """Increase buffer stock levels"""
        for warehouse in self.scenario['supply_chain']['warehouses']:
            buffer_increase = int(warehouse['capacity'] * 0.1)
            new_inventory = min(warehouse['current_inventory'] + buffer_increase, warehouse['capacity'])
            warehouse['current_inventory'] = new_inventory

        print(f"   ✓ Increased buffer stock by 10%")

    def _apply_hold(self):
        """No action - maintain current state"""
        print(f"   ✓ Maintaining current configuration")

    def _calculate_metrics_delta(self):
        """Calculate delta between baseline and current metrics"""
        if not self.baseline_metrics or not self.current_metrics:
            return {}

        cost_before = self.baseline_metrics['cost']['total_cost']
        cost_after = self.current_metrics['cost']['total_cost']
        cost_change = ((cost_after - cost_before) / cost_before * 100) if cost_before > 0 else 0

        service_before = self.baseline_metrics['service']['service_level_pct']
        service_after = self.current_metrics['service']['service_level_pct']
        service_change = service_after - service_before

        resilience_before = self.baseline_metrics['resilience']['resilience_score']
        resilience_after = self.current_metrics['resilience']['resilience_score']
        resilience_change = ((resilience_after - resilience_before) / resilience_before * 100) if resilience_before > 0 else 0

        sustainability_before = self.baseline_metrics['sustainability']['sustainability_score']
        sustainability_after = self.current_metrics['sustainability']['sustainability_score']
        sustainability_change = ((sustainability_after - sustainability_before) / sustainability_before * 100) if sustainability_before > 0 else 0

        return {
            'cost_before': cost_before,
            'cost_after': cost_after,
            'cost_change_pct': cost_change,
            'service_before': service_before,
            'service_after': service_after,
            'service_change_pct': service_change,
            'resilience_before': resilience_before,
            'resilience_after': resilience_after,
            'resilience_change_pct': resilience_change,
            'sustainability_before': sustainability_before,
            'sustainability_after': sustainability_after,
            'sustainability_change_pct': sustainability_change
        }

    def run_full_cycle(self, disruption_type=None):
        """Run complete autonomous decision cycle"""
        print("=" * 80)
        print("🚀 CHAINSENSE AI - AUTONOMOUS SUPPLY CHAIN DECISION SYSTEM")
        print("=" * 80)

        self.calculate_baseline()

        disruption, disrupted_metrics = self.inject_disruption(disruption_type)

        decision = self.call_gemini_decision()

        final_metrics = self.apply_decision(decision)

        print("\n" + "=" * 80)
        print("📊 FINAL COMPARISON")
        print("=" * 80)

        self._print_comparison(self.baseline_metrics, disrupted_metrics, final_metrics)

        return {
            'baseline_metrics': self.baseline_metrics,
            'disrupted_metrics': disrupted_metrics,
            'final_metrics': final_metrics,
            'disruption': disruption,
            'decision': decision,
            'metrics_delta': self._calculate_metrics_delta()
        }

    def _print_comparison(self, baseline, disrupted, final):
        """Print comparison table of metrics"""
        print(f"\n{'Metric':<20} {'Baseline':>15} {'Disrupted':>15} {'Final':>15} {'Recovery':>15}")
        print("-" * 82)

        cost_base = baseline['cost']['total_cost']
        cost_dis = disrupted['cost']['total_cost']
        cost_fin = final['cost']['total_cost']
        cost_recovery = ((cost_base - cost_fin) / (cost_base - cost_dis) * 100) if (cost_base - cost_dis) != 0 else 0

        print(f"{'Total Cost':<20} ${cost_base:>14,.2f} ${cost_dis:>14,.2f} ${cost_fin:>14,.2f} {cost_recovery:>14.1f}%")

        service_base = baseline['service']['service_level_pct']
        service_dis = disrupted['service']['service_level_pct']
        service_fin = final['service']['service_level_pct']
        service_recovery = ((service_fin - service_dis) / (service_base - service_dis) * 100) if (service_base - service_dis) != 0 else 100

        print(f"{'Service Level':<20} {service_base:>14.1f}% {service_dis:>14.1f}% {service_fin:>14.1f}% {service_recovery:>14.1f}%")

        res_base = baseline['resilience']['resilience_score']
        res_dis = disrupted['resilience']['resilience_score']
        res_fin = final['resilience']['resilience_score']
        res_recovery = ((res_fin - res_dis) / (res_base - res_dis) * 100) if (res_base - res_dis) != 0 else 100

        print(f"{'Resilience':<20} {res_base:>15.1f} {res_dis:>15.1f} {res_fin:>15.1f} {res_recovery:>14.1f}%")

        sus_base = baseline['sustainability']['sustainability_score']
        sus_dis = disrupted['sustainability']['sustainability_score']
        sus_fin = final['sustainability']['sustainability_score']
        sus_recovery = ((sus_fin - sus_dis) / (sus_base - sus_dis) * 100) if (sus_base - sus_dis) != 0 else 100

        print(f"{'Sustainability':<20} {sus_base:>15.1f} {sus_dis:>15.1f} {sus_fin:>15.1f} {sus_recovery:>14.1f}%")
