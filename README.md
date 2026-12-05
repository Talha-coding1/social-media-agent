# AI Social Media Agent

An agentic Python CLI pipeline that transforms a single idea into platform-tailored, structured social media drafts for **LinkedIn**, **X**, and **Instagram** using Google's `gemini-3.5-flash-lite` model and Pydantic schema enforcement.

> **Note:** Detailed agent architecture, model configuration, and prompt templates are documented in [`AGENTS.md`](AGENTS.md).

---

## Quickstart (Fresh Machine Setup)

1. **Clone the repository**
   ```bash
   git clone https://github.com/Talha-coding1/social-media-agent.git
   cd social-media-agent
   ```

2. **Create and activate a virtual environment**
   ```bash
   python -m venv .venv
   # Windows PowerShell:
   .\.venv\Scripts\activate
   # macOS / Linux:
   source .venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure your API key**
   ```bash
   cp .env.example .env
   ```
   Open `.env` and add your Gemini API key:
   ```text
   GEMINI_API_KEY=your_actual_gemini_api_key_here
   ```

5. **Run the generator**
   ```bash
   python main.py --idea "How tardigrades survive outer space" --tone "Excited science storyteller"
   ```

---

## Key Features (Phase 1 — Assignment 3)

* **Structured Output Enforcement:** Uses `Pydantic` (`SocialPosts`) with `response_mime_type="application/json"` to guarantee valid JSON keys (`linkedin`, `x`, `instagram`).
* **Deterministic Length Guardrail:** Explicitly validates `len(posts.x) < 280` in Python and raises a loud `ValueError` if exceeded.
* **Zero-Secret Hygiene:** API keys are loaded via `python-dotenv` and excluded from Git via `.gitignore`.