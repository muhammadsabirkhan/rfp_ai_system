from flask import Flask, request, jsonify, send_from_directory
import os
from src.pipeline import RFPAnalyzerEngine
import dataclasses

app = Flask(__name__, static_folder='.', static_url_path='')

# Create an uploads directory to store incoming RFPs
UPLOAD_FOLDER = os.path.join(os.getcwd(), 'uploads')
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route('/')
def index():
    return send_from_directory('.', 'index.html')

@app.route('/api/analyze-rfp', methods=['POST'])
def analyze_rfp():
    if 'rfp_document' not in request.files:
        return jsonify({"error": "No file uploaded"}), 400
        
    file = request.files['rfp_document']
    if file.filename == '':
        return jsonify({"error": "No selected file"}), 400

    # Save the uploaded file temporarily
    filepath = os.path.join(UPLOAD_FOLDER, file.filename)
    file.save(filepath)

    # Run the AI Analyzer
    engine = RFPAnalyzerEngine()
    result = engine.analyze_uploaded_document(filepath, file.filename)

    # Return the analysis results with reasoning
    return jsonify(dataclasses.asdict(result))

if __name__ == '__main__':
    print("🚀 SPS RFP Analyzer API is running on http://localhost:8000")
    app.run(port=8000, debug=True)