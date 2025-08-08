from datetime import datetime
import json
#step1
with open("fake_posts.json","r") as f:
    raw_data = json.load(f)
#step 2 transform/clean
cleaned_data=[]
for post in raw_data:
    if post.get("post") and isinstance(post.get("likes"),int):
        post["timestamp"]=datetime.fromisoformat(post["timestamp"])#convert to datetime
        cleaned_data.append(post)
print(f"Cleaned {len(cleaned_data)} posts ready for MongoDB.")
#step3 storing
from pymongo import MongoClient
#connect to local MongoDB
client = MongoClient("mongodb://localhost:27017/")
db = client["socialmedia"]
collection = db["posts"]
#optional:clear existing data
collection.delete_many({})
#insert cleaned data
collection.insert_many(cleaned_data)
print("Data loaded into MongoDB successfully.")