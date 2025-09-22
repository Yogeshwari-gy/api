from datetime import datetime

import pytest


@pytest.hookimpl(tryfirst=True)
def pytest_configure(config):
    report_dir = "Reports"
    now = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    config.option.htmlpath = f"{report_dir}/reports_{now}.html"
@pytest.fixture(scope='session',autouse=True)
def setup_teardown():
    print('Starting')
    yield
    print('End')