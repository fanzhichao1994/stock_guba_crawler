from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
from crawler import GubaCrawler
import re

app = Flask(__name__)
CORS(app)

crawler = GubaCrawler()


@app.route('/')
def index():
    """渲染首页"""
    return render_template('index.html')


@app.route('/api/query', methods=['POST'])
def query_stock():
    """
    查询股票发帖统计
    
    Request JSON:
        {
            "stock_code": "600875"
        }
    
    Response JSON:
        {
            "success": true,
            "data": {
                "stock_code": "600875",
                "total_posts": 100,
                "posts_in_week": 50,
                "daily_stats": {
                    "2024-03-14": 10,
                    "2024-03-13": 15
                },
                "crawl_time": "2024-03-14 15:30:00"
            },
            "message": "查询成功"
        }
    """
    try:
        data = request.get_json()
        stock_code = data.get('stock_code', '').strip()
        
        if not stock_code:
            return jsonify({
                'success': False,
                'message': '请输入股票代码'
            }), 400
        
        if not re.match(r'^\d{6}$', stock_code):
            return jsonify({
                'success': False,
                'message': '股票代码格式不正确，请输入 6 位数字'
            }), 400
        
        result = crawler.fetch_stock_guba(stock_code)
        
        return jsonify({
            'success': True,
            'data': result,
            'message': '查询成功'
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'message': f'查询失败：{str(e)}'
        }), 500


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
