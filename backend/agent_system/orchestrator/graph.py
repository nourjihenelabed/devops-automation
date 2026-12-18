"""Investigation pipeline: Monitoring -> Diagnosis -> Remediation.

The graph wiring is in place; the agent nodes are still placeholders.
See docs/roadmap.md for what each one will do.
"""
from langgraph.graph import StateGraph, END

from .state import InvestigationState


def run_monitoring(state: InvestigationState) -> InvestigationState:
    # TODO: read the build's console log and metrics, report what failed.
    return {**state, "monitoring_report": ""}


def run_diagnosis(state: InvestigationState) -> InvestigationState:
    # TODO: find the root cause from the monitoring report and the evidence.
    return {**state, "diagnosis_report": ""}


def run_remediation(state: InvestigationState) -> InvestigationState:
    # TODO: propose concrete steps to fix the failure.
    return {**state, "remediation_report": ""}


def build_investigation_graph():
    graph = StateGraph(InvestigationState)

    graph.add_node("monitoring", run_monitoring)
    graph.add_node("diagnosis", run_diagnosis)
    graph.add_node("remediation", run_remediation)

    graph.set_entry_point("monitoring")
    graph.add_edge("monitoring", "diagnosis")
    graph.add_edge("diagnosis", "remediation")
    graph.add_edge("remediation", END)

    return graph.compile()


investigation_graph = build_investigation_graph()
