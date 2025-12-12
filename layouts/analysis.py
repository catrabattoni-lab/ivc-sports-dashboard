"""
============================================
LAYOUT - DEEP ANALYSIS
============================================
"""

from dash import html, dcc
import dash_bootstrap_components as dbc

def create_layout():
    """
    Creates the deep analysis page layout
    """
    layout = dbc.Container([
        # Title
        html.H1(
            "🔬 Deep Analysis",
            className="page-title mb-4"
        ),
        
        # Information
        dbc.Alert([
            html.I(className="bi bi-info-circle me-2"),
            "Season analysis with interactive charts and dynamic filters. First extract team data from Web Scraping page."
        ], color="info", className="mb-4"),
        
        # Filters Card
        dbc.Card([
            dbc.CardHeader(html.H5("🎛️ Analysis Filters")),
            dbc.CardBody([
                dbc.Row([
                    dbc.Col([
                        html.Label("Chart Type:", className="fw-bold mb-2"),
                        dcc.Dropdown(
                            id='chart-type-filter',
                            options=[
                                {'label': '📊 Bin Time (10 min periods)', 'value': 'bin'},
                                {'label': '⏱️ Game Time (exact minutes)', 'value': 'timeline'},
                            ],
                            value='bin',
                            clearable=False
                        )
                    ], md=4),
                    dbc.Col([
                        html.Label("Event Type:", className="fw-bold mb-2"),
                        dcc.Dropdown(
                            id='event-type-filter',
                            options=[
                                {'label': '⚽ Goals For', 'value': 'goals_for'},
                                {'label': '🎯 Goals Against', 'value': 'goals_against'},
                                {'label': '🟨 Yellow Cards', 'value': 'yellow'},
                                {'label': '🟥 Red Cards', 'value': 'red'},
                            ],
                            value='goals_for',
                            clearable=False
                        )
                    ], md=4),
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
                    ], md=4)
                ])
            ])
        ], className="custom-card mb-4"),
        
        # Charts area
        html.Div(id='season-analysis-charts'),
        
        # Store for data
        dcc.Store(id='global-data'),
        
    ], fluid=False, className="mt-4")
    
    return layout
