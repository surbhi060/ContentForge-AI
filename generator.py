
import os
from dotenv import load_dotenv
from google import genai

from prompts import (
    build_caption_prompt,
    build_tweet_prompt,
    build_blog_outline_prompt
)


load_dotenv()

MODEL = "gemini-3.5-flash-lite"


class ContentGenerator:

    def __init__(self):

        api_key = os.getenv("GEMINI_API_KEY")

        if not api_key:
            raise ValueError(
                "GEMINI_API_KEY not found. "
                "Please configure your .env file."
            )

        self.client = genai.Client(api_key=api_key)

    def generate(self, content_type, topic,
                 tone="Creative",
                 audience="General Audience",
                 length="Medium",
                 brand_voice="Not specified",
                 extra_instruction=""):

        content_type = content_type.lower()

        if content_type == "caption":

            prompt = build_caption_prompt(
                topic,
                tone,
                audience,
                length,
                brand_voice
            )

        elif content_type == "tweet":

            prompt = build_tweet_prompt(
                topic,
                tone,
                audience
            )

        elif content_type == "blog":

            prompt = build_blog_outline_prompt(
                topic,
                tone,
                audience
            )

        else:
            raise ValueError("Unsupported content type.")

        if extra_instruction:
            prompt += (
                "\n\nAdditional instruction: "
                + extra_instruction
            )

        try:

            response = self.client.models.generate_content(
                model=MODEL,
                contents=prompt
            )

            if not response.text:
                raise RuntimeError(
                    "The AI returned an empty response."
                )

            return response.text.strip()

        except Exception as error:

            raise RuntimeError(
                f"Content generation failed: {error}"
            ) from error
