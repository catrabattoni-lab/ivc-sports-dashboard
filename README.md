# ⚽ Sports Analytics Dashboard

**Module 9 - Collaborative Activity Option 4**  
UCAM - Master's Degree in AI Applied to Sports

Advanced dashboard for sports data analysis combining web scraping, interactive visualizations, and automatic PDF report generation.

---

## 📋 Table of Contents

- [Features](#-features)
- [Tech Stack](#-tech-stack)
- [Project Structure](#-project-structure)
- [Installation](#-installation)
- [Usage](#-usage)
- [Screenshots](#-screenshots)
- [Author](#-author)

---

## ✨ Features

### 🕷️ **Web Scraping**
- Real-time data extraction from 3C2A Sports
- Conference team information
- Match schedules and results
- Detailed Box Score analysis
- Player statistics

### 📊 **Interactive Visualizations**
- **Statistics Dashboard**: Pie charts, bar charts, comparative tables
- **Heat Maps**: Monthly performance visualization
- **Radar Charts**: Multi-dimensional team analysis
- Dynamic and responsive charts with Plotly

### 📄 **Automatic Reports**
- PDF report generation with ReportLab
- CSV data export
- Professional formatting
- Season statistics and analysis

---

## 🛠️ Tech Stack

### Core Technologies
- **Python 3.13+**
- **Dash 2.18.2** - Web framework
- **Dash Bootstrap Components 1.6.0** - UI components
- **Plotly 5.24.1** - Interactive visualizations

### Web Scraping
- **Requests 2.32.3** - HTTP requests
- **BeautifulSoup4 4.12.3** - HTML parsing
- **lxml 5.3.0** - XML/HTML processing
- **Selenium 4.26.1** - Browser automation

### Data Processing
- **Pandas 2.2.3** - Data manipulation
- **NumPy 2.1.3** - Numerical computing

### Report Generation
- **ReportLab 4.2.5** - PDF generation
- **Pillow 11.0.0** - Image processing

---

## 📁 Project Structure
```
Dashboard_para_SSD_IVC/
│
├── 📄 app.py                 # Main application
├── 📄 requirements.txt       # Dependencies
├── 📄 README.md             # Documentation
├── 📄 .env.example          # Environment variables template
│
├── ⚙️ config/
│   └── settings.py          # Central configuration
│
├── 📄 layouts/              # Page layouts
│   ├── __init__.py
│   ├── home.py              # Home page
│   ├── scraping.py          # Web scraping page
│   ├── analysis.py          # Analysis page
│   └── reports.py           # Reports page
│
├── 🔄 callbacks/            # Dash callbacks
│   ├── __init__.py
│   ├── scraping_callbacks.py
│   ├── analysis_callbacks.py
│   ├── pdf_callbacks.py
│   └── reports_callbacks.py
│
├── 🛠️ utils/                # Utilities
│   ├── __init__.py
│   ├── scraper_3c2a.py      # Web scraper
│   ├── visualizations.py    # Plotly charts
│   └── pdf_generator.py     # PDF generation
│
├── 🎨 assets/               # Static files
│   └── custom.css
│
├── 💾 data/                 # Data storage
│
└── 📂 outputs/              # Generated reports
```

---

## 🚀 Installation

### Prerequisites
- Python 3.13 or higher
- pip (Python package manager)
- Git (optional)

### Steps

1. **Clone or download the repository**
```bash
   # If using Git
   git clone <repository-url>
   cd Dashboard_para_SSD_IVC
   
   # Or simply extract the ZIP file
```

2. **Create a virtual environment (recommended)**
```bash
   python -m venv venv
   
   # Activate on Windows
   venv\Scripts\activate
   
   # Activate on macOS/Linux
   source venv/bin/activate
```

3. **Install dependencies**
```bash
   pip install -r requirements.txt
```

4. **Run the application**
```bash
   python app.py
```

5. **Open in browser**
```
   http://localhost:8050
```

---

## 💻 Usage

### 1. Web Scraping
1. Navigate to **🕷️ Web Scraping**
2. Select data type:
   - **Conference teams**: Gets all Orange Empire Conference teams
   - **Match schedule**: Gets Irvine Valley match schedule
   - **Team statistics**: Gets detailed player statistics
3. Click **"Start Scraping"**
4. Wait for data extraction

### 2. Analysis & Visualizations
1. Navigate to **📊 Analysis**
2. Explore different tabs:
   - **Statistics**: General charts and tables
   - **Heat Maps**: Performance by period
   - **Radar Chart**: Multi-dimensional analysis
3. Interact with charts (zoom, pan, hover)

### 3. Generate Reports
1. Navigate to **📄 Reports**
2. Configure report type
3. Select content to include
4. Click **"Generate PDF Report"** or **"Download CSV Data"**
5. File downloads automatically

---

## 📸 Screenshots

### Home Page
Dashboard home page with feature overview and navigation.

### Web Scraping
Real-time data extraction from 3C2A Sports with progress indicators.

### Interactive Analysis
Advanced visualizations with Plotly: statistics, heat maps, and radar charts.

### PDF Reports
Professional PDF reports with statistics, charts, and analysis.

---

## 👨‍💻 Author

**Claudio Trabattoni**  
Email: ctrabattoni@ivc.edu  
Position: Soccer Coach - Irvine Valley College  
Program: Master's in AI Applied to Sports - UCAM

---

## 📝 License

This project was developed as part of Module 9 coursework at UCAM.  
For educational purposes only.

---

## 🙏 Acknowledgments

- **UCAM** - Universidad Católica de Murcia
- **Irvine Valley College** - Soccer Program
- **3C2A Sports** - Data source
- **Dash & Plotly** - Visualization framework

---

## 📧 Contact

For questions or suggestions about this project:
- Email: ctrabattoni@ivc.edu
- Institution: Irvine Valley College

---

**Developed with ❤️ and Python**