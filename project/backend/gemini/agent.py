"""
Gemini 3 agent integration - strategic reasoning engine
"""
import os
import json
import time
import google.generativeai as genai
from .prompts import create_decision_prompt, create_action_descriptions, create_objective_priorities


class GeminiAgent:
    """Gemini 3 strategic decision agent"""

    def __init__(self, api_key=None, model_name="gemini-2.0-flash-exp"):
        self.api_key = api_key or os.getenv('GEMINI_API_KEY')
        if not self.api_key:
            raise ValueError("Gemini API key not found. Set GEMINI_API_KEY environment variable.")

        genai.configure(api_key=self.api_key)

        self.model = genai.GenerativeModel(
            model_name=model_name,
            generation_config={
                "temperature": 0.7,
                "top_p": 0.95,
                "top_k": 40,
                "max_output_tokens": 1024,
            }
        )

        self.max_retries = 3
        self.retry_delay = 2

    def make_decision(self, system_state, metrics_delta):
        """
        Call Gemini to make strategic decision

        Returns structured decision JSON:
        {
            "decision": "REROUTE | REALLOCATE | BUFFER | HOLD",
            "confidence": 0.0-1.0,
            "rationale": "explanation",
            "risk_acknowledged": true
        }
        """
        available_actions = create_action_descriptions()
        objective_priorities = create_objective_priorities()

        prompt = create_decision_prompt(
            system_state=system_state,
            metrics_delta=metrics_delta,
            available_actions=available_actions,
            objective_priorities=objective_priorities
        )

        for attempt in range(self.max_retries):
            try:
                response = self.model.generate_content(prompt)

                decision = self._parse_response(response.text)

                if self._validate_decision(decision):
                    return decision
                else:
                    print(f"Invalid decision format, retrying... (attempt {attempt + 1})")

            except Exception as e:
                print(f"Gemini API error (attempt {attempt + 1}): {str(e)}")

                if attempt < self.max_retries - 1:
                    time.sleep(self.retry_delay * (attempt + 1))
                else:
                    print("Max retries reached, using fallback decision")
                    return self._fallback_decision(system_state, metrics_delta)

        return self._fallback_decision(system_state, metrics_delta)

    def _parse_response(self, response_text):
        """Parse Gemini response and extract JSON"""
        response_text = response_text.strip()

        if response_text.startswith('```json'):
            response_text = response_text[7:]
        if response_text.startswith('```'):
            response_text = response_text[3:]
        if response_text.endswith('```'):
            response_text = response_text[:-3]

        response_text = response_text.strip()

        try:
            decision = json.loads(response_text)
            return decision
        except json.JSONDecodeError as e:
            print(f"JSON parse error: {e}")
            print(f"Response text: {response_text}")

            start = response_text.find('{')
            end = response_text.rfind('}')
            if start != -1 and end != -1:
                json_str = response_text[start:end+1]
                try:
                    return json.loads(json_str)
                except:
                    pass

            raise

    def _validate_decision(self, decision):
        """Validate decision structure"""
        required_fields = ['decision', 'confidence', 'rationale', 'risk_acknowledged']

        for field in required_fields:
            if field not in decision:
                return False

        valid_decisions = ['REROUTE', 'REALLOCATE', 'BUFFER', 'HOLD']
        if decision['decision'] not in valid_decisions:
            return False

        if not isinstance(decision['confidence'], (int, float)):
            return False

        if not (0.0 <= decision['confidence'] <= 1.0):
            return False

        return True

    def _fallback_decision(self, system_state, metrics_delta):
        """Generate safe fallback decision when Gemini fails"""
        service_drop = abs(metrics_delta.get('service_change_pct', 0))
        cost_increase = metrics_delta.get('cost_change_pct', 0)

        if service_drop > 10:
            decision = 'REROUTE'
            rationale = 'Fallback: Service level dropped significantly, activating alternative routes'
        elif cost_increase > 20:
            decision = 'REALLOCATE'
            rationale = 'Fallback: High cost increase detected, reallocating resources'
        else:
            decision = 'HOLD'
            rationale = 'Fallback: Disruption manageable, monitoring situation'

        return {
            'decision': decision,
            'confidence': 0.5,
            'rationale': rationale,
            'risk_acknowledged': True,
            'fallback': True
        }


def create_gemini_agent(api_key=None):
    """Factory function to create Gemini agent"""
    return GeminiAgent(api_key=api_key)
