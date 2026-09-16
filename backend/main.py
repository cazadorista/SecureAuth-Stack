from app import create_app
import os

app = create_app()


@app.route("/")
def home():
    return {"status": "ok", "message": "Backend API is running!"}, 200


@app.route("/health")
def health():
    return {"status": "ok", "service": "backend"}, 200


if __name__ == "__main__":
    host = os.getenv("HOST", "127.0.0.1")
    port = int(os.getenv("PORT", 8000))
    debug = os.getenv("DEBUG", "False").lower() in ("true", "1")

    app.run(host=host, port=port, debug=debug)
