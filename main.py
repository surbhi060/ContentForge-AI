
import os
import json
import time
from datetime import datetime

from dotenv import load_dotenv
from google import genai

from prompt import build_caption_prompt


# =====================================================
# CONTENTFORGE 2.0 - CONFIGURATION
# =====================================================

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

MODEL = "gemini-3.5-flash-lite"

HISTORY_FILE = "history.json"
SAVED_FILE = "saved_captions.txt"

if not API_KEY:
    raise SystemExit(
        "API key not found! Check your .env file."
    )

client = genai.Client(api_key=API_KEY)


# =====================================================
# GLOBAL APPLICATION STATE
# =====================================================

last_request = None
last_captions = None


# =====================================================
# TERMINAL DISPLAY
# =====================================================

def display_banner():

    print("\n")
    print("=" * 55)
    print("                 CONTENTFORGE AI")
    print("          PROMPT-POWERED CONTENT GENERATOR")
    print("=" * 55)
    print("           Your Ideas. Our Intelligence.")
    print("=" * 55)


def display_menu():

    print("\nMAIN MENU")
    print("-" * 40)

    print("1. Generate New Content")
    print("2. Regenerate Last Content")
    print("3. View Generation History")
    print("4. View Saved Captions")
    print("5. Exit")

    print("-" * 40)


# =====================================================
# HISTORY MANAGEMENT
# =====================================================

def load_history():

    if not os.path.exists(HISTORY_FILE):
        return []

    try:

        with open(HISTORY_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)

        if isinstance(data, list):
            return data

        print("Warning: Invalid history format.")
        return []

    except (json.JSONDecodeError, OSError):

        print("Warning: Could not read history file.")
        return []


def save_history(entry):

    history = load_history()

    history.append(entry)

    try:

        with open(HISTORY_FILE, "w", encoding="utf-8") as file:

            json.dump(
                history,
                file,
                indent=4,
                ensure_ascii=False
            )

    except OSError as error:

        print(f"Could not save history: {error}")


def view_history():

    history = load_history()

    print("\n========== GENERATION HISTORY ==========")

    if not history:
        print("No generation history available.")
        return

    for index, item in enumerate(history, start=1):

        print(f"\nGeneration {index}")

        print(f"Topic: {item.get('topic', 'N/A')}")
        print(f"Platform: {item.get('platform', 'N/A')}")
        print(f"Tone: {item.get('tone', 'N/A')}")
        print(f"Length: {item.get('length', 'N/A')}")
        print(f"Audience: {item.get('audience', 'N/A')}")
        print(f"Date: {item.get('timestamp', 'N/A')}")

        print("-" * 40)


# =====================================================
# GEMINI AI CONTENT GENERATION
# =====================================================

def generate_caption(topic, platform, tone, length, audience):

    prompt = build_caption_prompt(
        topic,
        platform,
        tone,
        length,
        audience
    )

    max_attempts = 3

    for attempt in range(1, max_attempts + 1):

        try:

            print("\nCONTENTFORGE IS WORKING...")
            print("Correcting input and generating content.")
            print("Please wait...\n")

            response = client.models.generate_content(
                model=MODEL,
                contents=prompt
            )

            if not response.text:

                print("The AI returned an empty response.")
                return None

            captions = response.text.strip()

            # Save successful generation to history

            entry = {

                "topic": topic,
                "platform": platform,
                "tone": tone,
                "length": length,
                "audience": audience,

                "captions": captions,

                "timestamp": datetime.now().strftime(
                    "%Y-%m-%d %H:%M:%S"
                )
            }

            save_history(entry)

            print("Content generated successfully!")

            return captions

        except Exception as error:

            error_message = str(error)

            # Retry temporary server errors

            if "503" in error_message and attempt < max_attempts:

                wait_time = attempt * 3

                print(
                    f"Gemini is temporarily busy. "
                    f"Retrying in {wait_time} seconds..."
                )

                time.sleep(wait_time)

            else:

                print("\nSomething went wrong!")
                print(f"Error: {error}")

                print(
                    "Check your API key, internet connection "
                    "and model availability."
                )

                return None

    return None


# =====================================================
# PLATFORM SELECTION
# =====================================================

def choose_platform():

    platforms = {

        "1": "Instagram",
        "2": "LinkedIn",
        "3": "X"

    }

    print("\nSELECT PLATFORM")

    for key, value in platforms.items():

        print(f"{key}. {value}")

    while True:

        choice = input("Choose platform: ").strip()

        if choice in platforms:

            return platforms[choice]

        print("Invalid choice. Please try again.")


# =====================================================
# TONE SELECTION
# =====================================================

def choose_tone():

    tones = {

        "1": "Creative",
        "2": "Professional",
        "3": "Casual",
        "4": "Humorous"

    }

    print("\nSELECT CONTENT TONE")

    for key, value in tones.items():

        print(f"{key}. {value}")

    while True:

        choice = input("Choose tone: ").strip()

        if choice in tones:

            return tones[choice]

        print("Invalid choice. Please try again.")


# =====================================================
# CAPTION LENGTH SELECTION
# =====================================================

def choose_length():

    lengths = {

        "1": "Short",
        "2": "Medium",
        "3": "Long"

    }

    print("\nSELECT CAPTION LENGTH")

    print("1. Short")
    print("2. Medium")
    print("3. Long")

    while True:

        choice = input("Choose caption length: ").strip()

        if choice in lengths:

            return lengths[choice]

        print("Invalid choice. Please try again.")


# =====================================================
# TARGET AUDIENCE SELECTION
# =====================================================

def choose_audience():

    audiences = {

        "1": "Students",
        "2": "Recruiters",
        "3": "Developers",
        "4": "Entrepreneurs",
        "5": "General audience",
        "6": "Custom audience"

    }

    print("\nSELECT TARGET AUDIENCE")

    for key, value in audiences.items():

        print(f"{key}. {value}")

    while True:

        choice = input("Choose target audience: ").strip()

        if choice not in audiences:

            print("Invalid choice. Please try again.")
            continue

        if choice == "6":

            custom_audience = input(
                "Describe your target audience: "
            ).strip()

            if custom_audience:

                return custom_audience

            print("Audience cannot be empty.")
            continue

        return audiences[choice]


# =====================================================
# DISPLAY GENERATED CONTENT
# =====================================================

def display_captions(captions):

    print("\n")

    print("=" * 55)
    print("               GENERATED CONTENT")
    print("=" * 55)

    print(captions)

    print("=" * 55)


# =====================================================
# SAVE CAPTIONS
# =====================================================

def save_caption(captions):

    try:

        with open(SAVED_FILE, "a", encoding="utf-8") as file:

            file.write("\n")
            file.write("=" * 55 + "\n")
            file.write(captions)
            file.write("\n")

        print("\nCaptions saved successfully!")

    except OSError as error:

        print(f"Could not save captions: {error}")


# =====================================================
# VIEW SAVED CAPTIONS
# =====================================================

def view_saved_captions():

    if not os.path.exists(SAVED_FILE):

        print("\nNo saved captions found.")
        return

    try:

        with open(SAVED_FILE, "r", encoding="utf-8") as file:

            content = file.read()

        if content.strip():

            print("\n========== SAVED CAPTIONS ==========")
            print(content)

        else:

            print("\nNo saved captions found.")

    except OSError as error:

        print(f"Could not read saved captions: {error}")


# =====================================================
# COPY CAPTIONS
# =====================================================

def copy_caption(captions):

    try:

        import pyperclip

        pyperclip.copy(captions)

        print("\nCaptions copied to clipboard!")

    except ImportError:

        print("Install pyperclip to use clipboard functionality.")

    except Exception as error:

        print(f"Clipboard copying failed: {error}")


# =====================================================
# NEW CONTENT GENERATION WORKFLOW
# =====================================================

def create_content():

    global last_request, last_captions

    print("\n========== NEW CONTENT GENERATION ==========")

    topic = input("\nEnter your topic: ").strip()

    if not topic:

        print("Topic cannot be empty.")
        return

    if len(topic) > 500:

        print("Topic must be under 500 characters.")
        return

    # Collect user preferences

    platform = choose_platform()

    tone = choose_tone()

    length = choose_length()

    audience = choose_audience()
 
    # Generate content

    captions = generate_caption(
        topic,
        platform,
        tone,
        length,
        audience
    )

    if captions:

        last_request = {

            "topic": topic,
            "platform": platform,
            "tone": tone,
            "length": length,
            "audience": audience

        }

        last_captions = captions

        display_captions(captions)

        post_generation_menu()


# =====================================================
# REGENERATE CONTENT
# =====================================================

def regenerate_content():

    global last_captions

    if not last_request:

        print("\nGenerate content first!")
        return

    print("\nGenerating fresh alternatives...")

    captions = generate_caption(

        last_request["topic"],
        last_request["platform"],
        last_request["tone"],
        last_request["length"],
        last_request["audience"]

    )

    if captions:

        last_captions = captions

        display_captions(captions)


# =====================================================
# POST-GENERATION MENU
# =====================================================

def post_generation_menu():

    while True:

        print("\nWHAT WOULD YOU LIKE TO DO?")

        print("1. Regenerate captions")
        print("2. Save captions")
        print("3. Copy captions")
        print("4. Return to main menu")

        choice = input("\nSelect option: ").strip()

        if choice == "1":

            regenerate_content()

        elif choice == "2":

            if last_captions:

                save_caption(last_captions)

        elif choice == "3":

            if last_captions:

                copy_caption(last_captions)

        elif choice == "4":

            return

        else:

            print("Invalid option. Try again.")


# =====================================================
# MAIN APPLICATION
# =====================================================

def main():

    display_banner()

    while True:
        display_menu()

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":

            create_content()

        elif choice == "2":

            if last_request:

                regenerate_content()

                if last_captions:

                    post_generation_menu()

            else:

                print("\nGenerate content first!")

        elif choice == "3":

            view_history()

        elif choice == "4":

            view_saved_captions()

        elif choice == "5":

            print("\nThank you for using ContentForge AI!")
            print("Your ideas deserve great content.")
            print("Keep creating. Keep innovating.")

            break

        else:

            print("\nInvalid choice. Select an option from 1 to 5.")


# =====================================================
# APPLICATION ENTRY POINT
# =====================================================

if __name__ == "__main__":

    try:

        main()

    except KeyboardInterrupt:

        print("\n\nContentForge closed by user.")

    except Exception as error:

        print(f"\nUnexpected application error: {error}")

