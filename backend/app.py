from flask import Flask, jsonify
from elasticsearch import Elasticsearch

app = Flask(__name__)
es = Elasticsearch("http://localhost:9200")

@app.route("/alerts")
def get_alerts():
    res = es.search(
    index="sysmon-events",
    size=100,
    query={"match_all": {}}
)
    return jsonify(res["hits"]["hits"])

if __name__ == "__main__":
    app.run(debug=True)