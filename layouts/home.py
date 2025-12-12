"""
============================================
LAYOUT - HOME PAGE
============================================
"""

from dash import html
import dash_bootstrap_components as dbc

def create_layout():
    """
    Creates the home page layout
    """
    layout = dbc.Container([
        # Main title
        html.H1(
            "⚽ Sports Analytics Dashboard",
            className="page-title text-center mb-4 fade-in"
        ),
        
        # Description
        dbc.Row([
            dbc.Col([
                dbc.Card([
                    dbc.CardBody([
                        html.H4("🎯 Welcome", className="card-title"),
                        html.P(
                            "Intelligent sports analytics dashboard that combines "
                            "web scraping, advanced visualizations, and "
                            "automatic report generation.",
                            className="card-text"
                        ),
                        html.Hr(),
                        html.P(
                            "Irvine Valley College - Sport Science Department",
                            className="text-muted small"
                        ),
                    ])
                ], className="custom-card shadow-lg"),
            ], width=12, className="mb-4"),
        ]),
        
        # Main features
        html.H3("✨ Main Features", className="section-title mt-4 mb-3"),
        
        dbc.Row([
            # Web Scraping
            dbc.Col([
                dbc.Card([
                    dbc.CardBody([
                        html.Div([
                            html.I(className="bi bi-globe2 display-4 text-primary mb-3"),
                        ], className="text-center"),
                        html.H5("🕷️ Web Scraping", className="card-title text-center"),
                        html.P(
                            "Extract real-time data from 3C2A Sports. "
                            "Get team statistics, schedules, results and more.",
                            className="card-text text-center"
                        ),
                        html.Div([
                            dbc.Button(
                                "Go to Team Analysis",
                                href="/team-analysis",
                                color="primary",
                                className="w-100"
                            ),
                        ], className="mt-3"),
                    ])
                ], className="custom-card h-100"),
            ], md=6, lg=4, className="mb-4"),
            
            # Visualizations
            dbc.Col([
                dbc.Card([
                    dbc.CardBody([
                        html.Div([
                            html.I(className="bi bi-bar-chart-line display-4 text-success mb-3"),
                        ], className="text-center"),
                        html.H5("📊 Visualizations", className="card-title text-center"),
                        html.P(
                            "Advanced interactive charts: heat maps, radar charts, "
                            "comparative analysis and more.",
                            className="card-text text-center"
                        ),
                        html.Div([
                            dbc.Button(
                                "View Analysis",
                                href="/team-analysis",
                                color="success",
                                className="w-100"
                            ),
                        ], className="mt-3"),
                    ])
                ], className="custom-card h-100"),
            ], md=6, lg=4, className="mb-4"),
            
            # PDF Reports
            dbc.Col([
                dbc.Card([
                    dbc.CardBody([
                        html.Div([
                            html.I(className="bi bi-file-earmark-pdf display-4 text-danger mb-3"),
                        ], className="text-center"),
                        html.H5("📄 PDF Reports", className="card-title text-center"),
                        html.P(
                            "Generate professional reports automatically with "
                            "charts, analysis and recommendations.",
                            className="card-text text-center"
                        ),
                        html.Div([
                            dbc.Button(
                                "Generate Report",
                                href="/reports",
                                color="danger",
                                className="w-100"
                            ),
                        ], className="mt-3"),
                    ])
                ], className="custom-card h-100"),
            ], md=6, lg=4, className="mb-4"),
        ]),
        
        # Workflow
        html.H3("🔄 Workflow", className="section-title mt-5 mb-3"),
        
        dbc.Row([
            dbc.Col([
                dbc.Card([
                    dbc.CardBody([
                        html.Ol([
                            html.Li([
                                html.Strong("Web Scraping: "),
                                "Extract data from 3C2A Sports"
                            ], className="mb-2"),
                            html.Li([
                                html.Strong("Visual Analysis: "),
                                "Visualize statistics with interactive charts"
                            ], className="mb-2"),
                            html.Li([
                                html.Strong("PDF Report: "),
                                "Generate professional documents to share"
                            ], className="mb-2"),
                        ])
                    ])
                ], className="custom-card"),
            ], width=12),
        ]),
        
        # Technical information
        html.H3("🛠️ Tech Stack", className="section-title mt-5 mb-3"),
        
        dbc.Row([
            dbc.Col([
                dbc.Card([
                    dbc.CardBody([
                        html.Div([
                            dbc.Badge("Python", color="primary", className="me-2 mb-2"),
                            dbc.Badge("Dash", color="secondary", className="me-2 mb-2"),
                            dbc.Badge("Plotly", color="success", className="me-2 mb-2"),
                            dbc.Badge("BeautifulSoup", color="info", className="me-2 mb-2"),
                            dbc.Badge("ReportLab", color="danger", className="me-2 mb-2"),
                            dbc.Badge("Pandas", color="dark", className="me-2 mb-2"),
                            dbc.Badge("Bootstrap", color="light", className="me-2 mb-2 text-dark"),
                        ])
                    ])
                ], className="custom-card"),
            ], width=12),
        ]),
        
    ], fluid=False, className="mt-4")
    
    return layout
