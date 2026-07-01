from fpdf import FPDF
import os
from datetime import datetime

class FinalReportPDF(FPDF):
    def header(self):
        # Main Title (Enterprise Dark Blue)
        self.set_font('Arial', 'B', 18)
        self.set_text_color(44, 62, 80) 
        self.cell(0, 10, 'SPS-BMS DEEP RFP ANALYTICS', ln=True, align='C')
        
        # Subtitle
        self.set_font('Arial', 'B', 12)
        self.set_text_color(127, 140, 141)
        self.cell(0, 6, 'Document Intelligence & Decision Support System', ln=True, align='C')
        self.cell(0, 6, 'Final Task Submission Report', ln=True, align='C')
        self.ln(10)

    def footer(self):
        # Page numbers
        self.set_y(-15)
        self.set_font('Arial', 'I', 9)
        self.set_text_color(150, 150, 150)
        self.cell(0, 10, f'Page {self.page_no()}', align='C')
        
    def add_section_heading(self, text):
        self.set_font('Arial', 'B', 14)
        self.set_text_color(52, 152, 219) # SPS Light Blue
        self.cell(0, 10, text, ln=True)
        self.set_line_width(0.3)
        self.set_draw_color(189, 195, 199)
        self.line(self.get_x(), self.get_y(), self.get_x() + 190, self.get_y())
        self.ln(4)
        
    def add_body_text(self, text):
        self.set_font('Arial', '', 11.5)
        self.set_text_color(44, 62, 80)
        self.multi_cell(0, 6.5, text)
        self.ln(4)
        
    def add_bullet_point(self, title, text):
        self.set_font('Arial', 'B', 11.5)
        self.set_text_color(44, 62, 80)
        self.cell(5, 6.5, "-", align='R')
        self.cell(40, 6.5, title + ":", align='L')
        self.set_font('Arial', '', 11.5)
        self.multi_cell(0, 6.5, text)
        self.ln(1)

def create_pdf():
    pdf = FinalReportPDF()
    pdf.add_page()
    
    # ---------------- META INFORMATION ----------------
    pdf.set_font('Arial', 'B', 11)
    pdf.set_text_color(50, 50, 50)
    
    meta_info = [
        ("Developer / Analyst:", "Muhammad Sabir Khan (Salaar)"),
        ("Project Name:", "SPS Enterprise RFP Text-Mining & Analyzer"),
        ("Date of Completion:", "July 1, 2026"),
        ("System Architecture:", "Decoupled Full-Stack Web Application"),
        ("Deployment Status:", "Production-Ready (Localhost Tested)")
    ]
    
    for label, value in meta_info:
        pdf.set_font('Arial', 'B', 11)
        pdf.cell(45, 7, label)
        pdf.set_font('Arial', '', 11)
        pdf.cell(0, 7, value, ln=True)
    pdf.ln(8)
    
    # ---------------- REPORT CONTENT ----------------
    pdf.add_section_heading("1. Executive Summary")
    pdf.add_body_text("The SPS-BMS Deep RFP Analytics platform is an enterprise-grade Document Intelligence system. Moving beyond static templates, this system dynamically ingests raw RFP documents (PDF, DOCX, TXT), extracts raw text, and utilizes custom-built parsing logic to cross-reference the client's demands against SPS's internal operational, financial, and technical constraints.")
    pdf.add_body_text("The ultimate goal of this system is to provide Proposal Managers with a data-driven GO/NO-GO decision, supported by exact textual evidence extracted directly from the uploaded documents, minimizing legal and financial risks before bidding.")
    
    pdf.add_section_heading("2. Technology Stack & Frameworks")
    pdf.add_body_text("To ensure maximum security, data processing speed, and visual clarity, the application leverages the following modern technology stack:")
    pdf.add_bullet_point("Backend API", "Python 3, Flask Framework (RESTful API architecture)")
    pdf.add_bullet_point("Data Extraction", "PyPDF2 (for PDF parsing), python-docx (for Word documents)")
    pdf.add_bullet_point("Frontend UI", "HTML5, CSS3, Bootstrap 5 (Responsive Layout)")
    pdf.add_bullet_point("Client-Side Logic", "Vanilla JavaScript (Fetch API for asynchronous backend communication)")
    pdf.add_bullet_point("Data Visualization", "Chart.js (Radar Charts for Capability Mapping, Bar Charts for Keyword Focus)")
    pdf.ln(3)

    pdf.add_section_heading("3. Core System Features & Deep Analytics")
    pdf.add_bullet_point("Dynamic Text Parsing", "The system actively reads the content of uploaded files, tracking exact terminology (e.g., NET60, $10M) to dynamically adjust compliance scores.")
    pdf.add_bullet_point("Full Compliance Matrix", "Evaluates all departments (Legal, Tech, Finance, Ops) against 10+ standard SPS rules, generating Pass, Fail, or 'Not Mentioned' statuses.")
    pdf.add_bullet_point("Evidence Extraction", "Instead of a simple 'Fail' status, the system extracts and displays the exact sentence (Snippet) from the RFP that caused the violation, providing undeniable proof for decision-makers.")
    pdf.add_bullet_point("Visual Capability Mapping", "Generates real-time Radar Charts to show departmental alignment and Bar Charts to highlight the RFP's core keyword focus (e.g., Security, Cloud).")
    pdf.ln(3)

    pdf.add_section_heading("4. Evaluation & System Validation")
    pdf.add_body_text("The intelligence engine was rigorously tested against various dummy RFPs. When fed an RFP containing unfavorable 'NET60' payment terms and a '$10 Million' insurance requirement, the system successfully flagged the violations as 'Critical', extracted the exact clauses as evidence, and issued a definitive 'NO-GO (REJECTED)' verdict. Conversely, standard RFPs triggered a 'GO (APPROVED)' status with full green indicators.")
    
    pdf.add_section_heading("5. Conclusion")
    pdf.add_body_text("The SPS-BMS Deep RFP Analytics system stands as a fully functional, highly scalable prototype. It successfully bridges the gap between raw document intake and strategic executive decision-making. The inclusion of dynamic text mining, graphical data representation, and real-time evidence extraction makes it a powerful asset for the SPS bidding lifecycle.")
    
    # Save the PDF Document
    current_dir = os.getcwd()
    file_path = os.path.join(current_dir, "SPS_RFP_Analyzer_Final_Report.pdf")
    pdf.output(file_path)
    print(f"✅ BINGO! Aapki Final Updated PDF Report yahan save ho gayi hai:\n{file_path}")

if __name__ == "__main__":
    create_pdf()