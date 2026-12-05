from google import genai
from google.genai import types

from schemas import SocialPosts

MODEL = "gemini-3.5-flash-lite"

PROMPT_TEMPLATE = """\
ROLE:
You are an expert social media copywriter who adapts one idea to each platform's norms.

TASK:
Turn the idea below into three ready-to-post drafts, one per platform, in the requested tone.
Idea: {idea}
Tone: {tone}
{voice_block}
PLATFORM LIMITS:
- LinkedIn: professional, 2-3 short paragraphs.
- X: strictly under 280 characters (aim for under 250 to be safe).
- Instagram: an engaging caption with relevant hashtags.

FORMAT:
Return JSON only with exactly three string fields: "linkedin", "x", "instagram".
"""


def build_prompt(idea: str, tone: str, voice_context: str = "") -> str:
    voice_block = f"Brand voice context: {voice_context}\n" if voice_context else ""
    return PROMPT_TEMPLATE.format(idea=idea, tone=tone, voice_block=voice_block)


def generate_posts(idea: str, tone: str, voice_context: str = "") -> SocialPosts:
    client = genai.Client()
    response = client.models.generate_content(
        model=MODEL,
        contents=build_prompt(idea, tone, voice_context),
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
            response_schema=SocialPosts,
            temperature=0.7,
        ),
    )
    posts = response.parsed
    if len(posts.x) >= 280:
        raise ValueError(
            f"X draft is {len(posts.x)} characters (limit: under 280). "
            f"Offending text: {posts.x}"
        )
    return posts