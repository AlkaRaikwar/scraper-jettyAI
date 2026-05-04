def generate_tags(text):
    if not text or "Transcript not available" in text:
        return ["General"]

    text = text.lower()
    # ✅ Fix: Content-specific keywords[cite: 1]
    tags_config = {
        "Technology": ["python", "code", "programming", "software", "development"],
        "Health & Science": ["recovery", "treatment", "disorder", "medical", "study"],
        "Entertainment": ["kangaroo", "funny", "gym", "flex", "joke", "comedy"],
        "AI": ["ai", "artificial intelligence", "machine learning"]
    }

    found_tags = []
    for tag, keywords in tags_config.items():
        if any(kw in text for kw in keywords):
            found_tags.append(tag)
    
    return list(set(found_tags)) if found_tags else ["General"]