
import json
from pathlib import Path


class BrandVoice:

    def __init__(self, filename="brand_profiles.json"):

        self.filename = Path(filename)
        self.profiles = {}
        self.load_profiles()

    def load_profiles(self):

        if not self.filename.exists():
            self.profiles = {}
            return

        try:
            with self.filename.open(
                "r", encoding="utf-8"
            ) as file:

                data = json.load(file)

            self.profiles = (
                data if isinstance(data, dict) else {}
            )

        except (json.JSONDecodeError, OSError):
            print("Warning: Could not load brand profiles.")
            self.profiles = {}

    def save_profiles(self):

        try:
            with self.filename.open(
                "w", encoding="utf-8"
            ) as file:

                json.dump(
                    self.profiles,
                    file,
                    indent=4,
                    ensure_ascii=False
                )

            return True

        except OSError as error:
            print(f"Could not save brand profiles: {error}")
            return False

    def create_profile(self, name, personality,
                       tone, audience):

        name = name.strip()

        if not name:
            print("Profile name cannot be empty.")
            return False

        self.profiles[name] = {
            "personality": personality.strip(),
            "tone": tone.strip(),
            "audience": audience.strip()
        }

        if self.save_profiles():
            print(f"\nBrand profile '{name}' saved!")
            return True

        return False

    def get_profile(self, name):

        return self.profiles.get(name)

    def view_profiles(self):

        if not self.profiles:
            print("\nNo brand profiles available.")
            return

        print("\n========== BRAND PROFILES ==========")

        for name, details in self.profiles.items():

            print(f"\nProfile: {name}")
            print(
                f"Personality: "
                f"{details.get('personality', '')}"
            )
            print(f"Tone: {details.get('tone', '')}")
            print(
                f"Audience: "
                f"{details.get('audience', '')}"
            )

            print("-" * 40)
