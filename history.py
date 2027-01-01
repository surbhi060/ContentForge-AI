
import json
from datetime import datetime
from pathlib import Path


# ==========================================
# CONTENTFORGE AI - CONTENT HISTORY MANAGER
# ==========================================

class ContentHistory:

    def __init__(self, filename="history.json"):

        self.filename = Path(filename)
        self.history = []

        self.load_history()

    # ======================================
    # ADD NEW CONTENT
    # ======================================

    def add_content(self, content_type, topic, output):

        entry = {

            "type": content_type,
            "topic": topic,
            "output": output,

            "timestamp": datetime.now().isoformat(
                timespec="seconds"
            )

        }

        self.history.append(entry)

        return entry

    # ======================================
    # LOAD HISTORY
    # ======================================

    def load_history(self):

        if not self.filename.exists():

            self.history = []
            return

        try:

            with self.filename.open(
                "r", encoding="utf-8"
            ) as file:

                data = json.load(file)

            if isinstance(data, list):

                self.history = data

            elif isinstance(data, dict):

                self.history = data.get(
                    "history", []
                )

            else:

                self.history = []

            print(
                f"\nLoaded {len(self.history)} "
                "previous generations."
            )

        except (json.JSONDecodeError, OSError):

            print(
                "\nWarning: Could not load history."
            )

            self.history = []

    # ======================================
    # SAVE HISTORY
    # ======================================

    def save_history(self):

        try:

            with self.filename.open(
                "w", encoding="utf-8"
            ) as file:

                json.dump(
                    self.history,
                    file,
                    indent=4,
                    ensure_ascii=False
                )

            return True

        except OSError as error:

            print(
                f"Could not save history: {error}"
            )

            return False

    # ======================================
    # VIEW GENERATION HISTORY
    # ======================================

    def view_history(self):

        if not self.history:

            print(
                "\nNo generation history found."
            )

            return

        print("\n")
        print("=" * 55)
        print("              CONTENT HISTORY")
        print("=" * 55)

        for index, entry in enumerate(
            self.history, start=1
        ):

            # Support older Week 1 history format
            content_type = entry.get(
                "type",
                "Social Media Caption"
                if "captions" in entry
                else "Unknown"
            )

            # Support both output and captions fields
            output = entry.get(
                "output",
                entry.get("captions", "")
            )

            # Display entry details
            print(f"\nEntry {index}")

            print(
                f"Type: {content_type}"
            )

            print(
                f"Topic: {entry.get('topic', 'Unknown')}"
            )

            print(
                f"Timestamp: "
                f"{entry.get('timestamp', 'Unknown')}"
            )

            print("\nGenerated Output:")

            if output:

                print(output)

            else:

                print("No output available.")

            print("-" * 55)

        print(
            f"\nTotal Generations: {len(self.history)}"
        )

        print("=" * 55)

