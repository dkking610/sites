from ai_service.services.sanitisation import sanitise_design_html


def test_design_sanitisation_removes_script_and_handlers() -> None:
    result = sanitise_design_html('<div onclick="alert(1)">Hi<script>alert(1)</script></div>')
    assert "script" not in result.sanitised_html.lower()
    assert "onclick" not in result.sanitised_html.lower()
    assert result.warnings


def test_design_sanitisation_removes_iframe() -> None:
    result = sanitise_design_html('<iframe src="https://example.com"></iframe><section class="p-4">Safe</section>')
    assert "iframe" not in result.sanitised_html.lower()
    assert "Safe" in result.sanitised_html

