from tools.lead_capture import mock_lead_capture

def handle_lead(state, user_input):
    if not state.get("name"):
        return "May I have your name?"

    if not state.get("email"):
        return "Please share your email address."

    if not state.get("platform"):
        return "Which platform do you create content for? (YouTube, Instagram, etc.)"

    mock_lead_capture(
        state["name"],
        state["email"],
        state["platform"]
    )

    return "Thanks! You’re all set. Our team will reach out shortly."
