import os
from flask import Flask, render_template, jsonify, send_from_directory
from flask_cors import CORS

from data_sources import gather_conditions
from models import get_historical_conditions


def create_app() -> Flask:
    # Check if frontend build exists
    frontend_build = os.path.join(os.path.dirname(__file__), 'frontend', 'build')
    
    if os.path.exists(frontend_build):
        # Serve SvelteKit build
        app = Flask(__name__, static_folder='frontend/build', static_url_path='')
    else:
        # Fallback to templates for development
        app = Flask(__name__)
    
    CORS(app)

    @app.route("/")
    def index():
        if os.path.exists(frontend_build):
            return send_from_directory(frontend_build, 'index.html')
        else:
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

    # Catch-all route for SPA - serve index.html for any non-API routes
    @app.route('/<path:path>')
    def catch_all(path):
        if os.path.exists(frontend_build) and not path.startswith('api/'):
            # Check if the file exists in the build directory
            file_path = os.path.join(frontend_build, path)
            if os.path.isfile(file_path):
                return send_from_directory(frontend_build, path)
            # Otherwise return index.html for client-side routing
            return send_from_directory(frontend_build, 'index.html')
        return "Not found", 404

    return app


app = create_app()


if __name__ == "__main__":
    port = int(os.getenv("PORT", "5001"))
    app.run(host="0.0.0.0", port=port)
