
# ==========================================
# CONTENTFORGE AI - WEEK 2
# REUSABLE PROMPT TEMPLATES
# ==========================================

SYSTEM_PROMPT = """
You are ContentForge AI, an intelligent content
creation assistant.

Your responsibilities:
- Create original, engaging and useful content.
- Follow the requested tone and content format.
- Avoid unnecessary repetition and generic statements.
- Use clear, natural and grammatically correct English.
- Adapt content to the intended audience.
- Never invent facts, statistics or sources.
"""


def build_caption_prompt(topic, tone="Creative",
                         audience="General Audience",
                         length="Medium",
                         brand_voice="Not specified"):

    return f"""
{SYSTEM_PROMPT}

TASK: Generate a social media caption.

Topic: {topic}
Tone: {tone}
Target Audience: {audience}
Length: {length}
Brand Voice: {brand_voice}

Requirements:
1. Write an engaging and relevant caption.
2. Start with an interesting opening.
3. Match the requested tone and audience.
4. Include 5 relevant hashtags.
5. Avoid repetitive phrases.

Return only the caption and hashtags.
"""


def build_tweet_prompt(topic, tone="Creative",
                       audience="General Audience"):

    return f"""
{SYSTEM_PROMPT}

TASK: Write a short post for X (Twitter).

Tone: {tone}
Audience: {audience}

Here are examples of the expected writing style:

Example 1:
Topic: Learning Python
Tweet: Python isn't just a programming language.
It's a gateway to building ideas into reality.
Start small. Build consistently. Keep learning.

Example 2:
Topic: Artificial Intelligence
Tweet: AI won't replace curiosity.
But people who learn to use AI effectively
may reshape the future. Keep experimenting.

Now write a new post.

Topic: {topic}

Rules:
1. Keep it concise and engaging.
2. Follow the style of the examples without copying them.
3. Keep the post within 280 characters.
4. Avoid unnecessary hashtags.
5. Return only the final post.
"""


def build_blog_outline_prompt(topic, tone="Professional",
                              audience="General Audience"):

    return f"""
{SYSTEM_PROMPT}

TASK: Create a structured blog outline.

Topic: {topic}
Tone: {tone}
Target Audience: {audience}

Required format:

TITLE:
Write an engaging and relevant blog title.

INTRODUCTION:
Briefly explain what the blog will introduce.

MAIN SECTIONS:
Create 4 to 6 numbered section headings.
Under each heading, provide a one-line description.

CONCLUSION:
Explain what the reader should take away.

Requirements:
- Keep headings informative.
- Maintain logical flow.
- Avoid repeating the same information.
- Make the outline suitable for the target audience.

Return the outline in the specified format.
"""
