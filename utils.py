from google import genai
import pdfplumber

# 🔑 API key
client = genai.Client(api_key="Enter API key here")


# 📄 Extract text
def extract_text(file):
    text = ""
    with pdfplumber.open(file) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"
    return text


# 🤖 Generate DDR
def generate_ddr(inspection_text, thermal_text):

    prompt = f"""
Convert the inspection and thermal report into a structured DDR.

Rules:
- No fake info
- Missing → Not Available
- Conflict → mention clearly
- Simple language

Format:
1. Property Issue Summary
2. Area-wise Observations
3. Probable Root Cause
4. Severity Assessment
5. Recommended Actions
6. Additional Notes
7. Missing Information

Inspection:
{inspection_text}

Thermal:
{thermal_text}ek
"""

    try:
        response = client.models.generate_content(
            model="gemini-2.0-flash",
            contents=prompt
        )

        return response.text

    except Exception as e:
        return f"Error: {str(e)}"