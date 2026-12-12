def run(choice):
    entries = {"hours": {"answer": "The fictional branch is open Monday to Friday, 9:00 to 17:00.", "source": "Demo service guide, section 1", "handoff_requested": False}, "handoff": {"answer": "A human support handoff would be requested in a connected system.", "source": "Demo service guide, section 2", "handoff_requested": True}}
    if choice not in entries: raise ValueError("Unknown scenario")
    return entries[choice]
