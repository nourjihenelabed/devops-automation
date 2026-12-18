from typing import Any, TypedDict


class InvestigationState(TypedDict, total=False):
    """Shared state passed between every agent in the investigation pipeline."""

    incident_id: str
    job_name: str
    build_number: int

    # Jenkins credentials — present when investigating a real build, empty for synthetic.
    jenkins_url: str
    jenkins_username: str
    jenkins_api_token: str

    # Live evidence collected for the exact build under investigation.
    evidence: dict[str, Any]

    # Each agent writes its report into the field below it.
    monitoring_report: str
    diagnosis_report: str
    remediation_report: str
