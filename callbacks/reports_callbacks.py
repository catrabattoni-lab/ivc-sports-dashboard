"""
============================================
CALLBACKS - REPORTS
============================================
"""

from dash import callback, Output, Input, State, html
import dash_bootstrap_components as dbc
import pandas as pd
from datetime import datetime

def register_reports_callbacks(app):
    """
    Registers all report-related callbacks
    """
    
    @app.callback(
        Output('report-team-name', 'children'),
        Input('global-data', 'data')
    )
    def display_team_name(stored_data):
        """
        Displays the analyzed team name automatically
        """
        if not stored_data or len(stored_data) == 0:
            return html.Span("No team analyzed yet", className="text-muted")
        
        # Get team name from first match
        df = pd.DataFrame(stored_data)
        
        # Try to get team name from the data
        # The analyzed team is in the schedule, we need to infer it
        # For now, we'll extract it from the opponent list
        if 'oponente' in df.columns and len(df) > 0:
            # Get unique opponents to determine pattern
            first_match = df.iloc[0]
            
            # Check if we have venue information
            if 'venue' in df.columns:
                home_matches = df[df['venue'] == 'Home']
                if len(home_matches) > 0:
                    # The team playing at home is likely our analyzed team
                    # For simplicity, we'll show "Team Season Analysis"
                    return "Team Season Analysis"
            
            return "Team Season Analysis"
        
        return html.Span("No team analyzed yet", className="text-muted")
    
    
    @app.callback(
        Output('report-status', 'children'),
        Input('btn-generate-pdf', 'n_clicks'),
        State('global-data', 'data'),
        State('report-content', 'value'),
        prevent_initial_call=True
    )
    def generate_pdf_report(n_clicks, stored_data, content_options):
        """
        Generates PDF report from analyzed data
        """
        if not n_clicks:
            return html.Div()
        
        if not stored_data:
            return dbc.Alert(
                "❌ No data available. Please analyze a team first from Team Analysis page.",
                color="danger"
            )
        
        try:
            # Convert to DataFrame
            df = pd.DataFrame(stored_data)
            
            # Calculate statistics
            total_matches = len(df)
            wins = len(df[df['resultado'] == 'W'])
            losses = len(df[df['resultado'] == 'L'])
            ties = len(df[df['resultado'] == 'T'])
            
            # Create simple text report
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"team_report_{timestamp}.txt"
            
            with open(f"outputs/{filename}", 'w') as f:
                f.write("=" * 60 + "\n")
                f.write("TEAM SEASON REPORT\n")
                f.write("=" * 60 + "\n\n")
                f.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
                
                if 'stats' in content_options:
                    f.write("GENERAL STATISTICS\n")
                    f.write("-" * 60 + "\n")
                    f.write(f"Total Matches: {total_matches}\n")
                    f.write(f"Wins: {wins}\n")
                    f.write(f"Losses: {losses}\n")
                    f.write(f"Ties: {ties}\n")
                    f.write(f"Win Rate: {(wins/total_matches*100):.1f}%\n\n")
                
                if 'charts' in content_options:
                    f.write("MATCH DETAILS\n")
                    f.write("-" * 60 + "\n")
                    for _, match in df.head(10).iterrows():
                        f.write(f"{match['fecha']} vs {match['oponente']}: {match['resultado']} {match['marcador']}\n")
            
            return dbc.Alert([
                html.I(className="bi bi-check-circle me-2"),
                f"✅ Report generated successfully! File: {filename}"
            ], color="success")
        
        except Exception as e:
            print(f"❌ Error generating report: {str(e)}")
            import traceback
            traceback.print_exc()
            return dbc.Alert(
                f"❌ Error generating report: {str(e)}",
                color="danger"
            )