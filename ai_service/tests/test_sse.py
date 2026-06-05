import json

from ai_service.services.sse import sse_event


def test_sse_formatting() -> None:
    event = sse_event("diagnostic", {"severity": "warning", "message": "Check edge cases."})
    assert event.startswith("event: diagnostic\n")
    assert event.endswith("\n\n")
    payload = event.split("data: ", 1)[1].strip()
    assert json.loads(payload)["severity"] == "warning"

