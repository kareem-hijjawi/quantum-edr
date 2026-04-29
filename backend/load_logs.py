import json
from elasticsearch import Elasticsearch

es = Elasticsearch("http://localhost:9200")

with open("../data/sysmon.log", "r") as file:

    for line in file:

        line = line.strip()

        if not line:
            continue

        log = json.loads(line)

        es.index(index="sysmon-events", document=log)

print("Logs inserted successfully.")