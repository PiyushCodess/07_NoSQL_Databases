from pymongo import MongoClient

# Replace <username>, <password>, <cluster-url> with your MongoDB Atlas details
client = MongoClient("mongodb+srv://<username>:<password>@<cluster-url>/test")

db = client["mydatabase"]  
collection = db["users"]    

print("Connected to MongoDB Atlas")
