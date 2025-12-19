import sys
import os
import pandas as pd

# Add src to path
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from src.data_generator import generate_patient_data
from src.agents.safety_agent import SafetyAgent

def main():
    print("Starting Agentic AI Patient Safety Workflow...")
    
    # 1. Data Ingestion / Generation
    print("Loading/Generating Data...")
    data = generate_patient_data(num_patients=50)
    
    # Save raw data
    os.makedirs('data', exist_ok=True)
    for name, df in data.items():
        df.to_csv(f'data/{name}.csv', index=False)
    
    # 2. Initialize Agent
    agent = SafetyAgent()
    
    # 3. Run Analysis
    print("Running Safety Agent Analysis...")
    results = agent.run_batch_analysis(data)
    
    # 4. Output Results
    print("\nAnalysis Complete. Top High Risk Patients:")
    high_risk = results.sort_values('risk_score', ascending=False).head(10)
    print(high_risk)
    
    results.to_csv('data/safety_analysis_results.csv', index=False)
    print("\nFull results saved to data/safety_analysis_results.csv")

if __name__ == "__main__":
    main()
