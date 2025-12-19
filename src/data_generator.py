import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta

def generate_patient_data(num_patients=100):
    # 1. Demographics
    patient_ids = [f'P{str(i).zfill(4)}' for i in range(num_patients)]
    demographics = pd.DataFrame({
        'patient_id': patient_ids,
        'age': np.random.randint(18, 90, num_patients),
        'gender': np.random.choice(['M', 'F'], num_patients),
        'admission_date': [datetime.now() - timedelta(days=np.random.randint(0, 30)) for _ in range(num_patients)]
    })

    # 2. Vitals (Simulated average values)
    vitals = pd.DataFrame({
        'patient_id': patient_ids,
        'heart_rate': np.random.normal(75, 10, num_patients),
        'systolic_bp': np.random.normal(120, 15, num_patients),
        'diastolic_bp': np.random.normal(80, 10, num_patients),
        'temperature': np.random.normal(37, 0.5, num_patients)
    })

    # 3. Lab Results
    labs = pd.DataFrame({
        'patient_id': patient_ids,
        'wbc_count': np.random.normal(7.0, 2.0, num_patients),
        'hemoglobin': np.random.normal(14.0, 1.5, num_patients),
        'creatinine': np.random.normal(1.0, 0.3, num_patients)
    })

    # 4. Medication History
    meds_list = ['Aspirin', 'Metformin', 'Lisinopril', 'Atorvastatin', 'Amoxicillin']
    medications = pd.DataFrame({
        'patient_id': patient_ids,
        'current_meds': [', '.join(random.sample(meds_list, k=random.randint(0, 3))) for _ in range(num_patients)]
    })

    # 5. Clinical Notes
    notes_templates = [
        "Patient reports mild pain. Vitals stable.",
        "Complaining of dizziness and nausea.",
        "Recovery progressing well. No acute distress.",
        "Patient agitated. Requires monitoring.",
        "Follow up on abnormal lab results recommended."
    ]
    clinical_notes = pd.DataFrame({
        'patient_id': patient_ids,
        'note_text': [random.choice(notes_templates) for _ in range(num_patients)]
    })

    # 6. Patient Reported Outcomes (PROs)
    pros = pd.DataFrame({
        'patient_id': patient_ids,
        'pain_score': np.random.randint(0, 11, num_patients),
        'mood_score': np.random.randint(1, 6, num_patients)
    })

    # 7. Incident Reports (Safety Signals)
    # Some patients will have safety incidents
    incident_templates = [
        "Fall in bathroom.",
        "Medication administration error.",
        "Pressure ulcer development.",
        "IV infiltration.",
        "None"
    ]
    # Bias towards 'None'
    incidents = pd.DataFrame({
        'patient_id': patient_ids,
        'incident_report': np.random.choice(incident_templates, num_patients, p=[0.05, 0.05, 0.05, 0.05, 0.8])
    })

    return {
        'demographics': demographics,
        'vitals': vitals,
        'labs': labs,
        'medications': medications,
        'clinical_notes': clinical_notes,
        'pros': pros,
        'incidents': incidents
    }

if __name__ == "__main__":
    data = generate_patient_data()
    for name, df in data.items():
        df.to_csv(f'data/{name}.csv', index=False)
        print(f"Generated {name}.csv")
