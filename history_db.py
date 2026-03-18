"""
历史记录管理模块
使用 SQLite 数据库存储查询历史
"""
import sqlite3
import json
from datetime import datetime
from typing import List, Dict, Optional
import os

# 数据库文件路径
DB_PATH = os.path.join(os.path.dirname(__file__), 'history.db')


def get_db_connection():
    """获取数据库连接"""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    """初始化数据库"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # 创建历史记录表
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS query_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            stock_code TEXT NOT NULL,
            stock_name TEXT,
            query_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            total_posts INTEGER,
            posts_in_week INTEGER,
            pages_crawled INTEGER,
            daily_stats TEXT,
            crawl_time TEXT,
            UNIQUE(stock_code, query_time)
        )
    ''')
    
    # 创建索引
    cursor.execute('CREATE INDEX IF NOT EXISTS idx_stock_code ON query_history(stock_code)')
    cursor.execute('CREATE INDEX IF NOT EXISTS idx_query_time ON query_history(query_time DESC)')
    
    conn.commit()
    conn.close()
    print("✓ 数据库初始化完成")


def save_query_history(stock_code: str, result: Dict, stock_name: str = None):
    """
    保存查询历史
    
    Args:
        stock_code: 股票代码
        result: 爬取结果字典
        stock_name: 股票名称
    """
    conn = get_db_connection()
    cursor = conn.cursor()
    
    try:
        cursor.execute('''
            INSERT OR REPLACE INTO query_history 
            (stock_code, stock_name, total_posts, posts_in_week, pages_crawled, 
             daily_stats, crawl_time, query_time)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        ''', (
            stock_code,
            stock_name,
            result.get('total_posts', 0),
            result.get('posts_in_week', 0),
            result.get('pages_crawled', 0),
            json.dumps(result.get('daily_stats', {}), ensure_ascii=False),
            result.get('crawl_time', ''),
            datetime.now()
        ))
        
        conn.commit()
        print(f"✓ 已保存历史记录：{stock_code}")
        
    except Exception as e:
        print(f"✗ 保存历史记录失败：{e}")
    finally:
        conn.close()


def get_history_list(limit: int = 20) -> List[Dict]:
    """
    获取历史记录列表
    
    Args:
        limit: 返回记录数量
        
    Returns:
        历史记录列表
    """
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute('''
        SELECT id, stock_code, stock_name, query_time, 
               total_posts, posts_in_week, pages_crawled
        FROM query_history
        ORDER BY query_time DESC
        LIMIT ?
    ''', (limit,))
    
    rows = cursor.fetchall()
    conn.close()
    
    return [dict(row) for row in rows]


def get_history_detail(history_id: int) -> Optional[Dict]:
    """
    获取历史记录详情
    
    Args:
        history_id: 历史记录 ID
        
    Returns:
        历史记录详情
    """
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute('''
        SELECT * FROM query_history
        WHERE id = ?
    ''', (history_id,))
    
    row = cursor.fetchone()
    conn.close()
    
    if row:
        result = dict(row)
        # 解析 daily_stats JSON
        if result.get('daily_stats'):
            result['daily_stats'] = json.loads(result['daily_stats'])
        return result
    return None


def get_stock_history(stock_code: str, limit: int = 10) -> List[Dict]:
    """
    获取某只股票的历史记录
    
    Args:
        stock_code: 股票代码
        limit: 返回记录数量
        
    Returns:
        该股票的历史记录列表
    """
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute('''
        SELECT id, stock_code, stock_name, query_time, 
               total_posts, posts_in_week, pages_crawled
        FROM query_history
        WHERE stock_code = ?
        ORDER BY query_time DESC
        LIMIT ?
    ''', (stock_code, limit))
    
    rows = cursor.fetchall()
    conn.close()
    
    return [dict(row) for row in rows]


def delete_history(history_id: int) -> bool:
    """
    删除单条历史记录
    
    Args:
        history_id: 历史记录 ID
        
    Returns:
        是否删除成功
    """
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute('DELETE FROM query_history WHERE id = ?', (history_id,))
    
    affected = cursor.rowcount
    conn.commit()
    conn.close()
    
    return affected > 0


def clear_all_history() -> bool:
    """
    清空所有历史记录
    
    Returns:
        是否清空成功
    """
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute('DELETE FROM query_history')
    
    affected = cursor.rowcount
    conn.commit()
    conn.close()
    
    return affected > 0


def get_recent_stocks(limit: int = 10) -> List[Dict]:
    """
    获取最近查询的股票（去重）
    
    Args:
        limit: 返回数量
        
    Returns:
        股票列表
    """
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute('''
        SELECT stock_code, stock_name, MAX(query_time) as last_query_time,
               COUNT(*) as query_count
        FROM query_history
        GROUP BY stock_code
        ORDER BY last_query_time DESC
        LIMIT ?
    ''', (limit,))
    
    rows = cursor.fetchall()
    conn.close()
    
    return [dict(row) for row in rows]


# 初始化数据库
init_db()
