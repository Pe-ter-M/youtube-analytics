import requests
import pandas as pd
import sqlite3
from datetime import datetime
import time
from config import API_KEY, CHANNEL_IDS, DATABASE_NAME, validate_config


class YouTubeETL:
    def __init__(self, api_key):
        self.api_key = api_key
        self.base_url = "https://www.googleapis.com/youtube/v3"
    
    def extract_channel_data(self, channel_id):
        """Extract channel statistics from YouTube API"""
        try:
            # Get channel statistics
            url = f"{self.base_url}/channels?part=statistics,snippet&id={channel_id}&key={self.api_key}"
            response = requests.get(url)
            response.raise_for_status()
            data = response.json()
            
            if not data.get('items'):
                print(f"No data found for channel ID: {channel_id}")
                return None
            
            return data
            
        except requests.exceptions.RequestException as e:
            print(f"Error extracting data: {e}")
            return None
    
    def transform_data(self, raw_data, channel_id):
        """Transform raw JSON data into structured format"""
        if not raw_data or not raw_data.get('items'):
            return None
            
        try:
            item = raw_data['items'][0]
            stats = item['statistics']
            snippet = item['snippet']
            
            # Create structured data
            transformed_data = {
                'channel_id': channel_id,
                'channel_name': snippet.get('title', 'Unknown'),
                'subscriber_count': int(stats.get('subscriberCount', 0)),
                'video_count': int(stats.get('videoCount', 0)),
                'view_count': int(stats.get('viewCount', 0)),
                'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
                'data_extraction_time': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            }
            
            return transformed_data
            
        except Exception as e:
            print(f"Error transforming data: {e}")
            return None
    
    def create_database(self):
        """Create SQLite database and table"""
        conn = sqlite3.connect('youtube_analytics.db')
        cursor = conn.cursor()
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS channel_stats (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                channel_id TEXT NOT NULL,
                channel_name TEXT,
                subscriber_count INTEGER,
                video_count INTEGER,
                view_count INTEGER,
                timestamp TEXT,
                data_extraction_time TEXT,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        conn.commit()
        conn.close()
        print("Database and table created successfully!")
    
    def load_to_database(self, data):
        """Load transformed data to SQLite database"""
        if not data:
            return False
            
        try:
            conn = sqlite3.connect('youtube_analytics.db')
            cursor = conn.cursor()
            
            cursor.execute('''
                INSERT INTO channel_stats 
                (channel_id, channel_name, subscriber_count, video_count, view_count, timestamp, data_extraction_time)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            ''', (
                data['channel_id'],
                data['channel_name'],
                data['subscriber_count'],
                data['video_count'],
                data['view_count'],
                data['timestamp'],
                data['data_extraction_time']
            ))
            
            conn.commit()
            conn.close()
            print(f"Data loaded successfully for channel: {data['channel_name']}")
            return True
            
        except Exception as e:
            print(f"Error loading data to database: {e}")
            return False
    
    def run_pipeline(self, channel_ids):
        """Run complete ETL pipeline for multiple channels"""
        print("Starting YouTube ETL Pipeline...")
        
        # Create database
        self.create_database()
        
        successful_extractions = 0
        
        for channel_id in channel_ids:
            print(f"\nProcessing channel: {channel_id}")
            
            # Extract
            raw_data = self.extract_channel_data(channel_id)
            if not raw_data:
                continue
            
            # Transform
            transformed_data = self.transform_data(raw_data, channel_id)
            if not transformed_data:
                continue
            
            # Load
            if self.load_to_database(transformed_data):
                successful_extractions += 1
            
            # Avoid hitting API rate limits
            time.sleep(1)
        
        print(f"\n✅ ETL Pipeline completed! Successfully processed {successful_extractions}/{len(channel_ids)} channels")

def main():
    try:
        # Validate configuration first
        validate_config()
        
        print("🚀 Starting YouTube ETL Pipeline with Secure Configuration...")
        print(f"📊 Database: {DATABASE_NAME}")
        print(f"📺 Monitoring {len(CHANNEL_IDS)} channels")
        
        # Initialize and run ETL pipeline
        etl = YouTubeETL(API_KEY)
        etl.run_pipeline(CHANNEL_IDS)
        
        # Display results
        print("\n📊 Sample of stored data:")
        conn = sqlite3.connect(DATABASE_NAME)
        df = pd.read_sql_query("SELECT * FROM channel_stats ORDER BY created_at DESC LIMIT 3", conn)
        print(df[['channel_name', 'subscriber_count', 'video_count', 'view_count']])
        conn.close()
        
    except ValueError as e:
        print(f"Configuration Error: {e}")
        print("💡 Please make sure you have:")
        print("  1. Created a .env file")
        print("  2. Added YOUTUBE_API_KEY=your_actual_key to .env")
        print("  3. Installed python-dotenv: pip install python-dotenv")
    except Exception as e:
        print(f"Unexpected error: {e}")

if __name__ == "__main__":
    main()

