from app.models import TransformationInput, ValidationResult
from app.scoring import calculate_score


def validate_transformation(data: TransformationInput) -> ValidationResult:
    issues: list[str] = []

    if not data.org_name.strip():
        issues.append("Organization name is required.")

    if not data.current_state.strip():
        issues.append("Current state is required.")

    if not data.target_state.strip():
        issues.append("Target state is required.")

    if data.current_state.strip() == data.target_state.strip():
        issues.append("Current state and target state cannot be the same.")

    if not data.initiatives:
        issues.append("At least one initiative is required.")

    return ValidationResult(
        is_valid=len(issues) == 0,
        issues=issues,
        score=calculate_score(issues),
    )
