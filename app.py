"""
============================================
SPORTS ANALYTICS DASHBOARD
Module 9 - Collaborative Activity Option 4
============================================

Main Dash application with multi-page navigation

Implemented techniques:
1. Web Scraping (3C2A Sports)
2. Advanced Interactive Visualizations
3. Automatic PDF Report Generation
"""

import dash
from dash import dcc, html, Input, Output, callback
import dash_bootstrap_components as dbc
from config.settings import APP_TITLE, BOOTSTRAP_THEME, DEBUG, PORT, validate_config
from callbacks.reports_callbacks import register_reports_callbacks
from layouts import home as home_layout
from layouts import scraping as scraping_layout
from layouts import reports as reports_layout

# ============================================
# VALIDATE CONFIGURATION
# ============================================
if not validate_config():
    print("\n⚠️  Please check your configuration before continuing\n")

# ============================================
# INITIALIZE APP
# ============================================
app = dash.Dash(
    __name__,
    external_stylesheets=[BOOTSTRAP_THEME, dbc.icons.BOOTSTRAP],
    suppress_callback_exceptions=True,
    title=APP_TITLE,
    meta_tags=[
        {"name": "viewport", "content": "width=device-width, initial-scale=1"}
    ]
)

server = app.server

# ============================================
# NAVBAR
# ============================================
navbar = dbc.NavbarSimple(
    children=[
        dbc.NavItem(dbc.NavLink("Home", href="/")),
        dbc.NavItem(dbc.NavLink("Team Analysis", href="/team-analysis")),
    ],
    brand="⚽ Sports Analytics Dashboard",
    brand_href="/",
    color="primary",
    dark=True,
    className="mb-4",
)

# ============================================
# FOOTER
# ============================================
footer = html.Div(
    [
        html.Hr(),
        dbc.Container(
            [
                html.P(
                    [
                        "Sports Analytics Dashboard | ",
                        html.Strong("Module 9 - UCAM"),
                        " | Developed with ",
                        html.I(className="bi bi-heart-fill text-danger"),
                        " and Python"
                    ],
                    className="text-center text-muted",
                )
            ]
        ),
    ],
    className="mt-5 mb-3"
)

# ============================================
# MAIN LAYOUT
# ============================================
app.layout = html.Div([
    dcc.Location(id='url', refresh=False),
    navbar,
    
    # GLOBAL Store - persists between pages (session storage)
    dcc.Store(id='global-data', storage_type='memory'),
    
    dbc.Container(
        [
            html.Div(id='page-content'),
        ],
        fluid=True
    ),
    footer
])

# ============================================
# NAVIGATION CALLBACK
# ============================================
@callback(
    Output('page-content', 'children'),
    Input('url', 'pathname')
)
def display_page(pathname):
    """
    Controls which page is displayed based on URL
    """
    if pathname == '/':
        return home_layout.create_layout()
    elif pathname == '/team-analysis':
        return scraping_layout.create_layout()
    elif pathname == '/reports':
        return reports_layout.create_layout()
    else:
        return html.Div([
            html.H1("404: Page not found", className="text-center mt-5"),
            html.P("The page you are looking for does not exist.", className="text-center"),
            dbc.Button("Return to home", href="/", color="primary", className="mt-3"),
        ])

# ============================================
# IMPORT AND REGISTER CALLBACKS
# ============================================
from callbacks.scraping_callbacks import *
from callbacks.analysis_callbacks import *

# Register PDF reports callback
register_reports_callbacks(app)

# Suppress callback exceptions for missing components
app.config.suppress_callback_exceptions = True

# ============================================
# RUN APP
# ============================================
if __name__ == '__main__':
    print("\n" + "="*50)
    print("🚀 Starting Sports Analytics Dashboard")
    print("="*50)
    print(f"📍 URL: http://localhost:{PORT}")
    print(f"🔧 Debug: {DEBUG}")
    print("="*50 + "\n")
    
    app.run_server(debug=DEBUG, port=PORT)