import json

def load_knowledge():
    with open("knowledge_base.json", "r") as f:
        return json.load(f)

def answer_from_knowledge(query: str):
    kb = load_knowledge()
    query = query.lower()

    if any(word in query for word in ["price", "pricing", "plan", "plans", "subscription"]):
        basic = kb["pricing"]["basic"]
        pro = kb["pricing"]["pro"]

        return (
            "📦 AutoStream Pricing Plans:\n\n"
            f"🔹 Basic Plan:\n"
            f"- Price: {basic['price']}\n"
            f"- Videos: {basic['videos']}\n"
            f"- Resolution: {basic['resolution']}\n\n"
            f"🔹 Pro Plan:\n"
            f"- Price: {pro['price']}\n"
            f"- Videos: {pro['videos']}\n"
            f"- Resolution: {pro['resolution']}\n"
            f"- Features: {', '.join(pro['features'])}"
        )

    return "Sorry, I couldn't find that information."
