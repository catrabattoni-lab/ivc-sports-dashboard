"""
============================================
CENTRAL PROJECT CONFIGURATION
Sports Analytics Dashboard - Module 9
============================================
"""

import os

# ============================================
# GENERAL CONFIGURATION
# ============================================
APP_TITLE = "Sports Analytics Dashboard"
APP_VERSION = "1.0.0"
DEBUG = os.getenv("DEBUG", "True") == "True"
PORT = int(os.getenv("PORT", 8050))

# ============================================
# WEB SCRAPING - 3C2A SPORTS
# ============================================
BASE_URL_3C2A = "https://www.3c2asports.com"

# Specific URLs (adjust as needed)
CONFERENCE_URL = f"{BASE_URL_3C2A}/sports/msoc/2024-25/teams"
SCHEDULE_URL = f"{BASE_URL_3C2A}/sports/msoc/2024-25/schedule"

# Scraping configuration
SCRAPING_TIMEOUT = 10  # seconds
USER_AGENT = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"

# ============================================
# DATA PATHS
# ============================================
DATA_FOLDER = "data"
REPORTS_FOLDER = "outputs"

# Create folders if they don't exist
os.makedirs(DATA_FOLDER, exist_ok=True)
os.makedirs(REPORTS_FOLDER, exist_ok=True)

# ============================================
# VISUAL THEME
# ============================================
# Bootstrap theme
BOOTSTRAP_THEME = "https://cdn.jsdelivr.net/npm/bootswatch@5.3.2/dist/flatly/bootstrap.min.css"

# Main colors
COLORS = {
    "primary": "#2C3E50",
    "secondary": "#18BC9C",
    "success": "#18BC9C",
    "danger": "#E74C3C",
    "warning": "#F39C12",
    "info": "#3498DB",
    "light": "#ECF0F1",
    "dark": "#2C3E50",
}

# ============================================
# VISUALIZATION CONFIGURATION
# ============================================
PLOTLY_CONFIG = {
    "displayModeBar": True,
    "displaylogo": False,
    "modeBarButtonsToRemove": ["pan2d", "lasso2d"],
}

# Plotly template
PLOTLY_TEMPLATE = "plotly_white"

# ============================================
# VALIDATIONS
# ============================================
def validate_config():
    """Validates that configuration is complete"""
    errors = []
    
    # Add validation checks here if needed
    
    if errors:
        print("\n" + "="*50)
        print("CONFIGURATION ERRORS:")
        for error in errors:
            print(f"  {error}")
        print("="*50 + "\n")
        return False
    
    return True

# Run validation on import
if __name__ != "__main__":
    validate_config()
