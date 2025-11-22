from fpdf import FPDF
import os

class PDFReport(FPDF):
    def header(self):
        self.set_font('Arial', 'B', 16)
        self.cell(0, 10, 'AI LinkedIn Profile Analysis Report', 0, 1, 'C')
        self.ln(5)

    def footer(self):
        self.set_y(-15)
        self.set_font('Arial', 'I', 8)
        self.cell(0, 10, f'Page {self.page_no()}', 0, 0, 'C')

    def chapter_title(self, title):
        self.set_font('Arial', 'B', 14)
        self.set_fill_color(200, 220, 255)
        self.cell(0, 10, title, 0, 1, 'L', 1)
        self.ln(4)

    def chapter_body(self, body):
        self.set_font('Arial', '', 11)
        self.multi_cell(0, 6, body)
        self.ln()

def clean_text(text):
    """Sanitize text for FPDF (Latin-1)."""
    replacements = {
        '\u2018': "'", '\u2019': "'", '\u201c': '"', '\u201d': '"',
        '\u2013': '-', '\u2014': '-', '\u2026': '...', '\u2022': '*'
    }
    for k, v in replacements.items():
        text = text.replace(k, v)
    return text.encode('latin-1', 'replace').decode('latin-1')

def generate_report(pipeline_result, output_path="report.pdf"):
    pdf = PDFReport()
    pdf.add_page()
    
    # 1. Executive Summary (Recruiter Score)
    score_data = pipeline_result.get("recruiter_score", {})
    pdf.chapter_title(f"Executive Summary (Score: {score_data.get('score', 0)}/100)")
    pdf.chapter_body(clean_text(score_data.get("summary", "No summary available.")))
    
    # 2. Optimized Content
    content = pipeline_result.get("improved_content", {})
    pdf.chapter_title("Optimized Headline Options")
    for opt in content.get("headline_options", []):
        pdf.chapter_body(f"- {clean_text(opt)}")
        
    pdf.chapter_title("Rewritten About Section")
    pdf.chapter_body(clean_text(content.get("rewritten_about", "")))
    
    # 3. Skill Gap Analysis
    gaps = pipeline_result.get("skill_gap_analysis", {})
    pdf.chapter_title(f"Skill Gap Analysis (Target: {clean_text(gaps.get('target_role', 'Unknown'))})")
    
    pdf.set_font('Arial', 'B', 11)
    pdf.cell(0, 6, "Missing Hard Skills:", 0, 1)
    pdf.set_font('Arial', '', 11)
    for s in gaps.get("missing_hard_skills", []):
        pdf.cell(0, 6, f"- {clean_text(s)}", 0, 1)
    
    pdf.ln(2)
    pdf.set_font('Arial', 'B', 11)
    pdf.cell(0, 6, "Recommended Learning:", 0, 1)
    pdf.set_font('Arial', '', 11)
    for c in gaps.get("recommended_learning", []):
        pdf.cell(0, 6, f"- {clean_text(c)}", 0, 1)
        
    # 4. Strategic Roadmap
    pdf.add_page()
    pdf.chapter_title("Strategic Roadmap (30-60-90 Day Plan)")
    pdf.chapter_body(clean_text(pipeline_result.get("strategic_plan", "")))
    
    pdf.output(output_path)
    return output_path
