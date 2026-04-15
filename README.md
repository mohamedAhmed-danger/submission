# ClaimGuard AI — Medical Claims Validation System
A Flask + Google Gemini AI system for validating professional medical insurance claims.

---

## 📁 Project Structure
```
claimguard/
├── app.py              ← Flask backend + Gemini AI
├── data.py             ← Dummy patient & claims data
├── requirements.txt    ← Python dependencies
├── templates/
│   └── index.html      ← Frontend UI (HTML/CSS/JS)
└── README.md
```

---

## ⚙️ Setup Instructions

### 1. Install Python dependencies
```bash
pip install -r requirements.txt
```

### 2. Get your Google Gemini API Key
- Go to: https://aistudio.google.com/app/apikey
- Create a free API key

### 3. Set your API key

**Option A — Environment variable (recommended):**
```bash
# macOS / Linux
export GEMINI_API_KEY="your_key_here"

# Windows (CMD)
set GEMINI_API_KEY=your_key_here

# Windows (PowerShell)
$env:GEMINI_API_KEY="your_key_here"
```

**Option B — Edit app.py directly:**
Open `app.py` and replace:
```python
GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY", "YOUR_GEMINI_API_KEY_HERE")
```
with:
```python
GEMINI_API_KEY = "your_actual_key_here"
```

### 4. Run the app
```bash
python app.py
```

### 5. Open in your browser
```
http://localhost:5000
```

---

## 🧪 Demo Patients Available
| Patient ID | Name             | Insurance Company      | Claims |
|------------|------------------|------------------------|--------|
| P001       | James Harrington | BlueCross BlueShield   | 3      |
| P002       | Fatima Al-Rashid | Aetna Health           | 2      |
| P003       | Robert Chen      | UnitedHealthcare       | 3      |

---

## 🤖 AI Outputs (per claim validation)
1. **Validity Verdict** — Valid/Invalid + score (0–100) + summary
2. **Fraud Risk Level** — Low / Medium / High + specific flags
3. **Comparison Table** — Original vs AI-Suggested claim fields
4. **Suggested Optimized Claim** — Better CPT codes, amounts, ICD-10 codes
5. **AI Recommendations** — Steps to improve claim acceptance & avoid fraud

---

## 🛠 Customization
- Add more patients in `data.py` using the same structure
- Change the Gemini model in `app.py` (default: `gemini-1.5-flash`)
- Style the UI by editing `templates/index.html`
