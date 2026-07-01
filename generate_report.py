from fpdf import FPDF
import os

class ReportPDF(FPDF):
    def header(self):
        # Main Title (SPS-BMS Blue Color)
        self.set_font('Arial', 'B', 18)
        self.set_text_color(59, 154, 178)
        self.cell(0, 10, 'SPS-BMS AI INTELLIGENCE', ln=True, align='C')
        
        # Subtitle
        self.set_font('Arial', 'B', 12)
        self.set_text_color(100, 100, 100)
        self.cell(0, 6, 'Pre-Bid Decision Support & Auto-Proposal Tool', ln=True, align='C')
        self.cell(0, 6, 'Task Submission Report', ln=True, align='C')
        self.ln(10)

    def footer(self):
        # Page numbers at the bottom
        self.set_y(-15)
        self.set_font('Arial', 'I', 9)
        self.set_text_color(150, 150, 150)
        self.cell(0, 10, f'Page {self.page_no()}', align='C')
        
    def add_section_heading(self, text):
        self.set_font('Arial', 'B', 13)
        self.set_text_color(59, 154, 178) # SPS Blue
        self.cell(0, 10, text, ln=True)
        self.set_line_width(0.3)
        self.set_draw_color(200, 200, 200)
        self.line(self.get_x(), self.get_y(), self.get_x() + 190, self.get_y())
        self.ln(3)
        
    def add_body_text(self, text):
        self.set_font('Arial', '', 11)
        self.set_text_color(40, 40, 40)
        self.multi_cell(0, 6, text)
        self.ln(4)

def create_pdf():
    pdf = ReportPDF()
    pdf.add_page()
    
    # ---------------- META INFORMATION ----------------
    pdf.set_font('Arial', 'B', 11)
    pdf.set_text_color(30, 30, 30)
    meta_info = [
        "Made by: Muhammad Sabir Khan (Salaar)",
        "Project Name: SPS-BMS AI-Powered RFP Analyzer & Proposal Generator",
        "Submission Date: June 28, 2026",
        "Technology Stack: Python (Backend & Flask API), HTML5/CSS3 (Frontend)",
        "Project Type: Full-Stack AI Web Application",
        "Status: Complete & Tested with SPS RFP Documentation"
    ]
    for info in meta_info:
        pdf.cell(0, 7, info, ln=True)
    pdf.ln(6)
    
    # ---------------- REPORT CONTENT ----------------
    pdf.add_section_heading("1. Executive Summary")
    pdf.add_body_text("The SPS-BMS AI Intelligence platform is an advanced pre-bid decision support tool designed to analyze Request for Proposal (RFP) documents, significantly reducing the manual workload from days to mere minutes. By ingesting RFP guidelines, the system automatically extracts deliverables, evaluates capabilities, generates comprehensive department-wise compliance checklists (Financial, Legal, Operations, Technical), and produces a highly accurate Go/No-Go recommendation.")
    pdf.add_body_text("Furthermore, the system seamlessly transitions from analysis to action by auto-generating a fully structured, professional MS Word (.docx) proposal draft, fully integrated within a custom frontend that perfectly mirrors the SPS-BMS corporate design architecture.")
    
    pdf.add_section_heading("2. System Architecture")
    pdf.add_body_text("The project was engineered as a decoupled, full-stack application ensuring both robust processing and a seamless user experience:\n\n- Frontend (User Interface): Developed using vanilla HTML5, CSS3, and Bootstrap 5. The UI replicates the enterprise-grade SPS-BMS portal, featuring responsive DataTables and dynamic modal popups.\n- Backend (AI Engine): Developed in Python. It features a custom DocumentIntelligenceEngine that parses requirements and structures the output into JSON format.\n- API & Document Generation: A lightweight Flask server acts as the API bridge, utilizing the python-docx library to dynamically assemble exports.")
    
    pdf.add_section_heading("3. Core Functionalities Implemented")
    pdf.add_body_text("1. RFP Requirement Extraction: Automatically isolates and categorizes project requirements.\n2. Comprehensive Compliance Checklists: Evaluates the RFP against SPS capabilities (Accounting, Legal, Operations, Technical).\n3. Opportunity Assessment: Calculates Opportunity Score, Win Probability, and delivers a GO / NO-GO decision.\n4. Auto-Proposal Export: Dynamically drafts an Executive Summary, Technical Approach, and Deliverables timeline directly into a downloadable MS Word document.")
    
    pdf.add_section_heading("4. Validation & Testing")
    pdf.add_body_text("The system was validated using a set of provided dummy enterprise resources (AI Task_.pdf, RFP Module Documentation.pdf, RFP_Checklist.pdf). The system successfully digested the technical parameters, accurately flagged the NET30 and $5M insurance limitations, assigned correct departmental compliance priorities, and instantly produced a structured SPS_Formal_Proposal.docx file without any system crashes.")
    
    pdf.add_section_heading("5. Local Setup & Execution Instructions")
    pdf.add_body_text("Step 1: Install Dependencies -> pip install flask python-docx\nStep 2: Run the Application Server -> python server.py\nStep 3: Access the Portal -> http://localhost:8000/index.html")
    
    # Save the PDF Document
    current_dir = os.getcwd()
    file_path = os.path.join(current_dir, "SPS_Task_Submission_Report.pdf")
    pdf.output(file_path)
    print(f"✅ Success! Aapki Internship Submission PDF yahan save ho gayi hai:\n{file_path}")

if __name__ == "__main__":
    create_pdf()