"""
Database models and initialization for the E-Commerce Review Analysis Platform
"""
import sqlite3
from datetime import datetime
from typing import Optional, List, Dict, Any
import json
from pathlib import Path

DATABASE_PATH = Path(__file__).parent.parent / "data" / "reviews.db"

class ReviewDatabase:
    def __init__(self, db_path: str = None):
        self.db_path = str(db_path or DATABASE_PATH)
        Path(self.db_path).parent.mkdir(parents=True, exist_ok=True)
        self.init_database()
    
    def get_connection(self):
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        return conn
    
    def init_database(self):
        """Initialize database schema"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        # Products table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS products (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                url TEXT UNIQUE NOT NULL,
                title TEXT NOT NULL,
                platform TEXT NOT NULL,
                asin_sku TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Reviews table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS reviews (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                product_id INTEGER NOT NULL,
                review_text TEXT NOT NULL,
                rating REAL NOT NULL,
                reviewer_name TEXT,
                verified_purchase BOOLEAN,
                helpful_votes INTEGER DEFAULT 0,
                review_date TIMESTAMP,
                source TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (product_id) REFERENCES products(id)
            )
        ''')
        
        # Analysis results table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS analyses (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                product_id INTEGER NOT NULL,
                analysis_type TEXT NOT NULL,
                sentiment_score REAL,
                sentiment_label TEXT,
                key_aspects TEXT,
                top_keywords TEXT,
                emotion_analysis TEXT,
                aspect_sentiments TEXT,
                summary TEXT,
                recommendations TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (product_id) REFERENCES products(id)
            )
        ''')
        
        # Analysis trends table (for tracking over time)
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS analysis_trends (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                product_id INTEGER NOT NULL,
                date_analyzed TIMESTAMP,
                avg_sentiment REAL,
                review_count INTEGER,
                positive_count INTEGER,
                neutral_count INTEGER,
                negative_count INTEGER,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (product_id) REFERENCES products(id)
            )
        ''')
        
        # Comparison cache table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS comparison_cache (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                comparison_id TEXT UNIQUE,
                product_ids TEXT,
                comparison_data TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                expires_at TIMESTAMP
            )
        ''')
        
        conn.commit()
        conn.close()
        print(f"Database initialized at {self.db_path}")
    
    def add_product(self, url: str, title: str, platform: str, asin_sku: Optional[str] = None) -> int:
        """Add a product to database"""
        conn = self.get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute('''
                INSERT INTO products (url, title, platform, asin_sku)
                VALUES (?, ?, ?, ?)
            ''', (url, title, platform, asin_sku))
            conn.commit()
            product_id = cursor.lastrowid
            return product_id
        except sqlite3.IntegrityError:
            # Product already exists
            cursor.execute('SELECT id FROM products WHERE url = ?', (url,))
            result = cursor.fetchone()
            return result['id'] if result else None
        finally:
            conn.close()
    
    def add_reviews(self, product_id: int, reviews: List[Dict[str, Any]]) -> int:
        """Add multiple reviews for a product"""
        conn = self.get_connection()
        cursor = conn.cursor()
        count = 0
        try:
            for review in reviews:
                cursor.execute('''
                    INSERT INTO reviews 
                    (product_id, review_text, rating, reviewer_name, verified_purchase, helpful_votes, review_date, source)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                ''', (
                    product_id,
                    review.get('text', ''),
                    review.get('rating', 0),
                    review.get('reviewer_name', 'Unknown'),
                    review.get('verified_purchase', False),
                    review.get('helpful_votes', 0),
                    review.get('date', datetime.now()),
                    review.get('website', 'Unknown')
                ))
                count += 1
            conn.commit()
        finally:
            conn.close()
        return count
    
    def save_analysis(self, product_id: int, analysis_data: Dict[str, Any]) -> int:
        """Save analysis results"""
        conn = self.get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute('''
                INSERT INTO analyses
                (product_id, analysis_type, sentiment_score, sentiment_label, key_aspects, 
                 top_keywords, emotion_analysis, aspect_sentiments, summary, recommendations)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                product_id,
                analysis_data.get('analysis_type', 'general'),
                analysis_data.get('sentiment_score', 0),
                analysis_data.get('sentiment_label', 'neutral'),
                json.dumps(analysis_data.get('key_aspects', [])),
                json.dumps(analysis_data.get('top_keywords', [])),
                json.dumps(analysis_data.get('emotion_analysis', {})),
                json.dumps(analysis_data.get('aspect_sentiments', {})),
                analysis_data.get('summary', ''),
                json.dumps(analysis_data.get('recommendations', []))
            ))
            conn.commit()
            return cursor.lastrowid
        finally:
            conn.close()
    
    def get_product(self, product_id: int) -> Optional[Dict]:
        """Get product details"""
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM products WHERE id = ?', (product_id,))
        result = cursor.fetchone()
        conn.close()
        return dict(result) if result else None
    
    def get_product_reviews(self, product_id: int) -> List[Dict]:
        """Get all reviews for a product"""
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM reviews WHERE product_id = ? ORDER BY created_at DESC', (product_id,))
        results = cursor.fetchall()
        conn.close()
        return [dict(row) for row in results]
    
    def get_product_analysis(self, product_id: int) -> Optional[Dict]:
        """Get latest analysis for a product"""
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            SELECT * FROM analyses WHERE product_id = ? ORDER BY created_at DESC LIMIT 1
        ''', (product_id,))
        result = cursor.fetchone()
        conn.close()
        if result:
            data = dict(result)
            # Parse JSON fields
            for key in ['key_aspects', 'top_keywords', 'emotion_analysis', 'aspect_sentiments', 'recommendations']:
                if data.get(key):
                    try:
                        data[key] = json.loads(data[key])
                    except:
                        pass
            return data
        return None
    
    def save_trend(self, product_id: int, sentiment_stats: Dict[str, Any]):
        """Save sentiment trend data"""
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO analysis_trends
            (product_id, date_analyzed, avg_sentiment, review_count, positive_count, neutral_count, negative_count)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        ''', (
            product_id,
            datetime.now(),
            sentiment_stats.get('avg_sentiment', 0),
            sentiment_stats.get('review_count', 0),
            sentiment_stats.get('positive_count', 0),
            sentiment_stats.get('neutral_count', 0),
            sentiment_stats.get('negative_count', 0)
        ))
        conn.commit()
        conn.close()
    
    def get_trends(self, product_id: int, limit: int = 30) -> List[Dict]:
        """Get sentiment trends for a product"""
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            SELECT * FROM analysis_trends WHERE product_id = ? 
            ORDER BY date_analyzed DESC LIMIT ?
        ''', (product_id, limit))
        results = cursor.fetchall()
        conn.close()
        return [dict(row) for row in results]
