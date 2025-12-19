import pandas as pd

class SafetyAgent:
    def __init__(self, model_name="gpt-4-mock"):
        self.model_name = model_name

    def analyze_patient(self, patient_data):
        """
        Analyzes a single patient's data across multiple modalities to detect safety signals.
        """
        signals = []
        
        # 1. Check Vitals
        if patient_data['vitals']['heart_rate'] > 100:
            signals.append("Tachycardia detected")
        if patient_data['vitals']['systolic_bp'] < 90:
            signals.append("Hypotension detected")

        # 2. Check Labs
        if patient_data['labs']['creatinine'] > 1.5:
            signals.append("Elevated Creatinine - Potential Kidney Injury")

        # 3. Analyze Text (Mock LLM call)
        note_analysis = self._mock_llm_analyze_text(patient_data['clinical_notes']['note_text'])
        if note_analysis:
            signals.append(f"Note Insight: {note_analysis}")

        # 4. Check Incidents
        if patient_data['incidents']['incident_report'] != "None":
            signals.append(f"Incident Reported: {patient_data['incidents']['incident_report']}")

        return {
            'patient_id': patient_data['demographics']['patient_id'],
            'risk_score': len(signals) * 10, # Simple scoring
            'signals': signals
        }

    def _mock_llm_analyze_text(self, text):
        """
        Simulates an LLM analyzing clinical text for safety concerns.
        """
        keywords = ['dizziness', 'nausea', 'fall', 'pain', 'agitated']
        found = [word for word in keywords if word in text.lower()]
        if found:
            return f"Potential safety concern detected in notes: {', '.join(found)}"
        return None

    def run_batch_analysis(self, all_data):
        """
        Runs analysis on a batch of patients.
        """
        results = []
        # Merge data for easier processing (simplified)
        # Assuming all dfs are sorted/aligned by patient_id for this mock
        ids = all_data['demographics']['patient_id'].tolist()
        
        for pid in ids:
            # Gather patient slice
            p_data = {}
            for key, df in all_data.items():
                record = df[df['patient_id'] == pid]
                if not record.empty:
                    p_data[key] = record.iloc[0]
                else:
                    p_data[key] = None # Handle missing
            
            analysis = self.analyze_patient(p_data)
            results.append(analysis)
            
        return pd.DataFrame(results)
