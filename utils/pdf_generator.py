from reportlab.lib import colors
from reportlab.lib.pagesizes import letter, A4
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, PageBreak
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from datetime import datetime
import pandas as pd


class PDFReportGenerator:
    """
    PDF report generator for sports analysis
    """
    
    def __init__(self, filename="irvine_valley_report.pdf"):
        self.filename = filename
        self.doc = SimpleDocTemplate(
            filename,
            pagesize=letter,
            rightMargin=72,
            leftMargin=72,
            topMargin=72,
            bottomMargin=18,
        )
        self.styles = getSampleStyleSheet()
        self.story = []
        
        # Custom styles
        self.title_style = ParagraphStyle(
            'CustomTitle',
            parent=self.styles['Heading1'],
            fontSize=24,
            textColor=colors.HexColor('#2C3E50'),
            spaceAfter=30,
            alignment=TA_CENTER
        )
        
        self.heading_style = ParagraphStyle(
            'CustomHeading',
            parent=self.styles['Heading2'],
            fontSize=16,
            textColor=colors.HexColor('#34495E'),
            spaceAfter=12,
        )
    
    def add_title(self, text):
        """Adds main title"""
        self.story.append(Paragraph(text, self.title_style))
        self.story.append(Spacer(1, 0.2 * inch))
    
    def add_heading(self, text):
        """Adds subtitle"""
        self.story.append(Spacer(1, 0.3 * inch))
        self.story.append(Paragraph(text, self.heading_style))
        self.story.append(Spacer(1, 0.1 * inch))
    
    def add_paragraph(self, text):
        """Adds text paragraph"""
        self.story.append(Paragraph(text, self.styles['BodyText']))
        self.story.append(Spacer(1, 0.1 * inch))
    
    def add_stats_table(self, data, title=None):
        """
        Adds statistics table
        
        Args:
            data: List of lists with data [[header], [row1], [row2], ...]
            title: Optional title for the table
        """
        if title:
            self.add_heading(title)
        
        # Create table
        table = Table(data, hAlign='LEFT')
        
        # Table style
        table.setStyle(TableStyle([
            # Header
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#3498DB')),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, 0), 'CENTER'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 12),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
            
            # Body
            ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
            ('TEXTCOLOR', (0, 1), (-1, -1), colors.black),
            ('ALIGN', (0, 1), (-1, -1), 'CENTER'),
            ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
            ('FONTSIZE', (0, 1), (-1, -1), 10),
            ('TOPPADDING', (0, 1), (-1, -1), 6),
            ('BOTTOMPADDING', (0, 1), (-1, -1), 6),
            
            # Grid
            ('GRID', (0, 0), (-1, -1), 1, colors.grey),
            ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.lightgrey]),
        ]))
        
        self.story.append(table)
        self.story.append(Spacer(1, 0.3 * inch))
    
    def generate_full_report(self, stored_data):
        """
        Generates complete report from store data
        
        Args:
            stored_data: Dict with all scraping data
        """
        # Extract information based on data type
        if not stored_data:
            raise ValueError("No data available")
        
        # Determine data type and extract information
        if 'total_goals' in stored_data and 'players' in stored_data:
            # Team statistics scraping
            team_stats = self._extract_team_stats_from_stats(stored_data)
            top_scorers = self._extract_top_scorers(stored_data)
            conference_standings = pd.DataFrame()  # Empty for now
        else:
            # Other data type (schedule, etc)
            raise ValueError("Data type not supported for PDF generation")
        
        # Main title
        self.add_title("📊 Season Report<br/>Irvine Valley College - Men's Soccer")
        
        # Report date
        fecha = datetime.now().strftime("%m/%d/%Y %H:%M")
        self.add_paragraph(f"<b>Report date:</b> {fecha}")
        self.add_paragraph(f"<b>Season:</b> 2024-25")
        
        # Executive summary
        self.add_heading("📈 Executive Summary")
        self.add_paragraph(f"<b>Team:</b> Irvine Valley College")
        self.add_paragraph(f"<b>Total goals:</b> {stored_data.get('total_goals', 0)}")
        self.add_paragraph(f"<b>Total cards:</b> {stored_data.get('total_cards', 0)}")
        
        # Top scorers
        if not top_scorers.empty:
            self.add_heading("⚽ Top 10 Scorers")
            
            # Prepare data for table
            scorers_data = [['#', 'Player', 'Goals', 'Assists', 'Shots']]
            for idx, row in top_scorers.head(10).iterrows():
                scorers_data.append([
                    str(idx + 1),
                    row.get('nombre', 'N/A'),
                    str(row.get('goles', 0)),
                    str(row.get('asistencias', 0)),
                    str(row.get('tiros', 0))
                ])
            
            self.add_stats_table(scorers_data)
        
        # Final note
        self.add_heading("📝 Notes")
        self.add_paragraph("This report was automatically generated by the Sports Analytics Dashboard.")
        self.add_paragraph("Data was extracted from 3C2A Sports through web scraping.")
        
        # Generate PDF
        import os
        
        # Create outputs folder if it doesn't exist
        os.makedirs('outputs', exist_ok=True)
        
        output_path = f"outputs/{self.filename}"
        self.doc = SimpleDocTemplate(
            output_path,
            pagesize=letter,
            rightMargin=72,
            leftMargin=72,
            topMargin=72,
            bottomMargin=18,
        )
        
        print(f"📄 Generating PDF: {output_path}")
        self.doc.build(self.story)
        print(f"✅ PDF generated successfully")
        
        return output_path
    
    def _extract_team_stats_from_stats(self, stored_data):
        """Extracts team statistics from scraping format"""
        return {
            'total_goals': stored_data.get('total_goals', 0),
            'total_cards': stored_data.get('total_cards', 0),
        }
    
    def _extract_top_scorers(self, stored_data):
        """Extracts top scorers from scraping format"""
        players_dict = stored_data.get('players', {})
        
        players_list = []
        for nombre, stats in players_dict.items():
            if stats.get('goles', 0) > 0:
                players_list.append({
                    'nombre': nombre,
                    'goles': stats.get('goles', 0),
                    'asistencias': stats.get('asistencias', 0),
                    'tiros': stats.get('tiros', 0)
                })
        
        # Sort by goals
        players_list = sorted(players_list, key=lambda x: x['goles'], reverse=True)
        
        return pd.DataFrame(players_list)