"""
============================================
WEB SCRAPER - 3C2A SPORTS
Complete scraper for Irvine Valley College
============================================
"""

import requests
from bs4 import BeautifulSoup
import pandas as pd
from datetime import datetime
import re

class Scraper3C2A:
    """
    Class for web scraping 3C2A Sports
    Specialized in opponent analysis for Irvine Valley
    """
    
    def __init__(self):
        self.base_url = "https://3c2asports.org"
        self.irvine_team_id = "pd2msqrhfox3ougx"
        self.irvine_schedule_url = f"{self.base_url}/sports/msoc/2025-26/schedule?teamId={self.irvine_team_id}"
        
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        })
    
    def _get_soup(self, url):
        """
        Gets parsed HTML content from a URL
        
        Args:
            url (str): URL to scrape
            
        Returns:
            BeautifulSoup: Parsed object or None if fails
        """
        try:
            response = self.session.get(url, timeout=10)
            response.raise_for_status()
            return BeautifulSoup(response.content, 'html.parser')
        except Exception as e:
            print(f"❌ Error fetching {url}: {str(e)}")
            return None
    
    def get_irvine_matches(self):
        """
        Gets all Irvine Valley College matches
        
        Returns:
            pd.DataFrame: DataFrame with match information
        """
        print(f"🔍 Getting Irvine Valley matches...")
        
        soup = self._get_soup(self.irvine_schedule_url)
        if not soup:
            return pd.DataFrame()
        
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
                    
                    # Result
                    result_span = game.find('span', attrs={'data-context': 'result'})
                    if result_span:
                        result_type = result_span.text.strip()  # W, L, D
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
                            box_score_link = self.base_url + link.get('href')
                            break
                    
                    match_info = {
                        'mes': month_name,
                        'fecha': date_text,
                        'oponente': opponent,
                        'resultado': result_type,
                        'marcador': score,
                        'box_score_url': box_score_link
                    }
                    
                    matches_data.append(match_info)
                    print(f"      ✅ {date_text} vs {opponent}: {result_type} {score}")
                
                except Exception as e:
                    print(f"      ⚠️ Error processing match: {str(e)}")
                    continue
        
        df = pd.DataFrame(matches_data)
        print(f"\n✅ Total matches found: {len(df)}")
        return df
    
    def get_box_score_data(self, box_score_url):
        """
        Extracts complete data from a Box Score
        
        Args:
            box_score_url (str): Box Score URL
            
        Returns:
            dict: Dictionary with rosters, scoring and penalties
        """
        print(f"\n🔍 Extracting Box Score data...")
        
        soup = self._get_soup(box_score_url)
        if not soup:
            return None
        
        data = {
            'rosters': {},
            'scoring': [],
            'penalties': []
        }
        
        # 1. EXTRACT ROSTERS
        print("   📋 Extracting rosters...")
        data['rosters'] = self._extract_rosters(soup)
        
        # 2. EXTRACT SCORING SUMMARY
        print("   ⚽ Extracting Scoring Summary...")
        data['scoring'] = self._extract_scoring_summary(soup)
        
        # 3. EXTRACT PENALTY SUMMARY
        print("   🟨 Extracting Penalty Summary...")
        data['penalties'] = self._extract_penalty_summary(soup)
        
        return data
    
    def _extract_rosters(self, soup):
        """
        Extracts rosters from both teams
        
        Args:
            soup: BeautifulSoup object
            
        Returns:
            dict: {'Team Name': [list of players]}
        """
        rosters = {}
        
        # Find all tables with rosters
        tables = soup.find_all('table', class_='table')
        
        for table in tables:
            # Find caption with team name
            caption = table.find('caption')
            if not caption:
                continue
            
            team_name_tag = caption.find('span', class_='team-name')
            if not team_name_tag:
                continue
            
            team_name = team_name_tag.text.strip()
            
            # Extract players
            players = []
            rows = table.find('tbody').find_all('tr')
            
            for row in rows:
                # Skip totals row
                if 'totals' in row.get('class', []):
                    continue
                
                player_link = row.find('a', class_='player-name')
                if not player_link:
                    # Could be "Team"
                    player_span = row.find('span', class_='player-name')
                    if player_span:
                        player_name = player_span.text.strip()
                    else:
                        continue
                else:
                    player_name = player_link.text.strip()
                
                # Get statistics
                cells = row.find_all('td')
                if len(cells) >= 4:
                    player_data = {
                        'nombre': player_name,
                        'sh': cells[0].text.strip(),   # Shots
                        'sog': cells[1].text.strip(),  # Shots on Goal
                        'g': cells[2].text.strip(),    # Goals
                        'a': cells[3].text.strip()     # Assists
                    }
                    players.append(player_data)
            
            rosters[team_name] = players
            print(f"      ✅ {team_name}: {len(players)} players")
        
        return rosters
    
    def _extract_scoring_summary(self, soup):
        """
        Extracts goals summary (Scoring Summary)
        
        Args:
            soup: BeautifulSoup object
            
        Returns:
            list: List of goals
        """
        scoring_data = []
        
        # Find Scoring Summary table
        tables = soup.find_all('table', class_='table')
        
        for table in tables:
            caption = table.find('caption')
            if not caption or 'Scoring Summary' not in caption.text:
                continue
            
            rows = table.find('tbody').find_all('tr')
            
            for row in rows:
                try:
                    # Team logo (for identification)
                    logo_div = row.find('div', class_='team-logo')
                    team_name = "Unknown"
                    if logo_div:
                        team_span = logo_div.find('span', class_='offscreen')
                        if team_span:
                            team_name = team_span.text.strip()
                    
                    # Period
                    period_span = row.find('span', class_='period')
                    period = period_span.text.strip() if period_span else "N/A"
                    
                    # Time
                    time_cell = row.find('td', class_='time')
                    time = time_cell.text.strip() if time_cell else "N/A"
                    
                    # Play (player and assist)
                    play_cell = row.find('td', class_='text')
                    play = play_cell.text.strip() if play_cell else "N/A"
                    
                    # Score
                    total_cell = row.find('td', class_='total')
                    score = total_cell.text.strip() if total_cell else "N/A"
                    
                    goal_data = {
                        'equipo': team_name,
                        'periodo': period,
                        'tiempo': time,
                        'play': play,
                        'marcador': score
                    }
                    
                    scoring_data.append(goal_data)
                    print(f"      ⚽ {team_name}: {play} ({time})")
                
                except Exception as e:
                    print(f"      ⚠️ Error extracting goal: {str(e)}")
                    continue
        
        return scoring_data
    
    def _extract_penalty_summary(self, soup):
        """
        Extracts cards summary (Penalty Summary)
        
        Args:
            soup: BeautifulSoup object
            
        Returns:
            list: List of cards
        """
        penalty_data = []
        
        # Find Penalty Summary table
        tables = soup.find_all('table', class_='table')
        
        for table in tables:
            caption = table.find('caption')
            if not caption or 'Penalty Summary' not in caption.text:
                continue
            
            rows = table.find('tbody').find_all('tr')
            
            for row in rows:
                try:
                    # Team logo
                    logo_div = row.find('div', class_='team-logo')
                    team_name = "Unknown"
                    if logo_div:
                        team_span = logo_div.find('span', class_='offscreen')
                        if team_span:
                            team_name = team_span.text.strip()
                    
                    # Period
                    period_span = row.find('span', class_='period')
                    period = period_span.text.strip() if period_span else "N/A"
                    
                    # Time
                    time_cell = row.find('td', class_='time')
                    time = time_cell.text.strip() if time_cell else "N/A"
                    
                    # Card type and player
                    foul_cell = row.find('td', class_='text')
                    if foul_cell:
                        foul_text = foul_cell.text.strip()
                        # Extract card type
                        if 'Yellow card' in foul_text:
                            card_type = 'Yellow'
                        elif 'Red card' in foul_text:
                            card_type = 'Red'
                        else:
                            card_type = 'Unknown'
                        
                        # Extract player name (after " - ")
                        parts = foul_text.split(' - ')
                        player = parts[-1].strip() if len(parts) > 1 else "Unknown"
                    else:
                        card_type = "Unknown"
                        player = "Unknown"
                    
                    penalty = {
                        'equipo': team_name,
                        'periodo': period,
                        'tiempo': time,
                        'tipo_tarjeta': card_type,
                        'jugador': player
                    }
                    
                    penalty_data.append(penalty)
                    print(f"      🟨 {team_name}: {card_type} - {player} ({time})")
                
                except Exception as e:
                    print(f"      ⚠️ Error extracting card: {str(e)}")
                    continue
        
        return penalty_data
    
    def analyze_match(self, box_score_url, opponent_name):
        """
        Complete match analysis - GENERIC VERSION
        Works for ANY team, not just Irvine Valley
        
        Args:
            box_score_url (str): Box Score URL
            opponent_name (str): Opponent name
            
        Returns:
            dict: Complete match analysis
        """
        print(f"\n{'='*60}")
        print(f"🔍 ANALYZING MATCH vs {opponent_name}")
        print(f"{'='*60}")
        
        # Extract Box Score data
        box_data = self.get_box_score_data(box_score_url)
        
        if not box_data:
            print("❌ Could not extract Box Score data")
            return None
        
        # Get both team names from rosters
        team_names = list(box_data['rosters'].keys())
        
        if len(team_names) < 2:
            print("❌ Could not identify both teams")
            return None
        
        # Determine which is the analyzed team (the one NOT matching opponent_name)
        analyzed_team = None
        opponent_team = None
        
        for team_name in team_names:
            # Normalize names for comparison (remove extra spaces, case insensitive)
            normalized_team = team_name.strip().lower()
            normalized_opponent = opponent_name.strip().lower()
            
            if normalized_opponent in normalized_team or normalized_team in normalized_opponent:
                opponent_team = team_name
            else:
                analyzed_team = team_name
        
        # Fallback: if we couldn't match, use first as analyzed, second as opponent
        if not analyzed_team:
            analyzed_team = team_names[0]
            opponent_team = team_names[1] if len(team_names) > 1 else opponent_name
        
        print(f"\n📋 Teams identified:")
        print(f"   🏠 Analyzed Team: {analyzed_team}")
        print(f"   ✈️ Opponent: {opponent_team}")
        
        # Build player sets for each team
        analyzed_players = set()
        opponent_players = set()
        
        for team_name, players in box_data['rosters'].items():
            for player in players:
                player_name = player['nombre'].strip()
                if team_name == analyzed_team:
                    analyzed_players.add(player_name)
                else:
                    opponent_players.add(player_name)
        
        print(f"   📊 {analyzed_team} roster: {len(analyzed_players)} players")
        print(f"   📊 {opponent_team} roster: {len(opponent_players)} players")
        
        # Classify goals by comparing player names with rosters
        print(f"\n⚽ GOALS ANALYSIS:")
        analyzed_goals = []
        opponent_goals = []
        
        for goal in box_data['scoring']:
            # Extract player name from 'play' (before first parenthesis)
            play_text = goal['play']
            player_name = play_text.split('(')[0].strip()
            
            # Also check for "Own goal" cases
            is_own_goal = 'own goal' in play_text.lower()
            
            # Compare with rosters
            in_analyzed = player_name in analyzed_players
            in_opponent = player_name in opponent_players
            
            if in_analyzed and not is_own_goal:
                analyzed_goals.append(goal)
                print(f"   ✅ {analyzed_team}: {play_text} - {goal['tiempo']}")
            elif in_opponent and not is_own_goal:
                opponent_goals.append(goal)
                print(f"   ⚠️ {opponent_team}: {play_text} - {goal['tiempo']}")
            elif is_own_goal:
                # Own goal counts for the opposite team
                if in_analyzed:
                    opponent_goals.append(goal)
                    print(f"   🎯 Own goal (counts for {opponent_team}): {play_text} - {goal['tiempo']}")
                else:
                    analyzed_goals.append(goal)
                    print(f"   🎯 Own goal (counts for {analyzed_team}): {play_text} - {goal['tiempo']}")
            else:
                # Couldn't match - try by team name in goal data
                if goal['equipo'] == analyzed_team:
                    analyzed_goals.append(goal)
                    print(f"   ⚠️ {analyzed_team} (by team name): {play_text} - {goal['tiempo']}")
                else:
                    opponent_goals.append(goal)
                    print(f"   ⚠️ {opponent_team} (by team name): {play_text} - {goal['tiempo']}")
        
        # Classify cards by comparing player names with rosters
        print(f"\n🟨 CARDS ANALYSIS:")
        analyzed_cards = []
        opponent_cards = []
        
        for penalty in box_data['penalties']:
            player_name = penalty['jugador'].strip()
            
            # Compare with rosters
            in_analyzed = player_name in analyzed_players
            in_opponent = player_name in opponent_players
            
            if in_analyzed:
                analyzed_cards.append(penalty)
                print(f"   ℹ️ {analyzed_team}: {penalty['tipo_tarjeta']} - {player_name} ({penalty['tiempo']})")
            elif in_opponent:
                opponent_cards.append(penalty)
                print(f"   ℹ️ {opponent_team}: {penalty['tipo_tarjeta']} - {player_name} ({penalty['tiempo']})")
            else:
                # Couldn't match - try by team name
                if penalty['equipo'] == analyzed_team:
                    analyzed_cards.append(penalty)
                    print(f"   ℹ️ {analyzed_team} (by team name): {penalty['tipo_tarjeta']} - {player_name} ({penalty['tiempo']})")
                else:
                    opponent_cards.append(penalty)
                    print(f"   ℹ️ {opponent_team} (by team name): {penalty['tipo_tarjeta']} - {player_name} ({penalty['tiempo']})")
        
        analysis = {
            'equipo_analizado': analyzed_team,
            'oponente': opponent_team,
            'rosters': box_data['rosters'],
            'goles_irvine': analyzed_goals,  # Keep same key name for compatibility
            'goles_oponente': opponent_goals,
            'tarjetas_irvine': analyzed_cards,  # Keep same key name for compatibility
            'tarjetas_oponente': opponent_cards,
            'total_goles_irvine': len(analyzed_goals),
            'total_goles_oponente': len(opponent_goals),
            'total_tarjetas_irvine': len(analyzed_cards),
            'total_tarjetas_oponente': len(opponent_cards)
        }
        
        print(f"\n📊 SUMMARY:")
        print(f"   Irvine Goals: {len(analyzed_goals)}")
        print(f"   {opponent_team} Goals: {len(opponent_goals)}")
        print(f"   Irvine Cards: {len(analyzed_cards)}")
        print(f"   {opponent_team} Cards: {len(opponent_cards)}")
        
        return analysis


# ============================================
# HELPER FUNCTIONS
# ============================================

def get_irvine_matches():
    """Gets all Irvine Valley matches"""
    scraper = Scraper3C2A()
    return scraper.get_irvine_matches()


def analyze_opponent_match(box_score_url, opponent_name):
    """Analyzes a specific match against an opponent"""
    scraper = Scraper3C2A()
    return scraper.analyze_match(box_score_url, opponent_name)


# ============================================
# TESTING
# ============================================
def get_conference_standings():
    """
    Gets Orange Empire Conference standings table
    
    Returns:
        pd.DataFrame: Standings table
    """
    url = "https://3c2asports.org/sports/msoc/2025-26/standings"
    
    try:
        print("🔍 Getting Orange Empire Conference standings...")
        
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
        }
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        
        soup = BeautifulSoup(response.content, 'html.parser')
        
        # Find Orange Empire Conference title
        orange_empire_header = soup.find('h3', string='ORANGE EMPIRE')
        
        if not orange_empire_header:
            print("⚠️ Orange Empire section not found")
            return pd.DataFrame()
        
        # Table is after h3, inside div.standings-page
        standings_div = orange_empire_header.find_next('div', class_='standings-page')
        
        if not standings_div:
            print("⚠️ Standings div not found")
            return pd.DataFrame()
        
        # Find table inside div
        table = standings_div.find('table')
        
        if not table:
            print("⚠️ Table not found")
            return pd.DataFrame()
        
        teams_data = []
        
        # Extract team rows (tbody > tr)
        tbody = table.find('tbody')
        if not tbody:
            print("⚠️ Tbody not found")
            return pd.DataFrame()
        
        rows = tbody.find_all('tr')
        
        for idx, row in enumerate(rows, 1):
            # Get team name
            team_cell = row.find('th', class_='team-name')
            if not team_cell:
                continue
            
            team_link = team_cell.find('a')
            if not team_link:
                continue
            
            team_name = team_link.text.strip()
            schedule_url = f"https://3c2asports.org{team_link['href']}" if team_link.has_attr('href') else None
            
            # Get all stats cells
            stats_cols = row.find_all('td', class_='stats-col')
            
            if len(stats_cols) < 5:
                continue
            
            # First 5 columns with bg-emphasis are Conference stats
            # GP, W, L, TIES, PCT (Conference)
            try:
                conf_gp = stats_cols[0].text.strip()
                conf_w = stats_cols[1].text.strip()
                conf_l = stats_cols[2].text.strip()
                conf_ties = stats_cols[3].text.strip()
                conf_pct = stats_cols[4].text.strip()
                
                teams_data.append({
                    'posicion': idx,
                    'equipo': team_name,
                    'pj_conf': conf_gp,
                    'victorias': conf_w,
                    'derrotas': conf_l,
                    'empates': conf_ties,
                    'porcentaje': conf_pct,
                    'schedule_url': schedule_url
                })
                
                print(f"   ✅ {idx}. {team_name}: {conf_w}-{conf_l}-{conf_ties} ({conf_pct})")
                
            except Exception as e:
                print(f"   ⚠️ Error processing {team_name}: {str(e)}")
                continue
        
        df = pd.DataFrame(teams_data)
        print(f"✅ Total teams in Orange Empire: {len(df)}")
        
        return df
    
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        return pd.DataFrame()