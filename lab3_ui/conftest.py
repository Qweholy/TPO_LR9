import http.server
import os
import socketserver
import threading

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

# Тестовые данные
VALID_USER = "admin"
VALID_PASS = "admin123"
INVALID_USER = "admin"
INVALID_PASS = "wrong_password"

PORT = 8000


class _QuietHandler(http.server.SimpleHTTPRequestHandler):
    """Заглушка, чтобы не засорять лог CI GET-запросами."""
    def log_message(self, *args):
        pass


@pytest.fixture(scope="session", autouse=True)
def http_server():
    """Поднимает локальный HTTP-сервер с login.html на время сессии тестов."""
    directory = os.path.dirname(os.path.abspath(__file__))

    def handler(*args, **kwargs):
        return _QuietHandler(*args, directory=directory, **kwargs)

    socketserver.TCPServer.allow_reuse_address = True
    with socketserver.TCPServer(("127.0.0.1", PORT), handler) as httpd:
        thread = threading.Thread(target=httpd.serve_forever, daemon=True)
        thread.start()
        yield
        httpd.shutdown()


@pytest.fixture
def driver():
    options = Options()
    # Обязательно для CI: без дисплея Chrome падает
    options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--window-size=1920,1080")
    options.add_argument("--disable-gpu")

    drv = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=options,
    )
    drv.implicitly_wait(5)
    yield drv
    drv.quit()


@pytest.fixture
def base_url():
    return f"http://127.0.0.1:{PORT}/login.html"
