from intent import detect_intent
from rag import answer_from_knowledge
from tools import mock_lead_capture

state = {
    "intent": None,
    "name": None,
    "email": None,
    "platform": None,
    "lead_mode": False
}

print("🤖 AutoStream AI Agent is running!")
print("Type 'exit' to stop.\n")

while True:
    user_input = input("User: ")

    if user_input.lower() == "exit":
        break

   
    if state["lead_mode"]:
        if not state["name"]:
            state["name"] = user_input
            print("Agent: Please share your email address:")
            continue

        if not state["email"]:
            state["email"] = user_input
            print("Agent: Which platform do you create content on?")
            continue

        if not state["platform"]:
            state["platform"] = user_input
            mock_lead_capture(
                state["name"],
                state["email"],
                state["platform"]
            )
            print("Agent: Our team will contact you shortly 🚀")
            break

    
    intent = detect_intent(user_input)
    state["intent"] = intent

    if intent == "greeting":
        print("Agent: Hi! 👋 I can help you with AutoStream pricing and plans.")

    elif intent == "product_query":
        response = answer_from_knowledge(user_input)
        print("Agent:", response)


    elif intent == "high_intent":
        state["lead_mode"] = True
        print("Agent: Great choice! May I know your name?")

    else:
        print("Agent: Could you please clarify your request?")
