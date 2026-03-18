"""
东方财富股吧爬虫 - Kivy 移动端应用
"""
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.scrollview import ScrollView
from kivy.uix.gridlayout import GridLayout
from kivy.clock import Clock
from kivy.metrics import dp
import requests
import json


class QueryScreen(Screen):
    """查询页面"""
    
    def __init__(self, **kwargs):
        super(QueryScreen, self).__init__(**kwargs)
        
        # 主布局
        main_layout = BoxLayout(orientation='vertical', padding=dp(20), spacing=dp(10))
        
        # 标题
        title_label = Label(
            text='东方财富股吧爬虫',
            size_hint=(1, 0.15),
            font_size=dp(24),
            bold=True
        )
        main_layout.add_widget(title_label)
        
        # 输入框
        self.stock_input = TextInput(
            hint_text='输入股票代码（如 600875）',
            multiline=False,
            size_hint=(1, 0.1),
            font_size=dp(18),
            input_filter='int',
            max_length=6
        )
        main_layout.add_widget(self.stock_input)
        
        # 查询按钮
        self.query_btn = Button(
            text='查询',
            size_hint=(1, 0.1),
            font_size=dp(20)
        )
        self.query_btn.bind(on_press=self.query_stock)
        main_layout.add_widget(self.query_btn)
        
        # 状态标签
        self.status_label = Label(
            text='',
            size_hint=(1, 0.05),
            font_size=dp(14),
            color=(0.5, 0.5, 0.5, 1)
        )
        main_layout.add_widget(self.status_label)
        
        # 滚动区域
        scroll = ScrollView(size_hint=(1, 0.6))
        self.result_layout = GridLayout(
            cols=1,
            size_hint_y=None,
            padding=dp(10),
            spacing=dp(5)
        )
        self.result_layout.bind(minimum_height=self.result_layout.setter('height'))
        scroll.add_widget(self.result_layout)
        main_layout.add_widget(scroll)
        
        self.add_widget(main_layout)
    
    def query_stock(self, instance):
        """查询股票"""
        stock_code = self.stock_input.text.strip()
        
        if not stock_code:
            self.status_label.text = '请输入股票代码'
            self.status_label.color = (1, 0, 0, 1)
            return
        
        if len(stock_code) != 6:
            self.status_label.text = '股票代码必须是 6 位数字'
            self.status_label.color = (1, 0, 0, 1)
            return
        
        # 禁用按钮
        self.query_btn.disabled = True
        self.status_label.text = '正在查询...'
        self.status_label.color = (0, 0, 1, 1)
        
        # 异步查询
        Clock.schedule_once(lambda dt: self.do_query(stock_code), 0.1)
    
    def do_query(self, stock_code):
        """执行查询"""
        try:
            # 替换为实际的服务器地址
            server_url = 'http://192.168.1.100:5000'  # 需要修改为实际 IP
            
            response = requests.post(
                f'{server_url}/api/query',
                json={'stock_code': stock_code, 'max_pages': 10},
                timeout=300
            )
            
            data = response.json()
            
            if data.get('success'):
                self.display_result(data['data'])
                self.status_label.text = '查询成功'
                self.status_label.color = (0, 0.8, 0, 1)
            else:
                self.status_label.text = f"查询失败：{data.get('message', '未知错误')}"
                self.status_label.color = (1, 0, 0, 1)
                
        except requests.exceptions.ConnectionError:
            self.status_label.text = '无法连接到服务器，请检查网络'
            self.status_label.color = (1, 0, 0, 1)
        except requests.exceptions.Timeout:
            self.status_label.text = '请求超时，请稍后重试'
            self.status_label.color = (1, 0.5, 0, 1)
        except Exception as e:
            self.status_label.text = f'错误：{str(e)}'
            self.status_label.color = (1, 0, 0, 1)
        finally:
            self.query_btn.disabled = False
    
    def display_result(self, result):
        """显示结果"""
        # 清空之前的结果
        self.result_layout.clear_widgets()
        
        # 基本信息
        basic_info = [
            f"股票代码：{result.get('stock_code', 'N/A')}",
            f"总帖子数：{result.get('total_posts', 0)}",
            f"一周内发帖：{result.get('posts_in_week', 0)}",
            f"爬取页数：{result.get('pages_crawled', 0)}",
            f"爬取时间：{result.get('crawl_time', 'N/A')}"
        ]
        
        for info in basic_info:
            label = Label(
                text=info,
                size_hint_y=None,
                height=dp(40),
                font_size=dp(16),
                halign='left',
                text_size=(self.result_layout.width - dp(20), None)
            )
            self.result_layout.add_widget(label)
        
        # 分隔线
        separator = Label(
            text='-' * 50,
            size_hint_y=None,
            height=dp(30),
            font_size=dp(14)
        )
        self.result_layout.add_widget(separator)
        
        # 每日统计
        daily_stats = result.get('daily_stats', {})
        if daily_stats:
            date_label = Label(
                text='每日发帖统计:',
                size_hint_y=None,
                height=dp(40),
                font_size=dp(18),
                bold=True,
                halign='left'
            )
            self.result_layout.add_widget(date_label)
            
            # 按日期排序
            sorted_dates = sorted(daily_stats.keys(), reverse=True)
            
            for date in sorted_dates:
                count = daily_stats[date]
                stat_text = f"{date}: {count} 帖"
                label = Label(
                    text=stat_text,
                    size_hint_y=None,
                    height=dp(35),
                    font_size=dp(16),
                    halign='left',
                    text_size=(self.result_layout.width - dp(20), None)
                )
                self.result_layout.add_widget(label)


class StockGubaApp(App):
    """主应用"""
    
    def build(self):
        self.title = '东方财富股吧爬虫'
        
        # 屏幕管理器
        sm = ScreenManager()
        sm.add_widget(QueryScreen(name='query'))
        
        return sm


if __name__ == '__main__':
    StockGubaApp().run()
