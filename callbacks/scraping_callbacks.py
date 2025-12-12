"""
============================================
CALLBACKS - WEB SCRAPING
============================================
"""

from dash import callback, Output, Input, State, html, dcc
import dash_bootstrap_components as dbc
from utils.scraper_3c2a import Scraper3C2A, get_conference_standings
import pandas as pd
import requests
from bs4 import BeautifulSoup

# Initialize scraper
scraper = Scraper3C2A()


# ============================================
# POPULATE TEAM SELECTOR
# ============================================

@callback(
    Output('team-analysis-selector', 'options'),
    Input('team-analysis-selector', 'id'),
    prevent_initial_call=False
)
def populate_team_selector(_):
    """
    Populates team selector with Orange Empire Conference teams
    """
    try:
        df_standings = get_conference_standings()
        
        if df_standings.empty:
            return []
        
        # Create options
        options = []
        for _, row in df_standings.iterrows():
            options.append({
                'label': row['equipo'],
                'value': row['schedule_url']
            })
        
        return options
    
    except Exception as e:
        print(f"❌ Error loading teams: {str(e)}")
        return []


# ============================================
# ANALYZE TEAM
# ============================================

@callback(
    [Output('team-schedule-results', 'children'),
     Output('global-data', 'data'),
     Output('analysis-section', 'style')],
    Input('btn-analyze-team', 'n_clicks'),
    State('team-analysis-selector', 'value'),
    State('team-analysis-selector', 'options'),
    prevent_initial_call=True
)
def analyze_team(n_clicks, schedule_url, options):
    """
    Analyzes selected team and shows analysis section
    """
    if not n_clicks or not schedule_url:
        return html.Div(), None, {'display': 'none'}
    
    try:
        # Get team name from options
        team_name = next((opt['label'] for opt in options if opt['value'] == schedule_url), "Team")
        
        print(f"\n🔍 Analyzing team: {team_name}")
        
        # Get team matches
        df_matches = get_team_matches(schedule_url)
        
        if df_matches.empty:
            return show_error(f"No matches found for {team_name}"), None, {'display': 'none'}
        
        # Convert to serializable format
        data = df_matches.to_dict('records')
        
        # Show results
        results = show_team_schedule(df_matches, team_name)
        
        # Show analysis section
        return results, data, {'display': 'block'}
    
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        return show_error(f"Error: {str(e)}"), None, {'display': 'none'}


# ============================================
# GET TEAM MATCHES
# ============================================

def get_team_matches(schedule_url):
    """
    Gets all matches for a specific team
    
    Args:
        schedule_url (str): URL of team's schedule page
        
    Returns:
        pd.DataFrame: DataFrame with match information
    """
    print(f"🔍 Getting matches from schedule...")
    
    try:
        headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
    'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
    'Accept-Language': 'en-US,en;q=0.5',
    'Connection': 'keep-alive',
}
        response = requests.get(schedule_url, headers=headers, timeout=10)
        response.raise_for_status()
        soup = BeautifulSoup(response.content, 'html.parser')
        
        matches_data = []
        
        # Find all months
        months = soup.find_all('span', class_='month-title')
        
        for month_tag in months:
            month_name = month_tag.text.strip()
            print(f"   📅 Month: {month_name}")
            
            # Find that month's section
            month_section = month_tag.find_parent('div')
            if not month_section:
                continue
            
            # Find all games in that month
            games = month_section.find_all('tr')
            
            for game in games:
                try:
                    # Date
                    date_div = game.find('div', class_='nowrap')
                    if not date_div:
                        continue
                    date_text = date_div.text.strip()
                    
                    # Opponent
                    opponent_span = game.find('span', class_='team-name')
                    if not opponent_span:
                        continue
                    opponent = opponent_span.text.strip()
                    
                    # Determine if Home or Away
                    opponent_td = game.find('td', class_='opponent')
                    if opponent_td:
                        opponent_text = opponent_td.text.strip()
                        venue = "Home" if "vs" in opponent_text.lower() else "Away" if "at" in opponent_text.lower() else "Unknown"
                    else:
                        venue = "Unknown"
                    
                    # Result
                    result_span = game.find('span', attrs={'data-context': 'result'})
                    if result_span:
                        result_type = result_span.text.strip()  # W, L, T
                        score_text = result_span.find_next_sibling(text=True)
                        if score_text:
                            score = score_text.strip().replace(',', '').strip()
                        else:
                            score = "N/A"
                    else:
                        result_type = "TBD"
                        score = "TBD"
                    
                    # Box Score link
                    box_score_link = None
                    links = game.find_all('a')
                    for link in links:
                        if 'Box Score' in link.get_text():
                            href = link.get('href')
                            if href.startswith('http'):
                                box_score_link = href
                            else:
                                box_score_link = f"https://3c2asports.org{href}"
                            break
                    
                    match_info = {
                        'mes': month_name,
                        'fecha': date_text,
                        'oponente': opponent,
                        'venue': venue,
                        'resultado': result_type,
                        'marcador': score,
                        'box_score_url': box_score_link
                    }
                    
                    matches_data.append(match_info)
                    print(f"      ✅ {date_text} {venue} vs {opponent}: {result_type} {score}")
                
                except Exception as e:
                    print(f"      ⚠️ Error processing match: {str(e)}")
                    continue
        
        df = pd.DataFrame(matches_data)
        print(f"\n✅ Total matches found: {len(df)}")
        return df
    
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        return pd.DataFrame()


# ============================================
# SHOW TEAM SCHEDULE
# ============================================

def show_team_schedule(df, team_name):
    """
    Shows team schedule in a nice format
    """
    # Summary cards
    total_matches = len(df)
    completed = len(df[df['resultado'] != 'TBD'])
    wins = len(df[df['resultado'] == 'W'])
    losses = len(df[df['resultado'] == 'L'])
    ties = len(df[df['resultado'] == 'T'])
    
    summary_cards = dbc.Row([
        dbc.Col([
            dbc.Card([
                dbc.CardBody([
                    html.H4(total_matches, className="text-primary"),
                    html.P("Total Matches", className="mb-0")
                ])
            ], className="text-center custom-card")
        ], md=3),
        dbc.Col([
            dbc.Card([
                dbc.CardBody([
                    html.H4(wins, className="text-success"),
                    html.P("Wins", className="mb-0")
                ])
            ], className="text-center custom-card")
        ], md=3),
        dbc.Col([
            dbc.Card([
                dbc.CardBody([
                    html.H4(losses, className="text-danger"),
                    html.P("Losses", className="mb-0")
                ])
            ], className="text-center custom-card")
        ], md=3),
        dbc.Col([
            dbc.Card([
                dbc.CardBody([
                    html.H4(ties, className="text-warning"),
                    html.P("Ties", className="mb-0")
                ])
            ], className="text-center custom-card")
        ], md=3),
    ], className="mb-4")
    
    # Create schedule table
    table_rows = []
    for _, row in df.iterrows():
        # Result badge
        if row['resultado'] == 'W':
            badge = html.Span('W', className='badge bg-success')
        elif row['resultado'] == 'L':
            badge = html.Span('L', className='badge bg-danger')
        elif row['resultado'] == 'T':
            badge = html.Span('T', className='badge bg-warning')
        else:
            badge = html.Span('TBD', className='badge bg-secondary')
        
        # Venue badge
        if row['venue'] == 'Home':
            venue_badge = html.Span('🏠 Home', className='badge bg-success')
        elif row['venue'] == 'Away':
            venue_badge = html.Span('✈️ Away', className='badge bg-info')
        else:
            venue_badge = html.Span('📍 Unknown', className='badge bg-secondary')
        
        table_rows.append(
            html.Tr([
                html.Td(row['mes']),
                html.Td(row['fecha']),
                html.Td(row['oponente']),
                html.Td(venue_badge),
                html.Td(badge),
                html.Td(row['marcador']),
            ])
        )
    
    schedule_table = dbc.Card([
        dbc.CardHeader(html.H5(f"📅 {team_name} - Season Schedule")),
        dbc.CardBody([
            dbc.Table([
                html.Thead([
                    html.Tr([
                        html.Th("Month"),
                        html.Th("Date"),
                        html.Th("Opponent"),
                        html.Th("Venue"),
                        html.Th("Result"),
                        html.Th("Score"),
                    ])
                ]),
                html.Tbody(table_rows)
            ], bordered=True, striped=True, hover=True, responsive=True)
        ])
    ], className="custom-card mb-4")
    
    return html.Div([
        dbc.Alert([
            html.I(className="bi bi-check-circle me-2"),
            f"Successfully extracted {total_matches} matches for {team_name}"
        ], color="success", className="mb-4"),
        summary_cards,
        schedule_table
    ])


# ============================================
# SHOW ERROR
# ============================================

def show_error(message):
    """Shows error message"""
    return dbc.Alert([
        html.I(className="bi bi-exclamation-triangle me-2"),
        message
    ], color="danger")