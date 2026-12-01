"""Handoff criterion for 釉烧批次编码交接."""


RULE = {"metric": 'unseen_fraction', "operator": '<=', "threshold": 0.2,
        "success_action": 'release_encoder', "fallback_action": 'extend_glaze_history'}


def handoff(result):
    value = result["metrics"][RULE["metric"]]
    eligible = value <= RULE["threshold"]
    return {
        **RULE, "observed": value, "eligible": eligible,
        "action": RULE["success_action"] if eligible else RULE["fallback_action"],
        "review_ids": [row["id"] for row in result["records"] if row["review"]],
    }
