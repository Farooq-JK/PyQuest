import os


class AITutorService:
    def get_hint(self, user_code, level_objective, error_message, user_progress):
        if os.getenv("OPENAI_API_KEY") or os.getenv("GEMINI_API_KEY"):
            return {
                "hint": "AI provider integration is configured as a future extension point. Connect the API client here.",
                "explanation": "The service already receives code, objective, errors, and progress context.",
                "encouragement": "Keep testing one small command sequence at a time.",
            }

        failures = user_progress.get("failures_on_level", 0)
        easier = failures >= 3
        if "wall" in error_message.lower():
            hint = "Try a different direction before the wall. Count the grid squares between the robot and the exit."
        elif "key" in error_message.lower():
            hint = "Move the robot onto the key tile before using collect_key()."
        elif "door" in error_message.lower():
            hint = "Collect the key first, stand next to the door, then call open_door()."
        else:
            hint = "Break the objective into tiny steps: move, collect, open, then reach the exit."

        if easier:
            hint += " Because you have tried a few times, write one command per grid square and run after each short route."

        return {
            "hint": hint,
            "explanation": error_message or "Your commands are valid, but the final position must match the exit tile.",
            "encouragement": "Small corrections are normal in programming. Adjust the route and run it again.",
        }
