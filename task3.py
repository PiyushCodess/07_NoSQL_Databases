ai_content = {
    "prompt": "Write a poem about AI",
    "result": "AI writes with wisdom and light...",
    "timestamp": "2025-09-22T12:00:00"
}

collection = db["ai_content"]
collection.insert_one(ai_content)
