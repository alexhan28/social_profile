from __future__ import annotations

import json
import os
from typing import Any, Dict, List

from pyvis.network import Network


class PersonaGraphGenerator:
    def __init__(self, input_path: str, output_path: str) -> None:
        self.input_path = input_path
        self.output_path = output_path

    def _load(self) -> Dict[str, Any]:
        with open(self.input_path, "r", encoding="utf-8") as f:
            return json.load(f)

    @staticmethod
    def _node_title(node: Dict[str, Any]) -> str:
        static = node.get("static_identity", {})
        financial = node.get("financial_profile", {})
        social = node.get("social_graph", {})
        dynamic = node.get("dynamic_events", {})

        lines: List[str] = [
            f"ID: {node.get('id', '')}",
            f"Name: {static.get('full_name', node.get('label', ''))}",
            f"Gender: {static.get('gender', '')}",
            f"Nationality: {static.get('nationality', '')}",
            f"Occupation: {static.get('occupation', '')}",
            f"Employer: {static.get('employer', '')}",
            "",
            "Financial Snapshot",
            f"Income Source: {financial.get('income_source', '')}",
            f"Credit Score: {financial.get('credit_score', '')}",
            f"Bank Accounts: {len(financial.get('bank_accounts', []))}",
            f"Payment Methods: {len(financial.get('payment_methods', []))}",
            "",
            "Social Snapshot",
            f"Family Links: {len(social.get('family', []))}",
            f"Work Links: {len(social.get('work', []))}",
            f"Service Links: {len(social.get('service', []))}",
            "",
            "Dynamic Snapshot",
            f"Recent Orders: {len(dynamic.get('recent_orders', []))}",
            f"Recent Transactions: {len(dynamic.get('recent_transactions', []))}",
            f"Recent Communications: {len(dynamic.get('recent_communications', []))}",
        ]
        return "<br>".join(lines)

    @staticmethod
    def _edge_title(edge: Dict[str, Any]) -> str:
        lines = [
            f"Type: {edge.get('relationship_type', '')}",
            f"Subtype: {edge.get('subtype', '')}",
            f"Trust Level: {edge.get('trust_level', '')}",
            f"Contact Frequency: {edge.get('contact_frequency', '')}",
            f"Verification: {edge.get('verification_availability', '')}",
            f"Shared Knowledge: {', '.join(edge.get('shared_knowledge', []))}",
        ]
        return "<br>".join(lines)

    @staticmethod
    def _color_by_relationship(rel_type: str) -> str:
        mapping = {
            "family": "#ef4444",
            "work": "#3b82f6",
            "service": "#10b981",
            "friend": "#8b5cf6",
            "other": "#6b7280",
        }
        return mapping.get(rel_type, mapping["other"])

    def build(self) -> None:
        payload = self._load()
        nodes = payload.get("nodes", [])
        edges = payload.get("edges", [])

        graph = Network(height="850px", width="100%", notebook=False, directed=False)
        graph.barnes_hut()

        for node in nodes:
            node_id = node.get("id")
            label = node.get("label", node_id)
            graph.add_node(
                n_id=node_id,
                label=label,
                title=self._node_title(node),
                shape="dot",
                size=20,
            )

        for edge in edges:
            rel_type = edge.get("relationship_type", "other")
            graph.add_edge(
                source=edge.get("source"),
                to=edge.get("target"),
                title=self._edge_title(edge),
                color=self._color_by_relationship(rel_type),
                label=edge.get("subtype", rel_type),
                width=max(1, int(edge.get("trust_level", 1))),
            )

        graph.set_options(
            """
            {
              "physics": {
                "stabilization": true,
                "barnesHut": {
                  "springLength": 180,
                  "damping": 0.4
                }
              },
              "interaction": {
                "hover": true,
                "tooltipDelay": 150
              },
              "edges": {
                "smooth": {
                  "type": "dynamic"
                },
                "font": {
                  "size": 10,
                  "strokeWidth": 0
                }
              },
              "nodes": {
                "font": {
                  "size": 14
                }
              }
            }
            """
        )

        os.makedirs(os.path.dirname(self.output_path), exist_ok=True)
        graph.show(self.output_path, notebook=False)
