def analyze_text(text):
    # Simple fake AI analysis
    if not text.strip():
        return "Please type something so I can analyze it."

    return f"AI analysis: Your text is {len(text.split())} words long."

