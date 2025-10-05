import streamlit as st
from pymongo import MongoClient

st.title("AI Content Dashboard")

client = MongoClient("mongodb+srv://<username>:<password>@<cluster-url>/test")
db = client["mydatabase"]
collection = db["ai_content"]

if st.button("Load Data"):
    docs = list(collection.find().sort("timestamp", -1))
    for doc in docs:
        st.write(f"Prompt: {doc['prompt']}")
        st.write(f"Result: {doc['result']}")
        st.write(f"Timestamp: {doc['timestamp']}")
        st.write("---")
