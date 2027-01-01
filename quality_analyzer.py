
# ==========================================
# CONTENTFORGE AI - QUALITY ANALYZER
# ==========================================

import re


class QualityAnalyzer:

    def analyze(self, content, content_type):

        if not content or not content.strip():
            return {
                "score": 0,
                "word_count": 0,
                "feedback": ["Generated content is empty."]
            }

        words = content.split()
        word_count = len(words)

        score = 100
        feedback = []

        if word_count < 10:
            score -= 25
            feedback.append("Content is too short.")

        if word_count > 500 and content_type == "tweet":
            score -= 40
            feedback.append("Tweet may exceed the ideal length.")

        if content.count("#") == 0 and content_type == "caption":
            score -= 10
            feedback.append("Consider adding relevant hashtags.")

        if len(set(words)) / len(words) < 0.55:
            score -= 15
            feedback.append("Content contains repetitive words.")

        if not re.search(r"[.!?]$", content.strip()):
            feedback.append("Consider adding proper ending punctuation.")

        if not feedback:
            feedback.append("Content looks good!")

        return {
            "score": max(0, score),
            "word_count": word_count,
            "feedback": feedback
        }

    def display_report(self, content, content_type):

        result = self.analyze(content, content_type)

        print("\n" + "=" * 50)
        print("          CONTENT QUALITY REPORT")
        print("=" * 50)

        print(f"Quality Score: {result['score']}/100")
        print(f"Word Count: {result['word_count']}")

        print("\nFeedback:")

        for item in result["feedback"]:
            print(f"- {item}")

        print("=" * 50)

