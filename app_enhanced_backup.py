from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
from crawler_enhanced import get_crawler_enhanced, GubaCrawlerEnhanced
import re
import threading
import time

app = Flask(__name__)
CORS(app)

# 获取增强版爬虫实例
crawler = get_crawler_enhanced()

# 查询锁（防止并发查询）
query_lock = threading.Lock()


@app.route('/')
def index():
    """渲染首页"""
    return render_template('index_enhanced.html')


@app.route('/api/query', methods=['POST'])
def query_stock():
    """
    查询股票发帖统计（增强版 - 每次查询更换 IP）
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
                'message': '股票代码格式不正确，请输入 6 位数字'
            }), 400
        
        max_pages = data.get('max_pages', 20)
        
        # 执行爬取（增强版会自动更换 IP）
        print(f"\n开始查询股票 {stock_code}...")
        result = crawler.fetch_stock_guba(stock_code, max_pages=max_pages)
        
        query_lock.release()
        
        return jsonify({
            'success': True,
            'data': result,
            'message': '查询成功（已更换 IP）'
        })
        
    except Exception as e:
        query_lock.release()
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
                'proxy_used': crawler.current_proxy is not None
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
            "min_delay_between_queries": 60,
            "base_delay": 8.0,
            "max_delay": 15.0,
            "manual_proxies": ["http://ip1:port", "http://ip2:port"]
        }
    """
    try:
        data = request.get_json()
        
        if 'min_delay_between_queries' in data:
            crawler.min_delay_between_queries = data['min_delay_between_queries']
        
        if 'base_delay' in data:
            crawler.base_delay = data['base_delay']
        
        if 'max_delay' in data:
            crawler.max_delay = data['max_delay']
        
        if 'manual_proxies' in data:
            crawler.set_manual_proxies(data['manual_proxies'])
        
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
    app.run(debug=True, host='0.0.0.0', port=5000)
