"""
============================================
ADVANCED VISUALIZATIONS
============================================

Module for creating interactive charts with Plotly
"""

import plotly.graph_objects as go
import plotly.express as px
import pandas as pd
import numpy as np
from config.settings import PLOTLY_CONFIG, PLOTLY_TEMPLATE, COLORS

class AdvancedVisualizations:
    """
    Class for creating advanced visualizations
    """
    
    def __init__(self):
        self.config = PLOTLY_CONFIG
        self.template = PLOTLY_TEMPLATE
        self.colors = COLORS
    
    def create_radar_chart(self, team_name, stats_dict):
        """
        Creates a radar chart to visualize team statistics
        
        Args:
            team_name (str): Team name
            stats_dict (dict): Dictionary with statistics
                               Ex: {'Attack': 85, 'Defense': 70, ...}
            
        Returns:
            go.Figure: Plotly chart
        """
        categories = list(stats_dict.keys())
        values = list(stats_dict.values())
        
        # Close the polygon
        categories_closed = categories + [categories[0]]
        values_closed = values + [values[0]]
        
        fig = go.Figure()
        
        fig.add_trace(go.Scatterpolar(
            r=values_closed,
            theta=categories_closed,
            fill='toself',
            name=team_name,
            line_color=self.colors['primary'],
            fillcolor=self.colors['secondary'],
            opacity=0.6
        ))
        
        fig.update_layout(
            polar=dict(
                radialaxis=dict(
                    visible=True,
                    range=[0, 100]
                )
            ),
            showlegend=True,
            title=f"Performance Analysis: {team_name}",
            template=self.template,
            height=500
        )
        
        return fig
    
    def create_heatmap(self, data_matrix, x_labels, y_labels, title="Heat Map"):
        """
        Creates a heat map
        
        Args:
            data_matrix (list or np.array): Data matrix
            x_labels (list): X-axis labels
            y_labels (list): Y-axis labels
            title (str): Chart title
            
        Returns:
            go.Figure: Plotly chart
        """
        fig = go.Figure(data=go.Heatmap(
            z=data_matrix,
            x=x_labels,
            y=y_labels,
            colorscale='RdYlGn',
            text=data_matrix,
            texttemplate='%{text}',
            textfont={"size": 10},
            colorbar=dict(title="Value")
        ))
        
        fig.update_layout(
            title=title,
            xaxis_title="",
            yaxis_title="",
            template=self.template,
            height=500
        )
        
        return fig
    
    def create_comparison_bar(self, team1_name, team1_stats, team2_name, team2_stats):
        """
        Creates a comparative bar chart between two teams
        
        Args:
            team1_name (str): Team 1 name
            team1_stats (dict): Team 1 statistics
            team2_name (str): Team 2 name
            team2_stats (dict): Team 2 statistics
            
        Returns:
            go.Figure: Plotly chart
        """
        categories = list(team1_stats.keys())
        
        fig = go.Figure()
        
        fig.add_trace(go.Bar(
            name=team1_name,
            x=categories,
            y=list(team1_stats.values()),
            marker_color=self.colors['primary']
        ))
        
        fig.add_trace(go.Bar(
            name=team2_name,
            x=categories,
            y=list(team2_stats.values()),
            marker_color=self.colors['secondary']
        ))
        
        fig.update_layout(
            title=f"Comparison: {team1_name} vs {team2_name}",
            barmode='group',
            xaxis_title="Category",
            yaxis_title="Value",
            template=self.template,
            height=500
        )
        
        return fig
    
    def create_timeline_chart(self, df, x_col, y_col, title="Evolution"):
        """
        Creates a timeline chart
        
        Args:
            df (pd.DataFrame): DataFrame with data
            x_col (str): Column name for X-axis (dates)
            y_col (str): Column name for Y-axis
            title (str): Chart title
            
        Returns:
            go.Figure: Plotly chart
        """
        fig = px.line(
            df,
            x=x_col,
            y=y_col,
            title=title,
            markers=True,
            template=self.template
        )
        
        fig.update_traces(
            line_color=self.colors['primary'],
            line_width=3
        )
        
        fig.update_layout(
            xaxis_title="Date",
            yaxis_title=y_col,
            height=400
        )
        
        return fig
    
    def create_scatter_plot(self, df, x_col, y_col, color_col=None, title="Scatter Plot"):
        """
        Creates a scatter plot
        
        Args:
            df (pd.DataFrame): DataFrame with data
            x_col (str): Column for X-axis
            y_col (str): Column for Y-axis
            color_col (str): Column for color (optional)
            title (str): Chart title
            
        Returns:
            go.Figure: Plotly chart
        """
        fig = px.scatter(
            df,
            x=x_col,
            y=y_col,
            color=color_col,
            title=title,
            template=self.template,
            size_max=15
        )
        
        fig.update_traces(marker=dict(size=12))
        
        fig.update_layout(
            xaxis_title=x_col,
            yaxis_title=y_col,
            height=500
        )
        
        return fig
    
    def create_pie_chart(self, labels, values, title="Distribution"):
        """
        Creates a pie chart
        
        Args:
            labels (list): Labels
            values (list): Values
            title (str): Chart title
            
        Returns:
            go.Figure: Plotly chart
        """
        fig = go.Figure(data=[go.Pie(
            labels=labels,
            values=values,
            hole=0.3
        )])
        
        fig.update_layout(
            title=title,
            template=self.template,
            height=400
        )
        
        return fig
    
    def create_box_plot(self, df, y_col, x_col=None, title="Data Distribution"):
        """
        Creates a box plot
        
        Args:
            df (pd.DataFrame): DataFrame with data
            y_col (str): Column for values
            x_col (str): Column for categories (optional)
            title (str): Chart title
            
        Returns:
            go.Figure: Plotly chart
        """
        fig = px.box(
            df,
            x=x_col,
            y=y_col,
            title=title,
            template=self.template
        )
        
        fig.update_layout(
            xaxis_title=x_col if x_col else "",
            yaxis_title=y_col,
            height=500
        )
        
        return fig
    
    def create_multi_radar(self, teams_stats):
        """
        Creates a radar chart to compare multiple teams
        
        Args:
            teams_stats (dict): Dictionary with teams and their stats
                                Ex: {'Team A': {'Attack': 85, ...}, 'Team B': {...}}
            
        Returns:
            go.Figure: Plotly chart
        """
        fig = go.Figure()
        
        # Get categories (assuming all have the same ones)
        first_team = list(teams_stats.keys())[0]
        categories = list(teams_stats[first_team].keys())
        categories_closed = categories + [categories[0]]
        
        # Colors for each team
        colors = [self.colors['primary'], self.colors['secondary'], 
                  self.colors['info'], self.colors['warning']]
        
        for idx, (team_name, stats) in enumerate(teams_stats.items()):
            values = list(stats.values())
            values_closed = values + [values[0]]
            
            color = colors[idx % len(colors)]
            
            fig.add_trace(go.Scatterpolar(
                r=values_closed,
                theta=categories_closed,
                fill='toself',
                name=team_name,
                line_color=color,
                opacity=0.6
            ))
        
        fig.update_layout(
            polar=dict(
                radialaxis=dict(
                    visible=True,
                    range=[0, 100]
                )
            ),
            showlegend=True,
            title="Multi-Team Comparison",
            template=self.template,
            height=600
        )
        
        return fig


# ============================================
# HELPER FUNCTIONS
# ============================================

def create_radar(team_name, stats):
    """Helper function to create radar chart"""
    viz = AdvancedVisualizations()
    return viz.create_radar_chart(team_name, stats)


def create_heatmap(data, x_labels, y_labels, title="Heat Map"):
    """Helper function to create heat map"""
    viz = AdvancedVisualizations()
    return viz.create_heatmap(data, x_labels, y_labels, title)


def create_comparison(team1_name, team1_stats, team2_name, team2_stats):
    """Helper function to create comparison"""
    viz = AdvancedVisualizations()
    return viz.create_comparison_bar(team1_name, team1_stats, team2_name, team2_stats)


# ============================================
# TESTING
# ============================================
if __name__ == "__main__":
    print("Testing Visualizations...")
    
    viz = AdvancedVisualizations()
    
    # Test radar chart
    stats = {
        'Attack': 85,
        'Defense': 70,
        'Possession': 75,
        'Passing': 80,
        'Physical': 65
    }
    
    fig = viz.create_radar_chart("Example Team", stats)
    print("✅ Radar chart created")
    
    # Test heatmap
    data = np.random.randint(0, 100, size=(5, 5))
    fig2 = viz.create_heatmap(data, 
                                ['A', 'B', 'C', 'D', 'E'],
                                ['1', '2', '3', '4', '5'])
    print("✅ Heatmap created")
    
    print("\n✅ Testing complete")
