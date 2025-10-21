import os
from flask import Flask, render_template

from data_sources import gather_conditions


def create_app() -> Flask:
    app = Flask(__name__)

    @app.route("/")
    def index():
        context = gather_conditions()
        return render_template("index.html", context=context)

    return app


app = create_app()


if __name__ == "__main__":
    port = int(os.getenv("PORT", "5001"))
    app.run(host="0.0.0.0", port=port)
