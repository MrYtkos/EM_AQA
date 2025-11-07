import os
import uuid
import pytest
import allure


@pytest.hookimpl(hookwrapper=True, tryfirst=True)
def pytest_runtest_makereport(item: pytest.Item, call: pytest.CallInfo):
    outcome = yield
    rep = outcome.get_result()
    if rep.when == "call" and rep.failed:
        page = item.funcargs.get("page")
        if page is not None:
            try:
                screenshot_path = os.path.join("allure-results", f"{uuid.uuid4()}-failure.png")
                os.makedirs(os.path.dirname(screenshot_path), exist_ok=True)
                page.screenshot(path=screenshot_path, full_page=True)
                allure.attach.file(screenshot_path, name="failure-screenshot", attachment_type=allure.attachment_type.PNG)
            except Exception:
                pass


