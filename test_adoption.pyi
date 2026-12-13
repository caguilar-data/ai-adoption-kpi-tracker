
import pytest

from adoption_metrics import calculate_adoption_kpis


@pytest.mark.parametrize(
    "active_ai_users, total_staff, expected_rate",
    [
        (34, 40, 85.0),
        (48, 60, 80.0),
        (55, 75, 73.3),
        (62, 80, 77.5),
        (1, 3, 33.3),
    ],
)
def test_adoption_rate_pct(active_ai_users, total_staff, expected_rate):
    """Verify adoption percentage is calculated and rounded to one decimal."""
    data = {
        "total_staff": [total_staff],
        "active_ai_users": [active_ai_users],
    }

    result = calculate_adoption_kpis(data)

    assert result.loc[0, "adoption_rate_pct"] == expected_rate


@pytest.mark.parametrize(
    "active_ai_users, total_staff, expected_status",
    [
        (30, 40, "Target Met"),                    # 75.0%
        (34, 40, "Target Met"),                    # 85.0%
        (48, 60, "Target Met"),                    # 80.0%
        (29, 40, "Needs Enablement Coaching"),     # 72.5%
        (55, 75, "Needs Enablement Coaching"),     # 73.3%
        (1, 3, "Needs Enablement Coaching"),       # 33.3%
    ],
)
def test_status_assignment(active_ai_users, total_staff, expected_status):
    """Verify status is assigned correctly at the 75% adoption threshold."""
    data = {
        "total_staff": [total_staff],
        "active_ai_users": [active_ai_users],
    }

    result = calculate_adoption_kpis(data)

    assert result.loc[0, "status"] == expected_status
