"""
移动端专用的 Flask API 服务
支持局域网访问，提供 RESTful API 接口
"""
from flask import Flask, request, jsonify
from flask_cors import CORS
from crawler_enhanced import get_crawler_enhanced
import re
import threading
import socket
import json

app = Flask(__name__)
CORS(app)  # 允许跨域请求

# 获取爬虫实例
crawler = get_crawler_enhanced()

# 查询锁
query_lock = threading.Lock()


def get_local_ip():
    """获取本机局域网 IP"""
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        # 不需要真实连接，只需要获取路由信息
        s.connect(('10.255.255.255', 1))
        ip = s.getsockname()[0]
    except Exception:
        ip = '127.0.0.1'
    finally:
        s.close()
    return ip


@app.route('/')
def index():
    """API 首页"""
    return jsonify({
        'name': '东方财富股吧爬虫 API',
        'version': '1.0.0',
        'endpoints': {
            'query': '/api/query (POST)',
            'status': '/api/status (GET)'
        }
    })


@app.route('/api/query', methods=['POST'])
def query_stock():
    """
    查询股票发帖统计
    
    Request JSON:
        {
            "stock_code": "600875",
            "max_pages": 10
        }
    
    Response JSON:
        {
            "success": true,
            "data": {
                "stock_code": "600875",
                "total_posts": 500,
                "posts_in_week": 240,
                "daily_stats": {"2024-03-15": 80, ...},
                "crawl_time": "2024-03-15 10:30:00",
                "pages_crawled": 5,
                "request_count": 5
            },
            "message": "查询成功"
        }
    """
    try:
        # 检查是否正在查询
        if not query_lock.acquire(blocking=False):
            return jsonify({
                'success': False,
                'message': '已有查询正在进行，请稍后再试'
            }), 409
        
        data = request.get_json()
        stock_code = data.get('stock_code', '').strip()
        max_pages = data.get('max_pages', 10)
        
        # 验证股票代码
        if not stock_code:
            query_lock.release()
            return jsonify({
                'success': False,
                'message': '请输入股票代码'
            }), 400
        
        if not re.match(r'^\d{6}$', stock_code):
            query_lock.release()
            return jsonify({
                'success': False,
                'message': '股票代码必须是 6 位数字'
            }), 400
        
        # 执行爬取
        print(f"\n收到移动端查询请求：{stock_code}")
        result = crawler.fetch_stock_guba(stock_code, max_pages=max_pages)
        
        query_lock.release()
        
        return jsonify({
            'success': True,
            'data': result,
            'message': '查询成功'
        })
        
    except Exception as e:
        query_lock.release()
        print(f"查询出错：{e}")
        return jsonify({
            'success': False,
            'message': f'查询失败：{str(e)}'
        }), 500


@app.route('/api/status', methods=['GET'])
def get_status():
    """获取爬虫状态"""
    try:
        is_busy = not query_lock.acquire(blocking=False)
        if not is_busy:
            query_lock.release()
        
        return jsonify({
            'success': True,
            'data': {
                'is_crawling': is_busy,
                'query_count': crawler.query_count,
                'last_query_time': crawler.last_query_time
            }
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'message': f'获取状态失败：{str(e)}'
        }), 500


@app.route('/api/config', methods=['POST'])
def config_crawler():
    """
    配置爬虫参数
    
    Request JSON:
        {
            "min_delay_between_queries": 120,
            "max_pages": 20
        }
    """
    try:
        data = request.get_json()
        
        if 'min_delay_between_queries' in data:
            crawler.min_delay_between_queries = data['min_delay_between_queries']
        
        return jsonify({
            'success': True,
            'message': '配置已更新'
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'message': f'配置失败：{str(e)}'
        }), 500


if __name__ == '__main__':
    # 获取局域网 IP
    local_ip = get_local_ip()
    
    print("=" * 60)
    print("东方财富股吧爬虫 - 移动端 API 服务")
    print("=" * 60)
    print(f"服务启动成功！")
    print(f"本机 IP: {local_ip}")
    print(f"访问地址：http://{local_ip}:5000")
    print(f"API 地址：http://{local_ip}:5000/api/query")
    print("=" * 60)
    print("\n请在 Kivy 应用中修改 server_url 为上述地址")
    print("\n启动服务...")
    print("=" * 60)
    
    # 启动服务（0.0.0.0 表示允许局域网访问）
    app.run(host='0.0.0.0', port=5000, debug=False)
