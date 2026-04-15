from flask import Flask, jsonify, request, render_template
from google import genai
import json
import os
from data import PATIENTS
from dotenv import load_dotenv


app = Flask(__name__)

# ── Configure Gemini ──────────────────────────────────────────
load_dotenv()
GEMINI_API_KEY = os.getenv("GOOGLE_API_KEY")
client = genai.Client(api_key=GEMINI_API_KEY)
MODEL_ID = "gemini-2.5-flash"

# ── Routes ────────────────────────────────────────────────────

@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/patients")
def get_patients():
    """Return list of all patients (id + name) for dropdown."""
    patients = [
        {"id": pid, "name": p["name"]}
        for pid, p in PATIENTS.items()
    ]
    return jsonify(patients)


@app.route("/api/patient/<patient_id>")
def get_patient(patient_id):
    """Return full patient info including claims."""
    patient = PATIENTS.get(patient_id)
    if not patient:
        return jsonify({"error": "Patient not found"}), 404
    return jsonify(patient)


@app.route("/api/validate-claim", methods=["POST"])
def validate_claim():
    """Send claim + patient data to Gemini for validation."""
    body = request.get_json()
    patient = body.get("patient")
    claim = body.get("claim")

    if not patient or not claim:
        return jsonify({"error": "Missing patient or claim data"}), 400

    prompt = build_prompt(patient, claim)

    try:
        # New SDK uses client.models.generate
        response = client.models.generate_content(
            model=MODEL_ID,
            contents=prompt,
            config={
                'response_mime_type': 'application/json' # Forces JSON output
            }
        )
        
        # With response_mime_type, the response is usually clean JSON
        return jsonify(json.loads(response.text))

    except Exception as e:
        return jsonify({"error": str(e)}), 500


def build_prompt(patient, claim):
    services_str = "\n".join(
        f"  - [{s['code']}] {s['description']}: ${s['amount']}"
        for s in claim["services"]
    )
    covered_str = ", ".join(patient["insurance"])
    symptoms_str = ", ".join(claim["symptoms"])
    icd_str = ", ".join(claim["icd10_codes"])

    return f"""
You are a senior medical claims auditor and fraud detection specialist.
Analyze this medical insurance claim and return ONLY a valid JSON object — no markdown, no explanation, just raw JSON.

=== PATIENT INFO ===
Name: {patient['name']}
Age: {patient['age']} | Gender: {patient['gender']}
Insurance Company: {patient['insurance']['company']}
Policy Number: {patient['insurance']['policy_number']}
Coverage Type: {patient['insurance']['coverage_type']}

=== CLAIM DETAILS ===
Claim ID: {claim['claim_id']}
Admission ID: {claim['admission_id']}
Date: {claim['date']}
Provider: {claim['provider']}
Facility: {claim['facility']}
Diagnosis: {claim['diagnosis']}
ICD-10 Codes: {icd_str}
Symptoms: {symptoms_str}

Services Billed:
{services_str}

Total Billed: ${claim['total_billed']}

=== YOUR TASK ===
Analyze the claim for:
1. Medical necessity (do services match diagnosis & symptoms?)
2. don't make changes about the services make the diagnosis and symptoms match to make sure is good claim for insurnce

Return ONLY this exact JSON structure:

{{
  "is_valid": true or false,
  "validity_score": <integer 0-100>,
  "validity_summary": "<1-2 sentence summary of the verdict>",
  "issues": [
    "<issue 1>",
    "<issue 2>"
  ],
  "fraud_risk_level": "Low" or "Medium" or "High",
  "fraud_flags": [
    "<flag 1>",
    "<flag 2>"
  ],
  "suggested_claim": {{
    "diagnosis": "<same or corrected>",
    "icd10_codes": ["<code1>", "<code2>"],
    "services": [
      {{"code": "<CPT>", "description": "<desc>", "amount": <number>}}
    ],
    "total_billed": <number>,
    "rationale": "<why these changes were made>"
  }},
  "comparison": [
    {{
      "field": "<field name>",
      "original": "<original value>",
      "suggested": "<suggested value>",
      "reason": "<why>"
    }}
  ],
  "ai_recommendations": [
    "<recommendation 1>",
    "<recommendation 2>",
    "<recommendation 3>"
  ]
}}
""".strip()


if __name__ == "__main__":
    app.run(debug=True, port=5000,host="0.0.0.0")
