# AGENTS.md — Assignment 3: One Idea, Three Posts

## 1. What it does
Takes one idea and a tone, then returns three ready-to-post drafts (LinkedIn, X, Instagram) as structured JSON with fields `linkedin`, `x`, `instagram`.

## 2. Technical details
- **Model:** `gemini-3.5-flash-lite`
- **SDK:** `google-genai` (`from google import genai`)
- **Structured output:** Pydantic `SocialPosts` schema (`linkedin`, `x`, `instagram`, all `str`), enforced via `response_mime_type="application/json"` and `response_schema=SocialPosts`, temperature 0.7.
- **X length guardrail:** after parsing, if `len(posts.x) >= 280`, a `ValueError` is raised with the exact character count and the offending text (models miscount, so this is checked in code).
- **Layout:** `schemas.py` (schema), `generator.py` (prompt + model call + guardrail), `main.py` (CLI). `generate_posts` accepts an optional `voice_context` for Project 1.

## 3. Setup & run
```bash
pip install google-genai pydantic python-dotenv
echo "GEMINI_API_KEY=your_key_here" > .env   # never commit .env
python main.py --idea "Launching our open-source AI toolkit" --tone "enthusiastic"
```
Add `.env` to `.gitignore`. No API key is stored in code.

## 4. Prompt (Role / Task / Format)
```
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
```