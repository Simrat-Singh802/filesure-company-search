
from flask import Flask, request, jsonify, render_template
from search_engine import search_companies, companies

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/options")
def options():
    return jsonify({
        "states": sorted(companies["state"].dropna().unique().tolist()),
        "statuses": sorted(companies["status"].dropna().unique().tolist())
    })


@app.route("/search")
def search():
    query = request.args.get("q", "").strip()
    state = request.args.get("state", "").strip()
    status = request.args.get("status", "").strip()

    # Check for empty input
    if not query:
        return jsonify({
            "results": [],
            "message": "Please enter a company name or registration number."
        })

    # Check maximum query length
    if len(query) > 150:
        return jsonify({
            "results": [],
            "message": "Search query cannot exceed 150 characters."
        })

    # Check whether input contains searchable characters
    if not any(char.isalnum() for char in query):
        return jsonify({
            "results": [],
            "message": "Please enter valid letters or numbers."
        })

    results = search_companies(
        query=query,
        state=state,
        status=status
    )

    return jsonify({
        "results": results,
        "message": "No matching companies found." if not results else ""
    })


if __name__ == "__main__":
    app.run(debug=True)
