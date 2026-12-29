import json

with open("./earthquake-ingestion-analysis/local_dev/data/all_hour.geojson", "r", encoding="utf-8") as jsonfile: 
    data = json.load(jsonfile)

for feature in data.get("features"):
    print(json.dumps(feature.get("id"), indent=2))  
    print(json.dumps(feature.get("properties"), indent=2))  
    print(json.dumps(feature.get("geometry"), indent=2))  

# TODO Config and setup kinesis client
# TODO assemble object to be written to kinesis stream
# 





