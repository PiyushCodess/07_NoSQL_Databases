from datetime import datetime

today = datetime.today().strftime("%Y-%m-%d")
results = collection.find({"timestamp": {"$regex": today}})

for doc in results:
    print(doc["prompt"], "->", doc["result"])
