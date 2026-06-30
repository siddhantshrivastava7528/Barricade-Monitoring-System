from app import create_app
import threading
import webbrowser
import os

app = create_app()

if __name__ == "__main__":

    if os.environ.get("WERKZEUG_RUN_MAIN") == "true":
        threading.Timer(
            1,
            lambda: webbrowser.open("http://127.0.0.1:5000")
        ).start()

    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )