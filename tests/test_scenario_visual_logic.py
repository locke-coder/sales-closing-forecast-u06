import pandas as pd

import app
from src.visualization_builder import build_strategy_arrival_compare_source


def _overachievement_same_forecast() -> pd.DataFrame:
    return pd.DataFrame(
        [
            {
                "scenario_id": "F1_O1",
                "strategy_type": "OVERACHIEVEMENT",
                "monthly_target": 100.0,
                "forecast_after_provision": 130.0,
                "target_variance": 30.0,
                "revised_monthly_target": 100.0,
                "remaining_surplus_buffer": 30.0,
                "stretch_uplift": 0.0,
                "relief_amount": 0.0,
                "minimum_remaining_to_hit_target": 0.0,
                "recommended_action": "버퍼 유지",
            },
            {
                "scenario_id": "F1_O2",
                "strategy_type": "OVERACHIEVEMENT",
                "monthly_target": 100.0,
                "forecast_after_provision": 130.0,
                "target_variance": 30.0,
                "revised_monthly_target": 116.0,
                "remaining_surplus_buffer": 14.0,
                "stretch_uplift": 16.0,
                "relief_amount": 0.0,
                "minimum_remaining_to_hit_target": 0.0,
                "recommended_action": "상향 목표 전환",
            },
            {
                "scenario_id": "F1_O3",
                "strategy_type": "OVERACHIEVEMENT",
                "monthly_target": 100.0,
                "forecast_after_provision": 130.0,
                "target_variance": 30.0,
                "revised_monthly_target": 100.0,
                "remaining_surplus_buffer": 30.0,
                "stretch_uplift": 0.0,
                "relief_amount": 6.0,
                "minimum_remaining_to_hit_target": 0.0,
                "recommended_action": "품질 방어",
            },
        ]
    )


def test_same_overachievement_forecast_falls_back_to_operation_basis() -> None:
    source = build_strategy_arrival_compare_source(_overachievement_same_forecast(), "F1_O1")

    assert source.attrs["identical_forecast_values"]
    assert source.attrs["fallback_used"]
    assert source.attrs["display_mode"] == "table"
    assert source.attrs["classification"] == "TRUE_IDENTICAL_BY_DESIGN"
    assert source.attrs["compare_metric"] == "revised_monthly_target"


def test_same_forecast_values_are_not_perturbed_for_visual_difference() -> None:
    source = build_strategy_arrival_compare_source(_overachievement_same_forecast(), "F1_O1")

    assert source["forecast_after_provision"].tolist() == [130.0, 130.0, 130.0]
    assert source["compare_value"].tolist() == [100.0, 116.0, 100.0]


def test_active_strategy_group_follows_current_target_status() -> None:
    assert app.active_strategy_suffixes_for_status("OVER_TARGET") == ("O1", "O2", "O3")
    assert app.active_strategy_suffixes_for_status("UNDER_TARGET") == ("P1", "P2", "P3")
    assert app.active_strategy_suffixes_for_status("ON_TARGET") == ("N1", "N2", "N3")


def test_active_strategy_card_badge_and_class_are_generated() -> None:
    html = app._strategy_section_cards_html(
        _overachievement_same_forecast(),
        "F1",
        ("O1", "O2", "O3"),
        {
            "O1": "O1_TARGET_HOLD_BUFFER",
            "O2": "O2_STRETCH_TARGET_CAPTURE",
            "O3": "O3_QUALITY_GUARD_RELIEF",
        },
        is_active=True,
        selected_strategy_key="O2",
    )

    assert "권장" in html
    assert "is-recommended-badge" in html
    assert "권장 · 현재 관리 대상" not in html
    assert "strategy-card-active" in html
    assert "P1" not in html


def test_all_identical_strategy_core_values_can_be_classified_for_logic_review() -> None:
    scenarios = pd.DataFrame(
        [
            {
                "scenario_id": "F1_O1",
                "strategy_type": "OVERACHIEVEMENT",
                "monthly_target": 100.0,
                "forecast_after_provision": 130.0,
                "target_variance": 30.0,
                "revised_monthly_target": 100.0,
                "remaining_surplus_buffer": 30.0,
                "stretch_uplift": 0.0,
                "relief_amount": 0.0,
                "minimum_remaining_to_hit_target": 0.0,
                "recommended_action": "동일 조치",
            },
            {
                "scenario_id": "F1_O2",
                "strategy_type": "OVERACHIEVEMENT",
                "monthly_target": 100.0,
                "forecast_after_provision": 130.0,
                "target_variance": 30.0,
                "revised_monthly_target": 100.0,
                "remaining_surplus_buffer": 30.0,
                "stretch_uplift": 0.0,
                "relief_amount": 0.0,
                "minimum_remaining_to_hit_target": 0.0,
                "recommended_action": "동일 조치",
            },
            {
                "scenario_id": "F1_O3",
                "strategy_type": "OVERACHIEVEMENT",
                "monthly_target": 100.0,
                "forecast_after_provision": 130.0,
                "target_variance": 30.0,
                "revised_monthly_target": 100.0,
                "remaining_surplus_buffer": 30.0,
                "stretch_uplift": 0.0,
                "relief_amount": 0.0,
                "minimum_remaining_to_hit_target": 0.0,
                "recommended_action": "동일 조치",
            },
        ]
    )

    source = build_strategy_arrival_compare_source(scenarios, "F1_O1")

    assert source.attrs["classification"] == "NEEDS_LOGIC_REVIEW"
    assert source.attrs["fallback_used"]
