import os
import re
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer

# Ensure output directory exists at the root of the project
OUTPUT_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "output")
os.makedirs(OUTPUT_DIR, exist_ok=True)

def create_pdf(filename, content, title):
    filepath = os.path.join(OUTPUT_DIR, filename)
    doc = SimpleDocTemplate(filepath, pagesize=A4, rightMargin=72, leftMargin=72, topMargin=72, bottomMargin=18)
    styles = getSampleStyleSheet()
    story = [Paragraph(title, styles['Title']), Spacer(1, 20)]
    
    for line in content.split('\n'):
        if not line.strip(): continue
        
        # Strip HTML tags to prevent ReportLab XML parse errors
        clean_line = re.sub(r'<[^>]+>', '', line)
        clean_line = clean_line.replace('**', '').replace('##', '').strip()
        
        if not clean_line: continue
        
        if clean_line[0].isdigit() and "." in clean_line[:3]:
             story.append(Spacer(1, 12))
             story.append(Paragraph(clean_line, styles['Heading1']))
        else:
             story.append(Paragraph(clean_line, styles['Normal']))
             story.append(Spacer(1, 6))
            
    doc.build(story)
