import os
import json
import re
import anthropic
from dotenv import load_dotenv

load_dotenv()

client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

STANDARD_SCHEMA = ["Revenue", "OperatingCost", "DSCR"]

# -----------------------------
# 1. RULE-BASED MAPPING
# -----------------------------
def rule_map(columns):
    mapping = {}

    for col in columns:
        c = col.lower()

        if "rev" in c:
            mapping["Revenue"] = col
        elif "cost" in c or "opex" in c or "o&m" in c:
            mapping["OperatingCost"] = col
        elif "dscr" in c or "coverage" in c:
            mapping["DSCR"] = col

    return mapping


# -----------------------------
# 2. SAFE JSON PARSER
# -----------------------------
def parse_ai_output(text):
    try:
        match = re.search(r"\{.*\}", text, re.DOTALL)
        if not match:
            return None
        return json.loads(match.group())
    except Exception:
        return None


# -----------------------------
# 3. AI MAPPING ENGINE
# -----------------------------
def ai_map(columns):
    prompt = f"""
You are a financial data mapping engine.

Map the input columns to this schema:
{STANDARD_SCHEMA}

Rules:
- Return ONLY valid JSON (no markdown, no backticks)
- Ensure confidence is between 0 and 1
- If unsure, make best guess but reduce confidence

Output format:
{{
  "mapping": {{
    "Revenue": "column_name",
    "OperatingCost": "column_name",
    "DSCR": "column_name"
  }},
  "confidence": 0.0
}}

Columns:
{columns}
"""

    response = client.messages.create(
        model="claude-haiku-4-5",
        max_tokens=300,
        messages=[{"role": "user", "content": prompt}]
    )

    raw_text = response.content[0].text
    parsed = parse_ai_output(raw_text)

    if not parsed:
        return {
            "mapping": {},
            "confidence": 0,
            "source": "ai_failed"
        }

    # normalize confidence
    parsed["confidence"] = max(0, min(parsed.get("confidence", 0), 1))
    parsed["source"] = "ai"

    return parsed


# -----------------------------
# 4. HYBRID DECISION ENGINE
# -----------------------------
def hybrid_map(columns):
    rule_result = rule_map(columns)

    # If rules fully satisfy schema → no AI needed
    if len(rule_result) == len(STANDARD_SCHEMA):
        return {
            "mapping": rule_result,
            "confidence": 1.0,
            "source": "rules"
        }

    ai_result = ai_map(columns)

    # fallback if AI is weak or failed
    if ai_result.get("confidence", 0) < 0.5:
        return {
            "mapping": rule_result,
            "confidence": 1.0,
            "source": "rules_fallback"
        }

    return {
        "mapping": ai_result["mapping"],
        "confidence": ai_result["confidence"],
        "source": "ai"
    }