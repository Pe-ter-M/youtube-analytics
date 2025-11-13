# YouTube Analytics ETL Pipeline

A production-ready data engineering pipeline that extracts, transforms, and loads YouTube channel analytics data into a structured database for analysis.

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![ETL](https://img.shields.io/badge/Data-Engineering-orange)
![API](https://img.shields.io/badge/REST-API-green)
![SQLite](https://img.shields.io/badge/Database-SQLite-lightgrey)

## 🚀 Project Overview

This project demonstrates a complete **ETL (Extract, Transform, Load)** pipeline that collects real-time YouTube channel statistics and processes them for analytical use. The pipeline successfully processed data from 4 major YouTube channels including Google for Developers, Marques Brownlee, Kurzgesagt, and Linus Tech Tips, handling over 20 million subscribers and billions of views.

## 📊 Pipeline Results

**Successfully Processed Channels:**
- ✅ **Google for Developers** - Analytics data extracted and stored
- ✅ **Marques Brownlee** - 20.5M subscribers, 1,779 videos, 5B+ views
- ✅ **Kurzgesagt – In a Nutshell** - 24.8M subscribers, 321 videos, 3.5B+ views
- ✅ **Linus Tech Tips** - 16.6M subscribers, 6,985 videos, 9B+ views

**Pipeline Metrics:**
- **4/4 Channels** successfully processed
- **100% Success Rate** in data extraction and loading
- **Zero API failures** with proper error handling
- **Secure credential management** using environment variables

## 🏗 System Architecture

### Data Flow
```
YouTube Data API v3
↓
[EXTRACT] - Python Requests → Raw JSON Data
↓
[TRANSFORM] - Pandas Processing → Structured DataFrames
↓
[LOAD] - SQLite Integration → Analytics Database
↓
Data Analysis & Business Intelligence
```

### Component Breakdown

**Extraction Layer**
- Secure API authentication using environment variables
- HTTP request handling with error recovery
- Rate limiting and graceful degradation
- Multi-channel data collection

**Transformation Layer**
- JSON normalization and data flattening
- Data type validation and conversion
- Timestamp standardization
- Data quality assurance checks

**Loading Layer**
- SQLite database management
- Schema design and table creation
- Batch data insertion
- Data integrity maintenance

## 🛠 Technical Implementation

### Core Technologies
- **Python 3.8+** - Primary programming language
- **YouTube Data API v3** - Data source integration
- **SQLite** - Database management system
- **Pandas** - Data transformation library
- **python-dotenv** - Secure configuration management
- **Requests** - HTTP library for API communication

### Key Features
- **Secure Configuration**: Environment variables for API key management
- **Error Handling**: Comprehensive try-catch blocks and validation
- **Modular Design**: Object-oriented programming approach
- **Data Validation**: Type checking and data quality assurance
- **Logging**: Detailed pipeline execution tracking

## 📁 Project Structure
```
youtube-etl-pipeline/
├── .env # Environment variables (API keys)
├── .gitignore # Git exclusion rules
├── requirements.txt # Python dependencies
├── config.py # Configuration management
├── youtube_etl.py # Main ETL pipeline
└── README.md # Project documentation
```

## 🔧 Installation & Setup

### Prerequisites
- Python 3.8 or higher
- YouTube Data API v3 access
- Google Cloud Console account

### Installation Steps

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd youtube-etl-pipeline

2. **Set Up Virtual Environment (Recommended)**

Create and activate a virtual environment to manage dependencies:

- Create virtual environment

```python
python -m venv youtube_etl_env
```

- Activate virtual environment

###### On Windows:
```bash
youtubeetl_env\Scripts\activate
```

###### On macOS/Linux:
```bash
source youtube_etl_env/bin/activate
```

3. **Install Dependencies**

Install all required Python packages:
```bash
pip install -r requirements.txt
```

4. **Configure YouTube API Access**

Create a Google Cloud Project:

- Go to Google Cloud Console

- Create a new project or select an existing one

- Enable the YouTube Data API v3

Create API Credentials:

- Navigate to "APIs & Services" → "Credentials"

- Click "Create Credentials" → "API Key"

- Copy your generated API key

5 **Configure Environment Variables**

Create a .env file in the project root directory:

```
#Create .env file
touch .env

#Add your configuration to the .env file:
# YouTube Data API Configuration
YOUTUBE_API_KEY=your_actual_api_key_here

# Database Configuration
DATABASE_NAME=youtube_analytics.db
```

6. **Run the ETL Pipeline**
Execute the main pipeline script:
```
bash
python youtube_etl.py
```

### Happy Analyzing! 🎯

