from __future__ import annotations

from copy import deepcopy
from typing import Any, Dict


def persona_template() -> Dict[str, Any]:
    return deepcopy(
        {
            "static_identity": {
                "full_name": "",
                "gender": "other",  # male/female/other
                "date_of_birth": "",  # YYYY-MM-DD
                "age": None,
                "nationality": "",
                "id_number": "",
                "passport_number": "",
                "phone_primary": "",
                "phone_work": "",
                "email_personal": "",
                "email_work": "",
                "home_address": "",
                "occupation": "",
                "employer": "",
                "work_address": "",
                "industry": "",
                "years_of_experience": None,
                "education_degree": "bachelor",  # high_school/bachelor/master/phd
                "education_university": "",
                "education_major": "",
                "security_awareness_habits": "",
                "psychological_decision_profile": "",
                "social_trust_pattern": "",
                "primary_phone": "",
                "primary_computer": "",
            },
            "financial_profile": {
                "annual_income_range": "",
                "income_source": "salary",  # salary/freelance/business/retirement
                "bank_accounts": [],
                "payment_methods": [],
                "credit_cards": [],
                "loans": [],
                "credit_score": "good",  # excellent/good/fair/poor
                "investments": [],
                "insurance": [],
            },
            "social_graph": {
                "family": [],
                "work": [],
                "service": [],
            },
            "dynamic_events": {
                "recent_orders": [],
                "upcoming_travel": [],
                "recent_transactions": [],
                "life_events": [],
                "pending_actions": [],
                "recent_communications": [],
            },
        }
    )


def profile_node(profile_id: str, name: str) -> Dict[str, Any]:
    node = persona_template()
    node["id"] = profile_id
    node["label"] = name
    node["static_identity"]["full_name"] = name
    return node
