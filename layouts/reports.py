"""
============================================
LAYOUT - REPORTS (SIMPLIFIED)
============================================
"""

from dash import html, dcc
import dash_bootstrap_components as dbc

def create_layout():
    """
    Creates the simplified reports page layout
    """
    layout = dbc.Container([
        # Title
        html.H1(
            "📄 Reports",
            className="page-title mb-4"
        ),
        
        # Information
        dbc.Alert([
            html.I(className="bi bi-info-circle me-2"),
            "Generate professional PDF reports with statistics and charts."
        ], color="info", className="mb-4"),
        
        dbc.Row([
            # Left column - Configuration
            dbc.Col([
                dbc.Card([
                    dbc.CardHeader(html.H5("⚙️ Report Configuration")),
                    dbc.CardBody([
                        # Team name display (auto-populated)
                        html.Div([
                            html.H5("Generating report for:", className="mb-2"),
                            html.H4(id='report-team-name', className="text-primary mb-4"),
                        ]),
                        
                        # Checkboxes for content
                        html.Label("Include in report:", className="fw-bold mb-2"),
                        dcc.Checklist(
                            id='report-content',
                            options=[
                                {'label': ' 📊 General statistics', 'value': 'stats'},
                                {'label': ' 📈 Performance charts', 'value': 'charts'},
                            ],
                            value=['stats', 'charts'],  # Both selected by default
                            className="mb-4",
                            style={'fontSize': '16px'}
                        ),
                        
                        # Generate button
                        dbc.Button(
                            [html.I(className="bi bi-file-earmark-pdf me-2"), "Generate PDF Report"],
                            id='btn-generate-pdf',
                            color="danger",
                            size="lg",
                            className="w-100 mb-3"
                        ),
                        
                        # Status message
                        html.Div(id='report-status', className="mt-3"),
                    ])
                ], className="custom-card mb-4"),
            ], md=6),
            
            # Right column - Preview
            dbc.Col([
                dbc.Card([
                    dbc.CardHeader(html.H5("👁️ Preview")),
                    dbc.CardBody([
                        html.Div([
                            html.I(className="bi bi-file-earmark-text", style={'fontSize': '4rem', 'color': '#6c757d'}),
                            html.P("Configure the report and click generate", className="text-muted mt-3"),
                        ], className="text-center py-5", id='report-preview')
                    ])
                ], className="custom-card"),
            ], md=6),
        ]),
        
    ], fluid=False, className="mt-4")
    
    return layout