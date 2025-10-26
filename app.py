import os
from flask import Flask, render_template, jsonify
from flask_cors import CORS

from data_sources import gather_conditions
from models import get_historical_conditions


def create_app() -> Flask:
    app = Flask(__name__)
    CORS(app)

    @app.route("/")
    def index():
        context = gather_conditions()
        return render_template("index.html", context=context)

    @app.route("/api/current")
    def api_current():
        """Return current conditions as JSON."""
        try:
            conditions = gather_conditions()
            # Convert datetime objects to ISO format strings for JSON serialization
            if "updated_at" in conditions and conditions["updated_at"]:
                conditions["updated_at"] = conditions["updated_at"].isoformat()
            if "cawthron" in conditions and conditions["cawthron"].get("image_date"):
                conditions["cawthron"]["image_date"] = conditions["cawthron"]["image_date"].isoformat()
            return jsonify(conditions)
        except Exception as e:
            return jsonify({"error": str(e)}), 500

    @app.route("/api/historical")
    def api_historical():
        """Return historical conditions for the last 7 days as JSON."""
        try:
            historical_data = get_historical_conditions(days=7)
            # Convert RealDictRow objects to regular dicts and format timestamps
            results = []
            for row in historical_data:
                row_dict = dict(row)
                if "timestamp" in row_dict and row_dict["timestamp"]:
                    row_dict["timestamp"] = row_dict["timestamp"].isoformat()
                if "created_at" in row_dict and row_dict["created_at"]:
                    row_dict["created_at"] = row_dict["created_at"].isoformat()
                results.append(row_dict)
            return jsonify(results)
        except Exception as e:
            return jsonify({"error": str(e)}), 500

    return app


app = create_app()


if __name__ == "__main__":
    port = int(os.getenv("PORT", "5001"))
    app.run(host="0.0.0.0", port=port)
