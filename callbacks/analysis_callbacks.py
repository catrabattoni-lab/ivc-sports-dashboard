"""
============================================
CALLBACKS - DEEP ANALYSIS
============================================
"""

from dash import callback, Output, Input, State, html, dcc
import dash_bootstrap_components as dbc
import plotly.graph_objects as go
import pandas as pd
from datetime import datetime
from utils.scraper_3c2a import Scraper3C2A

# Initialize scraper
scraper = Scraper3C2A()


# ============================================
# HELPER FUNCTIONS
# ============================================

def show_error_message(message):
    """Shows error message"""
    return dbc.Alert([
        html.I(className="bi bi-exclamation-triangle me-2"),
        message
    ], color="danger")


def show_info_message(message):
    """Shows info message"""
    return dbc.Alert([
        html.I(className="bi bi-info-circle me-2"),
        message
    ], color="info")


# ============================================
# MAIN CALLBACK - SEASON ANALYSIS
# ============================================

@callback(
    Output('season-analysis-charts', 'children'),
    [Input('event-type-checklist', 'value'),
     Input('venue-filter', 'value'),
     Input('global-data', 'data')],  # Changed from State to Input
    prevent_initial_call=False
)
def update_season_analysis(event_types, venue_filter, stored_data):
    """
    Updates season analysis - ALWAYS BIN CHART
    """
    if not stored_data:
        return show_info_message("No data available. Please extract team data from Team Analysis page first.")
    
    if not event_types:
        return show_info_message("Please select at least one event type to display.")
    
    try:
        df_matches = pd.DataFrame(stored_data)
        
        if df_matches.empty:
            return show_info_message("No matches found.")
        
        # Filter by venue
        if venue_filter == 'home':
            df_matches = df_matches[df_matches['venue'] == 'Home']
        elif venue_filter == 'away':
            df_matches = df_matches[df_matches['venue'] == 'Away']
        
        if df_matches.empty:
            return show_info_message(f"No {venue_filter} matches found.")
        
        # Get matches with Box Score
        df_with_boxscore = df_matches[df_matches['box_score_url'].notna()].copy()
        
        if df_with_boxscore.empty:
            return show_info_message("No matches with Box Score data available.")
        
        print(f"\n🔍 Analyzing {len(df_with_boxscore)} matches...")
        
        # OPTIMIZED: Analyze each match ONCE and collect ALL events
        all_goals_for = []
        all_goals_against = []
        all_yellow_cards = []
        all_red_cards = []
        
        matches_analyzed = 0
        
        for idx, match in df_with_boxscore.iterrows():
            try:
                print(f"   📊 {match['fecha']} vs {match['oponente']}")
                
                analysis = scraper.analyze_match(
                    match['box_score_url'],
                    match['oponente']
                )
                
                if analysis:
                    matches_analyzed += 1
                    
                    # Collect all events
                    all_goals_for.extend(analysis['goles_irvine'])
                    all_goals_against.extend(analysis['goles_oponente'])
                    
                    all_cards = analysis['tarjetas_irvine'] + analysis['tarjetas_oponente']
                    yellow = [c for c in all_cards if c.get('tipo_tarjeta') == 'Yellow']
                    red = [c for c in all_cards if c.get('tipo_tarjeta') == 'Red']
                    
                    all_yellow_cards.extend(yellow)
                    all_red_cards.extend(red)
                    
                    print(f"      ✅ GF: {len(analysis['goles_irvine'])}, GA: {len(analysis['goles_oponente'])}, Y: {len(yellow)}, R: {len(red)}")
            
            except Exception as e:
                print(f"      ⚠️ Error: {str(e)}")
                continue
        
        print(f"\n📊 TOTALS - GF: {len(all_goals_for)}, GA: {len(all_goals_against)}, Y: {len(all_yellow_cards)}, R: {len(all_red_cards)}")
        
        # Build events_by_type based on selected checkboxes
        events_by_type = {}
        
        if 'goals_for' in event_types and all_goals_for:
            events_by_type['goals_for'] = all_goals_for
        if 'goals_against' in event_types and all_goals_against:
            events_by_type['goals_against'] = all_goals_against
        if 'yellow' in event_types and all_yellow_cards:
            events_by_type['yellow'] = all_yellow_cards
        if 'red' in event_types and all_red_cards:
            events_by_type['red'] = all_red_cards
        
        if not events_by_type:
            return show_info_message("No events found for selected types.")
        
        # Create chart
        fig = create_multi_bin_chart(events_by_type, venue_filter)
        
        # Summary
        total_events = sum(len(events) for events in events_by_type.values())
        
        summary = dbc.Card([
            dbc.CardBody([
                dbc.Row([
                    dbc.Col([
                        html.H4(matches_analyzed, className="text-primary"),
                        html.P("Matches Analyzed", className="mb-0")
                    ], md=4, className="text-center"),
                    dbc.Col([
                        html.H4(total_events, className="text-success"),
                        html.P("Total Events", className="mb-0")
                    ], md=4, className="text-center"),
                    dbc.Col([
                        html.H4(venue_filter.title(), className="text-info"),
                        html.P("Venue Filter", className="mb-0")
                    ], md=4, className="text-center"),
                ])
            ])
        ], className="custom-card mb-4")
        
        chart_card = dbc.Card([
    dbc.CardHeader(html.H5("📊 Season Analysis - Event Distribution")),
            dbc.CardBody([
                dcc.Graph(figure=fig, config={'displayModeBar': True})
            ])
        ], className="custom-card")
        
        return html.Div([summary, chart_card])
    
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        import traceback
        traceback.print_exc()
        return show_error_message(f"Error: {str(e)}")


# ============================================
# CHART CREATION FUNCTIONS
# ============================================

def create_bin_chart(events, event_type, venue_filter):
    """
    Creates bar chart with 10-minute bins
    """
    bins = {
        '0-10': 0, '10-20': 0, '20-30': 0, '30-40': 0, '40-45': 0,
        '45-55': 0, '55-65': 0, '65-75': 0, '75-85': 0, '85-90': 0, '90+': 0
    }
    
    for event in events:
        tiempo_str = event.get('tiempo', '0:00')
        
        try:
            if 'H' in tiempo_str:
                tiempo_str = tiempo_str.split()[-1]
            
            minutes = int(tiempo_str.split(':')[0])
            
            if minutes < 10:
                bins['0-10'] += 1
            elif minutes < 20:
                bins['10-20'] += 1
            elif minutes < 30:
                bins['20-30'] += 1
            elif minutes < 40:
                bins['30-40'] += 1
            elif minutes < 45:
                bins['40-45'] += 1
            elif minutes < 55:
                bins['45-55'] += 1
            elif minutes < 65:
                bins['55-65'] += 1
            elif minutes < 75:
                bins['65-75'] += 1
            elif minutes < 85:
                bins['75-85'] += 1
            elif minutes < 90:
                bins['85-90'] += 1
            else:
                bins['90+'] += 1
        except:
            bins['0-10'] += 1
    
    # Choose color based on event type
    if event_type == 'goals_for':
        color = '#18BC9C'
    elif event_type == 'goals_against':
        color = '#E74C3C'
    elif event_type == 'yellow':
        color = '#F39C12'
    else:  # red
        color = '#C0392B'
    
    fig = go.Figure()
    
    fig.add_trace(go.Bar(
        x=list(bins.keys()),
        y=list(bins.values()),
        marker_color=color,
        text=list(bins.values()),
        textposition='auto',
        hovertemplate='Period: %{x}<br>Count: %{y}<extra></extra>'
    ))
    
    fig.update_layout(
        title=f"{event_type.replace('_', ' ').title()} by Time Period ({venue_filter.title()})",
        xaxis_title="Time Period (minutes)",
        yaxis_title="Count",
        template="plotly_white",
        height=500,
        showlegend=False
    )
    
    return fig


def create_multi_timeline_bar_chart(events_by_type, venue_filter):
    """
    Creates BAR chart with game time bins for timeline view
    """
    colors = {
        'goals_for': '#18BC9C',
        'goals_against': '#E74C3C',
        'yellow': '#F39C12',
        'red': '#C0392B'
    }
    
    labels = {
        'goals_for': 'Goals For',
        'goals_against': 'Goals Against',
        'yellow': 'Yellow Cards',
        'red': 'Red Cards'
    }
    
    # Create bins every 5 minutes for more detail
    bin_names = [f"{i}-{i+5}" for i in range(0, 90, 5)] + ['90+']
    
    fig = go.Figure()
    
    for event_type, events in events_by_type.items():
        # Create bins
        bins = {bn: 0 for bn in bin_names}
        
        for event in events:
            tiempo_str = event.get('tiempo', '0:00')
            try:
                if 'H' in tiempo_str:
                    tiempo_str = tiempo_str.split()[-1]
                minutes = int(tiempo_str.split(':')[0])
                
                # Assign to 5-minute bin
                if minutes >= 90:
                    bins['90+'] += 1
                else:
                    bin_idx = minutes // 5
                    bin_name = f"{bin_idx*5}-{bin_idx*5+5}"
                    if bin_name in bins:
                        bins[bin_name] += 1
            except:
                bins['0-5'] += 1
        
        # Add trace
        fig.add_trace(go.Bar(
            name=labels[event_type],
            x=bin_names,
            y=list(bins.values()),
            marker_color=colors[event_type],
            text=list(bins.values()),
            textposition='auto'
        ))
    
    fig.update_layout(
        title=f"Event Timeline by 5-Minute Periods ({venue_filter.title()})",
        xaxis_title="Game Time (minutes)",
        yaxis_title="Count",
        barmode='group',
        template="plotly_white",
        height=500,
        showlegend=True,
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="right",
            x=1
        )
    )
    
    return fig
    
    # Choose color based on event type
    if event_type == 'goals_for':
        color = '#18BC9C'
    elif event_type == 'goals_against':
        color = '#E74C3C'
    elif event_type == 'yellow':
        color = '#F39C12'
    else:  # red
        color = '#C0392B'
    
    fig = go.Figure()
    
    fig.add_trace(go.Scatter(
        x=times,
        y=[1] * len(times),
        mode='markers',
        marker=dict(size=12, color=color),
        text=[f"{t}'" for t in times],
        hovertext=labels,
        hoverinfo='text',
        showlegend=False
    ))
    
    fig.update_layout(
        title=f"{event_type.replace('_', ' ').title()} Timeline ({venue_filter.title()})",
        xaxis_title="Game Time (minutes)",
        xaxis=dict(range=[0, 95], dtick=10),
        yaxis=dict(showticklabels=False, range=[0.5, 1.5]),
        template="plotly_white",
        height=400
    )
    
    return fig

    # ============================================
# MULTI-EVENT CHART FUNCTIONS
# ============================================

def create_multi_bin_chart(events_by_type, venue_filter):
    """
    Creates bar chart with multiple event types side by side
    """
    # Define colors for each event type
    colors = {
        'goals_for': '#18BC9C',
        'goals_against': '#E74C3C',
        'yellow': '#F39C12',
        'red': '#C0392B'
    }
    
    labels = {
        'goals_for': 'Goals For',
        'goals_against': 'Goals Against',
        'yellow': 'Yellow Cards',
        'red': 'Red Cards'
    }
    
    bin_names = ['0-10', '10-20', '20-30', '30-40', '40-45', 
                 '45-55', '55-65', '65-75', '75-85', '85-90', '90+']
    
    fig = go.Figure()
    
    for event_type, events in events_by_type.items():
        # Process events to bins
        bins = {bn: 0 for bn in bin_names}
        
        for event in events:
            tiempo_str = event.get('tiempo', '0:00')
            try:
                if 'H' in tiempo_str:
                    tiempo_str = tiempo_str.split()[-1]
                minutes = int(tiempo_str.split(':')[0])
                
                if minutes < 10:
                    bins['0-10'] += 1
                elif minutes < 20:
                    bins['10-20'] += 1
                elif minutes < 30:
                    bins['20-30'] += 1
                elif minutes < 40:
                    bins['30-40'] += 1
                elif minutes < 45:
                    bins['40-45'] += 1
                elif minutes < 55:
                    bins['45-55'] += 1
                elif minutes < 65:
                    bins['55-65'] += 1
                elif minutes < 75:
                    bins['65-75'] += 1
                elif minutes < 85:
                    bins['75-85'] += 1
                elif minutes < 90:
                    bins['85-90'] += 1
                else:
                    bins['90+'] += 1
            except:
                bins['0-10'] += 1
        
        # Add trace for this event type
        fig.add_trace(go.Bar(
            name=labels[event_type],
            x=bin_names,
            y=list(bins.values()),
            marker_color=colors[event_type],
            text=list(bins.values()),
            textposition='auto'
        ))
    
    fig.update_layout(
        title=f"Event Distribution by Time Period ({venue_filter.title()})",
        xaxis_title="Time Period (minutes)",
        yaxis_title="Count",
        barmode='group',
        template="plotly_white",
        height=500,
        showlegend=True,
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="right",
            x=1
        )
    )
    
    return fig


def create_multi_timeline_chart(events_by_type, venue_filter):
    """
    Creates timeline chart with multiple event types
    """
    colors = {
        'goals_for': '#18BC9C',
        'goals_against': '#E74C3C',
        'yellow': '#F39C12',
        'red': '#C0392B'
    }
    
    labels = {
        'goals_for': 'Goals For',
        'goals_against': 'Goals Against',
        'yellow': 'Yellow Cards',
        'red': 'Red Cards'
    }
    
    fig = go.Figure()
    
    y_position = 1
    for event_type, events in events_by_type.items():
        times = []
        hover_texts = []
        
        for event in events:
            tiempo_str = event.get('tiempo', '0:00')
            try:
                if 'H' in tiempo_str:
                    tiempo_str = tiempo_str.split()[-1]
                minutes = int(tiempo_str.split(':')[0])
                times.append(minutes)
                
                if 'play' in event:
                    hover_texts.append(event['play'])
                elif 'jugador' in event:
                    hover_texts.append(event['jugador'])
                else:
                    hover_texts.append(f"{minutes}'")
            except:
                pass
        
        if times:
            fig.add_trace(go.Scatter(
                x=times,
                y=[y_position] * len(times),
                mode='markers',
                name=labels[event_type],
                marker=dict(size=12, color=colors[event_type]),
                text=[f"{t}'" for t in times],
                hovertext=hover_texts,
                hoverinfo='text'
            ))
            y_position += 1
    
    fig.update_layout(
        title=f"Event Timeline ({venue_filter.title()})",
        xaxis_title="Game Time (minutes)",
        xaxis=dict(range=[0, 95], dtick=10),
        yaxis=dict(showticklabels=False),
        template="plotly_white",
        height=400,
        showlegend=True,
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="right",
            x=1
        )
    )
    
    return fig

    # ============================================
# PDF REPORT GENERATION
# ============================================

from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import inch
import io
from dash import dcc

@callback(
    [Output('pdf-status', 'children'),
     Output('download-pdf', 'data')],
    Input('btn-generate-pdf', 'n_clicks'),
    State('global-data', 'data'),
    prevent_initial_call=True
)
def generate_pdf_report(n_clicks, stored_data):
    """
    Generates and downloads PDF report with chart
    """
    if not n_clicks or not stored_data:
        return html.Div(), None
    
    try:
        df = pd.DataFrame(stored_data)
        
        # Get matches with Box Score
        df_with_boxscore = df[df['box_score_url'].notna()].copy()
        
        # Collect events for chart
        all_goals_for = []
        all_goals_against = []
        
        for idx, match in df_with_boxscore.iterrows():
            try:
                analysis = scraper.analyze_match(
                    match['box_score_url'],
                    match['oponente']
                )
                if analysis:
                    all_goals_for.extend(analysis['goles_irvine'])
                    all_goals_against.extend(analysis['goles_oponente'])
            except:
                continue
        
        # Create chart
        events_by_type = {
            'goals_for': all_goals_for,
            'goals_against': all_goals_against
        }
        
        fig = create_multi_bin_chart(events_by_type, 'season')
        
        # Convert chart to image
        img_bytes = fig.to_image(format="png", width=800, height=500)
        
        # Create PDF
        buffer = io.BytesIO()
        doc = SimpleDocTemplate(buffer, pagesize=letter)
        elements = []
        styles = getSampleStyleSheet()
        
        # Title
        title = Paragraph("<b>TEAM SEASON REPORT</b>", styles['Title'])
        elements.append(title)
        elements.append(Spacer(1, 0.5*inch))
        
        # Date
        date_text = Paragraph(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}", styles['Normal'])
        elements.append(date_text)
        elements.append(Spacer(1, 0.3*inch))
        
        # Statistics
        total_matches = len(df)
        wins = len(df[df['resultado'] == 'W'])
        losses = len(df[df['resultado'] == 'L'])
        ties = len(df[df['resultado'] == 'T'])
        win_rate = (wins/total_matches*100) if total_matches > 0 else 0
        
        stats_title = Paragraph("<b>GENERAL STATISTICS</b>", styles['Heading2'])
        elements.append(stats_title)
        elements.append(Spacer(1, 0.2*inch))
        
        # Statistics table
        stats_data = [
            ['Metric', 'Value'],
            ['Total Matches', str(total_matches)],
            ['Wins', str(wins)],
            ['Losses', str(losses)],
            ['Ties', str(ties)],
            ['Win Rate', f"{win_rate:.1f}%"]
        ]
        
        stats_table = Table(stats_data, colWidths=[3*inch, 2*inch])
        stats_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#2C3E50')),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 12),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
            ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
            ('GRID', (0, 0), (-1, -1), 1, colors.black)
        ]))
        
        elements.append(stats_table)
        elements.append(Spacer(1, 0.5*inch))
        
        # PERFORMANCE CHART
        from reportlab.platypus import Image as RLImage
        
        chart_title = Paragraph("<b>PERFORMANCE CHART</b>", styles['Heading2'])
        elements.append(chart_title)
        elements.append(Spacer(1, 0.2*inch))
        
        # Convert bytes to Image
        img_buffer = io.BytesIO(img_bytes)
        img = RLImage(img_buffer, width=6*inch, height=3.75*inch)
        elements.append(img)
        elements.append(Spacer(1, 0.5*inch))
        
        # Match details
        details_title = Paragraph("<b>MATCH DETAILS</b>", styles['Heading2'])
        elements.append(details_title)
        elements.append(Spacer(1, 0.2*inch))
        
        # Matches table
        match_data = [['Date', 'Opponent', 'Venue', 'Result', 'Score']]
        for _, match in df.head(15).iterrows():
            venue = match.get('venue', 'N/A')
            match_data.append([
                match['fecha'],
                match['oponente'],
                venue,
                match['resultado'],
                match['marcador']
            ])
        
        match_table = Table(match_data, colWidths=[1.2*inch, 2*inch, 1*inch, 0.8*inch, 1*inch])
        match_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#18BC9C')),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 10),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
            ('BACKGROUND', (0, 1), (-1, -1), colors.white),
            ('GRID', (0, 0), (-1, -1), 1, colors.grey),
            ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.lightgrey])
        ]))
        
        elements.append(match_table)
        
        # Build PDF
        doc.build(elements)
        
        # Get PDF data
        pdf_data = buffer.getvalue()
        buffer.close()
        
        # Create filename
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"team_report_{timestamp}.pdf"
        
        # Save to outputs folder
        with open(f"outputs/{filename}", 'wb') as f:
            f.write(pdf_data)
        
        # Success message
        success_msg = dbc.Alert([
            html.I(className="bi bi-check-circle me-2"),
            f"✅ PDF with chart downloaded: {filename}"
        ], color="success", className="mt-3")
        
        return success_msg, dcc.send_bytes(pdf_data, filename)
    
    except Exception as e:
        print(f"❌ Error generating PDF: {str(e)}")
        import traceback
        traceback.print_exc()
        error_msg = dbc.Alert(
            f"❌ Error: {str(e)}",
            color="danger",
            className="mt-3"
        )
        return error_msg, None