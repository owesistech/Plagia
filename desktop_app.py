import os
import sys
import threading
import time
import socket
from pathlib import Path

import webview


def _get_available_port():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


def _wait_for_port(port: int, timeout: float = 30) -> bool:
    start = time.time()
    while time.time() - start < timeout:
        try:
            with socket.create_connection(("127.0.0.1", port), timeout=1):
                return True
        except (OSError, ConnectionRefusedError):
            time.sleep(0.3)
    return False


def _app_path() -> Path:
    if getattr(sys, "frozen", False):
        return Path(sys._MEIPASS) / "app.py"
    return Path(__file__).parent / "app.py"


def _start_streamlit(app_script: str, port: int) -> None:
    import streamlit.web.bootstrap as bootstrap
    import streamlit.web.bootstrap as b_mod

    from streamlit import config
    config.set_option("server.port", port)
    config.set_option("server.headless", True)
    config.set_option("browser.gatherUsageStats", False)
    config.set_option("server.enableCORS", False)
    config.set_option("server.enableXsrfProtection", False)

    # signal.signal() only works in the main thread — disable it here
    b_mod._set_up_signal_handler = lambda server: None

    bootstrap.run(app_script, False, [], {})


def main():
    port = _get_available_port()
    app_script = str(_app_path())
    server_thread = threading.Thread(
        target=_start_streamlit, args=(app_script, port), daemon=True
    )
    server_thread.start()

    if not _wait_for_port(port):
        print("Failed to start the application server.")
        sys.exit(1)

    webview.create_window(
        "Plagiarism Detector",
        f"http://127.0.0.1:{port}",
        width=1280,
        height=800,
        resizable=True,
    )
    webview.start()


if __name__ == "__main__":
    main()
