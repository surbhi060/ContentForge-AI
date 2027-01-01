from quality_analyzer import QualityAnalyzer
from generator import ContentGenerator
from history import ContentHistory
from brand_voice import BrandVoice


# ==========================================
# CONTENTFORGE AI - WEEK 2
# MAIN APPLICATION
# ==========================================

generator = ContentGenerator()
history = ContentHistory()
brand_manager = BrandVoice()
quality_analyzer = QualityAnalyzer()

last_content = None


def show_header():
    print("\n" + "=" * 58)
    print("                 CONTENTFORGE AI")
    print("          AI-POWERED CONTENT GENERATOR")
    print("=" * 58)
    print("           Your Ideas. Our Intelligence.")
    print("=" * 58)


def choose_tone():
    print("\nSelect Tone:")
    print("1. Creative")
    print("2. Professional")
    print("3. Casual")
    print("4. Humorous")

    choices = {
        "1": "Creative",
        "2": "Professional",
        "3": "Casual",
        "4": "Humorous"
    }

    while True:
        choice = input("Enter choice: ").strip()
        if choice in choices:
            return choices[choice]
        print("Invalid choice. Try again.")


def choose_audience():
    print("\nSelect Target Audience:")
    print("1. Students")
    print("2. Recruiters")
    print("3. Developers")
    print("4. Entrepreneurs")
    print("5. General Audience")

    choices = {
        "1": "Students",
        "2": "Recruiters",
        "3": "Developers",
        "4": "Entrepreneurs",
        "5": "General Audience"
    }

    while True:
        choice = input("Enter choice: ").strip()
        if choice in choices:
            return choices[choice]
        print("Invalid choice. Try again.")


def choose_length():
    print("\nSelect Content Length:")
    print("1. Short")
    print("2. Medium")
    print("3. Long")

    choices = {
        "1": "Short",
        "2": "Medium",
        "3": "Long"
    }

    while True:
        choice = input("Enter choice: ").strip()
        if choice in choices:
            return choices[choice]
        print("Invalid choice. Try again.")


def choose_brand_voice():
    if not brand_manager.profiles:
        print("\nNo saved brand profiles.")
        return "Not specified"

    print("\nAvailable Brand Profiles:")
    names = list(brand_manager.profiles.keys())

    for index, name in enumerate(names, start=1):
        print(f"{index}. {name}")

    print("0. Use default brand voice")

    while True:
        choice = input("Choose a profile: ").strip()

        if choice == "0":
            return "Not specified"

        if choice.isdigit() and 1 <= int(choice) <= len(names):
            profile_name = names[int(choice) - 1]
            profile = brand_manager.get_profile(profile_name)

            return (
                f"{profile_name}: "
                f"{profile.get('personality', '')}. "
                f"Tone: {profile.get('tone', '')}. "
                f"Audience: {profile.get('audience', '')}."
            )

        print("Invalid choice. Try again.")


def generate_content(content_type):
    global last_content

    print("\n" + "-" * 45)
    print(f"GENERATE {content_type.upper()}")
    print("-" * 45)

    topic = input("\nEnter your topic: ").strip()

    if not topic:
        print("Topic cannot be empty.")
        return

    tone = choose_tone()
    audience = choose_audience()

    length = "Medium"
    brand_voice = "Not specified"

    if content_type == "caption":
        length = choose_length()
        brand_voice = choose_brand_voice()

    print("\nGenerating your content...")
    print("Please wait.\n")

    try:
        output = generator.generate(
            content_type=content_type,
            topic=topic,
            tone=tone,
            audience=audience,
            length=length,
            brand_voice=brand_voice
        )

        print("=" * 58)
        print(f"GENERATED {content_type.upper()}")
        print("=" * 58)
        print(output)
        print("=" * 58)

         # Analyze generated content quality
        print("\n========== CONTENT QUALITY REPORT ==========")
        quality_analyzer.display_report(
        output,
        content_type
    )
       


        history.add_content(
            content_type=content_type,
            topic=topic,
            output=output
        )

        last_content = {
            "type": content_type,
            "topic": topic,
            "tone": tone,
            "audience": audience,
            "length": length,
            "brand_voice": brand_voice,
            "output": output
        }

        print("\nContent generated and added to history!")

    except Exception as error:
        print(f"\nUnable to generate content: {error}")


def regenerate_content():
    global last_content

    if last_content is None:
        print("\nNo previous content available to regenerate.")
        return

    print("\n========== REGENERATE CONTENT ==========")
    print(f"Content Type: {last_content['type']}")
    print(f"Original Topic: {last_content['topic']}")
    print("\nChoose a modification:")
    print("1. Make it shorter")
    print("2. Make it more engaging")
    print("3. Make it more professional")
    print("4. Add more detail")
    print("5. Enter a custom instruction")
    print("0. Cancel")

    choices = {
        "1": "Make the content shorter while preserving its main message.",
        "2": "Make the content more engaging and attention-grabbing.",
        "3": "Rewrite the content in a more professional tone.",
        "4": "Add useful detail and make the content more informative."
    }

    choice = input("\nEnter choice: ").strip()

    if choice == "0":
        return

    if choice == "5":
        instruction = input("Enter your instruction: ").strip()
        if not instruction:
            print("Instruction cannot be empty.")
            return
    elif choice in choices:
        instruction = choices[choice]
    else:
        print("Invalid choice.")
        return

    print("\nRegenerating content...")

    try:
        output = generator.generate(
            content_type=last_content["type"],
            topic=last_content["topic"],
            tone=last_content["tone"],
            audience=last_content["audience"],
            length=last_content["length"],
            brand_voice=last_content["brand_voice"],
            extra_instruction=instruction
        )

        print("\n========== REGENERATED CONTENT ==========")
        print(output)
        print("=" * 58)
        # Analyze regenerated content quality
        print("\n========== CONTENT QUALITY REPORT ==========")
        
        quality_analyzer.display_report(
        output,
        last_content["type"]
)

        history.add_content(
            content_type=last_content["type"],
            topic=last_content["topic"],
            output=output
        )

        last_content["output"] = output

        print("\nRegenerated content added to history!")

    except Exception as error:
        print(f"\nRegeneration failed: {error}")


def view_history():
    history.view_history()


def create_brand_profile():
    print("\n========== CREATE BRAND PROFILE ==========")

    name = input("Enter profile name: ").strip()
    personality = input("Describe the brand personality: ").strip()
    tone = input("Preferred tone: ").strip()
    audience = input("Target audience: ").strip()

    if not all([name, personality, tone, audience]):
        print("\nAll fields are required.")
        return

    brand_manager.create_profile(
        name,
        personality,
        tone,
        audience
    )


def manage_brand_profiles():
    while True:
        print("\n========== BRAND VOICE MANAGER ==========")
        print("1. Create Brand Profile")
        print("2. View Brand Profiles")
        print("3. Return to Main Menu")

        choice = input("\nEnter choice: ").strip()

        if choice == "1":
            create_brand_profile()
        elif choice == "2":
            brand_manager.view_profiles()
        elif choice == "3":
            break
        else:
            print("Invalid choice. Try again.")


def main():
    show_header()

    while True:
        print("\nMAIN MENU")
        print("-" * 45)
        print("1. Generate Social Media Caption")
        print("2. Generate X (Twitter) Post")
        print("3. Generate Blog Outline")
        print("4. View Generation History")
        print("5. Regenerate Last Content")
        print("6. Manage Brand Voice Profiles")
        print("7. Save and Exit")
        print("-" * 45)

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            generate_content("caption")

        elif choice == "2":
            generate_content("tweet")

        elif choice == "3":
            generate_content("blog")

        elif choice == "4":
            view_history()

        elif choice == "5":
            regenerate_content()

        elif choice == "6":
            manage_brand_profiles()

        elif choice == "7":
            print("\nSaving generation history...")

            if history.save_history():
                print("History saved successfully.")

            print("\nThank you for using ContentForge AI!")
            print("Keep creating. Keep innovating.")
            break

        else:
            print("\nInvalid choice. Please select 1-7.")


if __name__ == "__main__":
    try:
        main()

    except KeyboardInterrupt:
        print("\n\nApplication interrupted.")
        print("Saving generation history...")
        history.save_history()
        print("Goodbye!")

    except Exception as error:
        print(f"\nApplication error: {error}")
        history.save_history()
