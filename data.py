PATIENTS = {
    "P001": {
        "id": "P001",
        "name": "James Harrington",
        "dob": "1978-03-14",
        "age": 47,
        "gender": "Male",
        "phone": "(312) 555-0192",
        "insurance": {
            "company": "BlueCross BlueShield",
            "policy_number": "BCBS-2024-884721",
            "group_number": "GRP-IL-4421",
            "coverage_type": "PPO"
            
        },
        "claims": [
            {
                "claim_id": "CLM-P001-001",
                "admission_id": "ADM-2024-3310",
                "date": "2024-11-05",
                "provider": "Dr. Angela Mertz, MD",
                "facility": "Northwestern Memorial Hospital",
                "diagnosis": "Type 2 Diabetes Mellitus with Hyperglycemia",
                "icd10_codes": ["E11.65", "E11.9"],
                "symptoms": ["Excessive thirst", "Frequent urination", "Fatigue", "Blurred vision"],
                "services": [
                    {"code": "99214", "description": "Office Visit – Established Patient, Moderate Complexity", "amount": 250},
                    {"code": "83036", "description": "Hemoglobin A1c Test", "amount": 85},
                    {"code": "82947", "description": "Blood Glucose Test", "amount": 60}
                ],
                "total_billed": 395,
                "status": "Pending"
            },
            {
                "claim_id": "CLM-P001-002",
                "admission_id": "ADM-2024-4102",
                "date": "2024-12-18",
                "provider": "Dr. Samuel Torres, MD",
                "facility": "Northwestern Memorial Hospital",
                "diagnosis": "Acute Pharyngitis",
                "icd10_codes": ["J02.9"],
                "symptoms": ["Sore throat", "Fever", "Difficulty swallowing", "Swollen lymph nodes"],
                "services": [
                    {"code": "99213", "description": "Office Visit – Established Patient, Low Complexity", "amount": 180},
                    {"code": "87880", "description": "Strep Throat Rapid Test", "amount": 45},
                    {"code": "J0290", "description": "Amoxicillin Injection 500mg", "amount": 95}
                ],
                "total_billed": 320,
                "status": "Approved"
            },
            {
                "claim_id": "CLM-P001-003",
                "admission_id": "ADM-2025-0091",
                "date": "2025-02-10",
                "provider": "Dr. Lisa Chang, MD",
                "facility": "Northwestern Memorial Hospital",
                "diagnosis": "Lumbar Disc Herniation",
                "icd10_codes": ["M51.16", "M54.5"],
                "symptoms": ["Lower back pain", "Leg numbness", "Sciatica", "Muscle weakness"],
                "services": [
                    {"code": "99215", "description": "Office Visit – High Complexity", "amount": 320},
                    {"code": "72148", "description": "MRI Lumbar Spine without contrast", "amount": 1200},
                    {"code": "97110", "description": "Therapeutic Exercise – Physical Therapy", "amount": 180}
                ],
                "total_billed": 1700,
                "status": "Pending"
            }
        ]
    },
    "P002": {
        "id": "P002",
        "name": "Fatima Al-Rashid",
        "dob": "1990-07-22",
        "age": 34,
        "gender": "Female",
        "phone": "(713) 555-0347",
        "insurance": {
            "company": "Aetna Health",
            "policy_number": "AET-2024-119834",
            "group_number": "GRP-TX-8801",
            "coverage_type": "HMO",
            
        },
        "claims": [
            {
                "claim_id": "CLM-P002-001",
                "admission_id": "ADM-2024-5588",
                "date": "2024-10-14",
                "provider": "Dr. Kevin Osei, MD",
                "facility": "Houston Methodist Hospital",
                "diagnosis": "Migraine without Aura",
                "icd10_codes": ["G43.009"],
                "symptoms": ["Severe headache", "Nausea", "Photosensitivity", "Vomiting"],
                "services": [
                    {"code": "99214", "description": "Office Visit – Moderate Complexity", "amount": 250},
                    {"code": "70553", "description": "MRI Brain with contrast", "amount": 1800},
                    {"code": "J3030", "description": "Sumatriptan Injection 6mg", "amount": 120}
                ],
                "total_billed": 2170,
                "status": "Pending"
            },
            {
                "claim_id": "CLM-P002-002",
                "admission_id": "ADM-2025-0222",
                "date": "2025-01-30",
                "provider": "Dr. Maria Gonzalez, MD",
                "facility": "Houston Methodist Hospital",
                "diagnosis": "Generalized Anxiety Disorder",
                "icd10_codes": ["F41.1"],
                "symptoms": ["Excessive worry", "Restlessness", "Sleep disturbance", "Difficulty concentrating"],
                "services": [
                    {"code": "90837", "description": "Psychotherapy – 60 minutes", "amount": 200},
                    {"code": "90853", "description": "Group Psychotherapy", "amount": 80}
                ],
                "total_billed": 280,
                "status": "Approved"
            }
        ]
    },
    "P003": {
        "id": "P003",
        "name": "Robert Chen",
        "dob": "1965-11-30",
        "age": 59,
        "gender": "Male",
        "phone": "(213) 555-0588",
        "insurance": {
            "company": "UnitedHealthcare",
            "policy_number": "UHC-2024-776540",
            "group_number": "GRP-CA-3302",
            "contract_clause": "Clause 9C – Senior & Chronic Condition Coverage",
            "coverage_type": "Medicare Advantage",
           
        },
        "claims": [
            {
                "claim_id": "CLM-P003-001",
                "admission_id": "ADM-2024-6671",
                "date": "2024-09-08",
                "provider": "Dr. Susan Park, MD",
                "facility": "Cedars-Sinai Medical Center",
                "diagnosis": "Coronary Artery Disease",
                "icd10_codes": ["I25.10", "I25.2"],
                "symptoms": ["Chest pain", "Shortness of breath", "Palpitations", "Dizziness"],
                "services": [
                    {"code": "93306", "description": "Echocardiography with Doppler", "amount": 950},
                    {"code": "93000", "description": "Electrocardiogram (ECG)", "amount": 120},
                    {"code": "99215", "description": "Office Visit – High Complexity", "amount": 320}
                ],
                "total_billed": 1390,
                "status": "Approved"
            },
            {
                "claim_id": "CLM-P003-002",
                "admission_id": "ADM-2024-8894",
                "date": "2024-11-20",
                "provider": "Dr. Thomas Wright, MD",
                "facility": "Cedars-Sinai Medical Center",
                "diagnosis": "Essential Hypertension",
                "icd10_codes": ["I10"],
                "symptoms": ["High blood pressure", "Headache", "Dizziness", "Fatigue"],
                "services": [
                    {"code": "99213", "description": "Office Visit – Low Complexity", "amount": 180},
                    {"code": "93784", "description": "Ambulatory Blood Pressure Monitoring", "amount": 350},
                    {"code": "80053", "description": "Comprehensive Metabolic Panel", "amount": 110}
                ],
                "total_billed": 640,
                "status": "Pending"
            },
            {
                "claim_id": "CLM-P003-003",
                "admission_id": "ADM-2025-0445",
                "date": "2025-03-01",
                "provider": "Dr. Susan Park, MD",
                "facility": "Cedars-Sinai Medical Center",
                "diagnosis": "Atrial Fibrillation",
                "icd10_codes": ["I48.91", "I48.0"],
                "symptoms": ["Irregular heartbeat", "Fatigue", "Chest discomfort", "Shortness of breath"],
                "services": [
                    {"code": "99215", "description": "Office Visit – High Complexity", "amount": 320},
                    {"code": "93653", "description": "Cardiac Electrophysiology Procedure", "amount": 8500},
                    {"code": "93621", "description": "EP Study – Comprehensive", "amount": 3200}
                ],
                "total_billed": 12020,
                "status": "Pending"
            }
        ]
    },
    "P004": {
        "id": "P004",
        "name": "Sarah Jenkins",
        "dob": "1995-05-12",
        "age": 29,
        "gender": "Female",
        "phone": "(415) 555-0721",
        "insurance": {
            "company": "Cigna Health",
            "policy_number": "CIG-2024-990012",
            "group_number": "GRP-CA-1105",
            "coverage_type": "PPO"
        },
        "claims": [
            {
                "claim_id": "CLM-P004-001",
                "admission_id": "ADM-2025-0610",
                "date": "2025-04-01",
                "provider": "Dr. Mark Sloan, MD",
                "facility": "Bay Area Clinic",
                "diagnosis": "Common Cold (Acute Nasopharyngitis)",
                "icd10_codes": ["J00"],
                "symptoms": ["Runny nose", "Sneezing", "Mild cough"],
                "services": [
                    {"code": "99215", "description": "Office Visit – High Complexity", "amount": 320},
                    {"code": "70553", "description": "MRI Brain with contrast", "amount": 1800},
                    {"code": "93000", "description": "Electrocardiogram (ECG)", "amount": 120},
                    {"code": "J1100", "description": "Dexamethasone Injection (Steroid)", "amount": 150}
                ],
                "total_billed": 2390,
                "status": "Pending"
            }
        ]
    }
}
