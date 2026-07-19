import os
import json
from dotenv import load_dotenv
from google import genai

# Load environment variables
load_dotenv()

# Initialize Gemini client
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))


def extract_data(text: str):
    prompt = f"""
You are an information extraction system.

Extract the following fields from the text:

- vendor_name
- amount
- currency
- date (YYYY-MM-DD if possible)
- category (food, travel, utilities, software, other)
- description
- invoice_id

Return ONLY valid JSON in this exact format:

{{
  "vendor_name": {{
    "value": null,
    "confidence": 0.0
  }},
  "amount": {{
    "value": null,
    "confidence": 0.0
  }},
  "currency": {{
    "value": null,
    "confidence": 0.0
  }},
  "date": {{
    "value": null,
    "confidence": 0.0
  }},
  "category": {{
    "value": null,
    "confidence": 0.0
  }},
  "description": {{
    "value": null,
    "confidence": 0.0
  }},
  "invoice_id": {{
    "value": null,
    "confidence": 0.0
  }}
}}

Text:
{text}
"""

    try:
        response = client.models.generate_content(
            model="models/gemini-3.5-flash",
            contents=prompt
        )

        if not response.text:
            return {
                "review_required": True,
                "error": "Gemini returned an empty response."
            }

        result = response.text.strip()

        # Remove markdown if Gemini returns it
        if result.startswith("```"):
            result = result.replace("```json", "").replace("```", "").strip()

        data = json.loads(result)

        review_required = False

        for key, field in data.items():
            confidence = float(field.get("confidence", 0))

            if confidence < 0.75:
                field["needs_review"] = True
                review_required = True
            else:
                field["needs_review"] = False

        return {
            "review_required": review_required,
            "fields": data
        }

    except json.JSONDecodeError:
        return {
            "review_required": True,
            "error": "Gemini did not return valid JSON."
        }

    except Exception as e:
        return {
            "review_required": True,
            "error": str(e)
        }
    