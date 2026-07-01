import json
import dataclasses
import os
from pipeline import DocumentIntelligenceEngine

def run_system():
    print("Starting AI Engine...")
    
    # 1. Initialize AI Engine
    engine = DocumentIntelligenceEngine()
    
    # 2. Process Uploaded Files
    files = ["AI Task_.pdf", "RFP Module Documentation.pdf", "RFP_Checklist.pdf"]
    analysis_data = engine.analyze_rfp(files)
    
    # 3. 100% Foolproof Path Management
    # Yeh directly aapke current terminal folder (D:\SPS\rfp_ai_system) mein kaam karega
    current_dir = os.getcwd()
    output_dir = os.path.join(current_dir, "output")
    
    # Agar 'output' folder nahi hai toh yeh automatically bana dega
    os.makedirs(output_dir, exist_ok=True)
    
    # Final path jahan file save karni hai
    output_path = os.path.join(output_dir, "rfp_analysis_results.json")
    
    # 4. Save JSON file aur Error Handling
    try:
        with open(output_path, "w") as f:
            json.dump(dataclasses.asdict(analysis_data), f, indent=4)
        print(f"✅ Success! File yahan ban gayi hai: {output_path}")
    except Exception as e:
        print(f"❌ File save karne mein masla aaya: {e}")

if __name__ == "__main__":
    run_system()