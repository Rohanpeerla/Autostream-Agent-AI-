def detect_intent(user_input: str) -> str:
    text = user_input.lower()

    if any(word in text for word in ["try", "sign up", "subscribe", "buy", "pro plan"]):
        return "high_intent"

    if any(word in text for word in ["price", "pricing", "plan", "features"]):
        return "product_query"

    if any(word in text for word in ["hi", "hello", "hey"]):
        return "greeting"

    return "unknown"
