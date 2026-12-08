"""GET /jobs?city=Pune&q=analyst  ->  JSON, newest first. Run: python app.py"""
from flask import Flask, jsonify, request

from jobfeed.feed import load, search

app = Flask(__name__)
JOBS = load()  # read once at startup


@app.get("/jobs")
def jobs():
    city = request.args.get("city")
    q = request.args.get("q")
    # fresher_only defaults to true, matching search(); ?fresher_only=false shows all.
    fresher_only = request.args.get("fresher_only", "true").lower() not in ("false", "0", "no")
    return jsonify(search(JOBS, city=city, role_contains=q, fresher_only=fresher_only))


if __name__ == "__main__":
    app.run(debug=True)
