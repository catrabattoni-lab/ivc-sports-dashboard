"""
============================================
LAYOUT - TEAM ANALYSIS (ALL IN ONE)
============================================
"""

from dash import html, dcc
import dash_bootstrap_components as dbc

def create_layout():
    """
    Creates the integrated team analysis page layout
    """
    layout = dbc.Container([
        # Title
        html.H1(
            "📊 Team Analysis",
            className="page-title mb-4"
        ),
        
        # Information
        dbc.Alert([
            html.I(className="bi bi-info-circle me-2"),
            "Complete team analysis: select a team, view schedule, and analyze performance with interactive charts."
        ], color="info", className="mb-4"),
        
        # Team Selection Card
        dbc.Card([
            dbc.CardHeader(html.H5("🎯 Select Team")),
            dbc.CardBody([
                dbc.Row([
                    dbc.Col([
                        html.Label("Orange Empire Conference Team:", className="fw-bold mb-2"),
                        dcc.Dropdown(
                            id='team-analysis-selector',
                            placeholder="Select a team...",
                            className="mb-3"
                        ),
                    ], md=10),
                    dbc.Col([
                        dbc.Button(
                            [html.I(className="bi bi-search me-2"), "Analyze"],
                            id='btn-analyze-team',
                            color="primary",
                            size="lg",
                            className="w-100 mt-4"
                        ),
                    ], md=2),
                ])
            ])
        ], className="custom-card mb-4"),
        
        # Loading for team schedule
        dcc.Loading(
            id="loading-schedule",
            type="circle",
            color="#2C3E50",
            children=html.Div(id='team-schedule-results')
        ),
        
        # Analysis Filters (hidden until data is loaded)
        html.Div([
            dbc.Card([
    dbc.CardHeader(html.H5("🎛️ Analysis Filters")),
    dbc.CardBody([
        dbc.Row([
            dbc.Col([
                html.Label("Venue:", className="fw-bold mb-2"),
                dcc.Dropdown(
                    id='venue-filter',
                    options=[
                        {'label': '🏠 Home Only', 'value': 'home'},
                        {'label': '✈️ Away Only', 'value': 'away'},
                        {'label': '🌐 Season (Combined)', 'value': 'season'},
                    ],
                    value='season',
                    clearable=False
                )
            ], md=12)
        ]),
        dbc.Row([
            dbc.Col([
                html.Label("Select Events to Display:", className="fw-bold mb-2 mt-3"),
                dcc.Checklist(
                    id='event-type-checklist',
                    options=[
                        {'label': ' ⚽ Goals For', 'value': 'goals_for'},
                        {'label': ' 🎯 Goals Against', 'value': 'goals_against'},
                        {'label': ' 🟨 Yellow Cards', 'value': 'yellow'},
                        {'label': ' 🟥 Red Cards', 'value': 'red'},
                    ],
                    value=['goals_for', 'goals_against'],  # Default: both goals
                    inline=True,
                    className="mb-3",
                    style={'fontSize': '16px'}
                )
            ], md=12)
        ])
    ])
], className="custom-card mb-4"),
            
            # Charts area
            dcc.Loading(
                id="loading-charts",
                type="circle",
                color="#2C3E50",
                children=html.Div(id='season-analysis-charts')
            ),
            
            # PDF Report button
            html.Div([
                html.Hr(className="my-4"),
                dbc.Card([
                    dbc.CardHeader(html.H5("📄 Generate Report")),
                    dbc.CardBody([
                        # Hidden download component
                        dcc.Download(id="download-pdf"),
                        dbc.Row([
                            dbc.Col([
                                html.P("Generate a professional PDF report with statistics and charts.", className="mb-3"),
                                dbc.Button(
                                    [html.I(className="bi bi-file-earmark-pdf me-2"), "Generate PDF Report"],
                                    id='btn-generate-pdf',
                                    color="danger",
                                    size="lg",
                                    className="w-100"
                                ),
                            ], md=8),
                            dbc.Col([
                                html.Div(id='pdf-status')
                            ], md=4),
                        ])
                    ])
                ], className="custom-card mt-4"),
            ], id='pdf-section'),
            
        ], id='analysis-section', style={'display': 'none'}),
        
        # Store for data
        
    ], fluid=False, className="mt-4")
    
    return layout