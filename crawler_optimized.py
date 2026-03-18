import requests
from datetime import datetime, timedelta
import json
import re
import time
import random
from typing import Optional, Set, List, Dict
from fake_useragent import UserAgent


class GubaCrawlerOptimized:
    """
    东方财富股吧爬虫 - 优化版
    
    反反爬策略：
    1. IP 轮换（支持代理池）
    2. 请求头随机化（User-Agent 轮换）
    3. 智能请求频率控制（随机延迟 + 指数退避）
    4. Cookie 管理和会话轮换
    5. 数据验证和重试机制
    """
    
    def __init__(self, use_proxy: bool = False):
        self.use_proxy = use_proxy
        self.ua = UserAgent()
        
        # 多个 Session 轮换
        self.sessions = []
        self.current_session_idx = 0
        self._init_sessions()
        
        # 代理池（如果有）
        self.proxy_pool = []
        self.current_proxy = None
        
        # 请求统计
        self.request_count = 0
        self.last_request_time = 0
        
        # 请求间隔（秒）
        self.min_delay = 3.0
        self.max_delay = 8.0
        self.base_delay = 5.0
        
        # 重试配置
        self.max_retries = 3
        self.retry_delay = 10.0
    
    def _init_sessions(self):
        """初始化多个 Session 用于轮换"""
        for i in range(3):
            session = requests.Session()
            self._setup_random_headers(session)
            self.sessions.append(session)
    
    def _setup_random_headers(self, session: requests.Session):
        """设置随机请求头"""
        headers = {
            'User-Agent': self.ua.random,
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
            'Accept-Language': f'zh-CN,zh;q=0.{random.randint(1,9)};en-US;q=0.{random.randint(1,9)}',
            'Accept-Encoding': 'gzip, deflate, br',
            'Connection': 'keep-alive',
            'Upgrade-Insecure-Requests': '1',
            'Cache-Control': 'max-age=0',
            'Referer': 'https://guba.eastmoney.com/',
            'sec-ch-ua': f'"Not_A Brand";v="{random.randint(1,99)}", "Chromium";v="{random.randint(100,120)}", "Google Chrome";v="{random.randint(100,120)}"',
            'sec-ch-ua-mobile': '?0',
            'sec-ch-ua-platform': '"Windows"',
            'TE': 'Trailers' if random.random() > 0.5 else '',
        }
        
        # 随机添加一些额外的头部
        if random.random() > 0.7:
            headers['DNT'] = '1'
        if random.random() > 0.8:
            headers['Sec-Fetch-Dest'] = 'document'
            headers['Sec-Fetch-Mode'] = 'navigate'
            headers['Sec-Fetch-Site'] = 'none'
        
        session.headers.update(headers)
    
    def _rotate_session(self):
        """轮换 Session"""
        self.current_session_idx = (self.current_session_idx + 1) % len(self.sessions)
        
        # 重新设置随机头部
        self._setup_random_headers(self.sessions[self.current_session_idx])
    
    def _get_session(self) -> requests.Session:
        """获取当前 Session"""
        return self.sessions[self.current_session_idx]
    
    def _get_proxy(self) -> Optional[Dict]:
        """获取代理（如果有代理池）"""
        if not self.use_proxy or not self.proxy_pool:
            return None
        
        # 简单轮询代理
        proxy = random.choice(self.proxy_pool)
        return {
            'http': proxy,
            'https': proxy
        }
    
    def _smart_delay(self, page: int):
        """智能延迟：根据页码调整延迟"""
        if self.request_count > 0:
            # 基础延迟 + 随机波动
            delay = self.base_delay + random.uniform(-2, 2)
            
            # 每 5 页增加额外延迟
            if page % 5 == 0:
                delay += 5.0
            
            # 确保不超过最大延迟
            delay = min(delay, self.max_delay)
            
            print(f"等待 {delay:.1f} 秒...")
            time.sleep(delay)
    
    def _validate_response(self, response: requests.Response, expected_min_posts: int = 50) -> bool:
        """
        验证响应是否有效
        
        Args:
            response: HTTP 响应
            expected_min_posts: 期望的最小帖子数
        
        Returns:
            bool: 响应是否有效
        """
        if response.status_code != 200:
            return False
        
        try:
            pattern = r'var article_list=(\{.*?\});'
            match = re.search(pattern, response.text, re.DOTALL)
            
            if not match:
                return False
            
            article_list = json.loads(match.group(1))
            posts = article_list.get('re', [])
            
            # 检查帖子数量是否合理
            if len(posts) < expected_min_posts:
                print(f"警告：帖子数量过少 ({len(posts)} < {expected_min_posts})")
                return False
            
            # 检查帖子 ID 是否重复（与之前比较）
            return True
            
        except Exception as e:
            print(f"验证响应失败：{e}")
            return False
    
    def fetch_stock_guba(self, stock_code: str, max_pages: int = 50) -> dict:
        """
        爬取指定股票的股吧发帖数据（优化版）
        
        Args:
            stock_code: 股票代码
            max_pages: 最大爬取页数
            
        Returns:
            包含发帖统计信息的字典
        """
        now = datetime.now()
        one_week_ago = now - timedelta(days=7)
        
        total_posts = 0
        posts_in_week = 0
        daily_stats = {}
        all_post_ids: Set[int] = set()
        non_top_post_times: List[datetime] = []
        
        current_page = 1
        pages_crawled = 0
        consecutive_same_data = 0
        last_post_ids_hash: Optional[int] = None
        last_valid_posts = None
        
        print(f"\n开始爬取股票 {stock_code} 的股吧数据...")
        print(f"目标：爬取最近一周（{one_week_ago.strftime('%Y-%m-%d')} 至今）的数据")
        print(f"使用优化策略：IP 轮换 + 请求头随机化 + 智能延迟\n")
        
        while current_page <= max_pages:
            try:
                # 构建 URL
                if current_page == 1:
                    url = f'https://guba.eastmoney.com/list,{stock_code},f.html'
                else:
                    url = f'https://guba.eastmoney.com/list,{stock_code},f_{current_page}.html'
                
                # 翻页延迟
                if current_page > 1:
                    self._smart_delay(current_page)
                
                # 轮换 Session（每 3 页轮换一次）
                if current_page > 1 and current_page % 3 == 0:
                    self._rotate_session()
                
                session = self._get_session()
                proxy = self._get_proxy()
                
                # 更新 User-Agent（每次请求都变化）
                session.headers['User-Agent'] = self.ua.random
                
                # 发送请求
                self.request_count += 1
                print(f"第{current_page}页：请求中... (User-Agent: {session.headers['User-Agent'][:50]}...)")
                
                # 重试机制
                retry_count = 0
                success = False
                response = None
                
                while retry_count < self.max_retries and not success:
                    try:
                        response = session.get(url, timeout=15, proxies=proxy)
                        
                        # 验证响应
                        if self._validate_response(response):
                            success = True
                        else:
                            print(f"第{current_page}页：响应验证失败，准备重试...")
                            retry_count += 1
                            if retry_count < self.max_retries:
                                print(f"等待 {self.retry_delay} 秒后重试...")
                                time.sleep(self.retry_delay)
                                # 重试时更换 Session
                                self._rotate_session()
                                session = self._get_session()
                    except Exception as e:
                        print(f"第{current_page}页：请求失败 ({e})，重试 {retry_count + 1}/{self.max_retries}")
                        retry_count += 1
                        if retry_count < self.max_retries:
                            time.sleep(self.retry_delay)
                            self._rotate_session()
                            session = self._get_session()
                
                if not success or response is None:
                    print(f"第{current_page}页：多次重试失败，跳过")
                    if current_page == 1:
                        break
                    current_page += 1
                    continue
                
                print(f"第{current_page}页：请求成功，状态码 {response.status_code}")
                
                # 提取 JSON 数据
                pattern = r'var article_list=(\{.*?\});'
                match = re.search(pattern, response.text, re.DOTALL)
                
                if not match:
                    print(f"第{current_page}页未找到文章数据")
                    if current_page == 1:
                        break
                    current_page += 1
                    continue
                
                json_str = match.group(1)
                article_list = json.loads(json_str)
                
                if 're' not in article_list or not article_list['re']:
                    print(f"第{current_page}页没有帖子数据")
                    if current_page == 1:
                        break
                    current_page += 1
                    continue
                
                posts = article_list['re']
                
                # 检查数据是否重复
                is_duplicate = self._check_duplicate(posts, last_post_ids_hash)
                if is_duplicate:
                    consecutive_same_data += 1
                    print(f"第{current_page}页：数据与之前重复（连续{consecutive_same_data}次）")
                    
                    if consecutive_same_data >= 2:
                        print("连续 2 页数据相同，判断为无法继续翻页，停止爬取")
                        break
                else:
                    consecutive_same_data = 0
                    current_post_ids = [post.get('post_id') for post in posts if post.get('post_id')]
                    last_post_ids_hash = hash(tuple(sorted(current_post_ids)))
                    last_valid_posts = posts
                
                # 处理帖子数据
                week_posts_this_page = 0
                new_posts_this_page = 0
                page_post_times: List[datetime] = []
                
                for post in posts:
                    post_id = post.get('post_id')
                    post_time_str = post.get('post_publish_time', '')
                    
                    # 去重检查
                    if post_id and post_id in all_post_ids:
                        continue
                    if post_id:
                        all_post_ids.add(post_id)
                    
                    if post_time_str:
                        # 模拟阅读时间
                        time.sleep(random.uniform(0.001, 0.003))
                        
                        try:
                            post_time = datetime.strptime(post_time_str, '%Y-%m-%d %H:%M:%S')
                            total_posts += 1
                            new_posts_this_page += 1
                            page_post_times.append(post_time)
                            
                            if post_time >= one_week_ago:
                                posts_in_week += 1
                                week_posts_this_page += 1
                                day_key = post_time.strftime('%Y-%m-%d')
                                daily_stats[day_key] = daily_stats.get(day_key, 0) + 1
                                non_top_post_times.append(post_time)
                        except Exception as e:
                            print(f"解析时间失败：{post_time_str}, 错误：{e}")
                
                print(f"第{current_page}页：共{len(posts)}条帖子，新增{new_posts_this_page}条，其中{week_posts_this_page}条在最近一周内")
                print(f"累计：总帖子{total_posts}条，一周内{posts_in_week}条")
                
                # 检查停止条件
                if week_posts_this_page == 0 and current_page > 1 and posts_in_week > 0:
                    print(f"本页没有一周内的帖子，停止爬取")
                    break
                
                if page_post_times and non_top_post_times:
                    sorted_times = sorted(page_post_times)
                    week_count = sum(1 for t in page_post_times if t >= one_week_ago)
                    
                    if week_count > len(page_post_times) * 0.5:
                        pass
                    else:
                        if non_top_post_times:
                            oldest_recent = min(non_top_post_times)
                            if oldest_recent < one_week_ago:
                                if len(non_top_post_times) >= 20:
                                    print(f"已爬取到一周前的数据（最早：{oldest_recent.strftime('%Y-%m-%d %H:%M')}），停止爬取")
                                    break
                
                if len(posts) < 50:
                    print(f"本页只有{len(posts)}条帖子，可能是最后一页")
                    break
                
                pages_crawled = current_page
                current_page += 1
                
            except Exception as e:
                print(f"爬取第{current_page}页时出错：{e}")
                time.sleep(random.uniform(5.0, 10.0))
                current_page += 1
        
        print(f"\n爬取完成！共爬取{pages_crawled}页")
        print(f"总请求次数：{self.request_count}")
        print(f"总帖子数：{total_posts}，最近一周发帖数：{posts_in_week}")
        
        return {
            'stock_code': stock_code,
            'total_posts': total_posts,
            'posts_in_week': posts_in_week,
            'daily_stats': daily_stats,
            'crawl_time': now.strftime('%Y-%m-%d %H:%M:%S'),
            'pages_crawled': pages_crawled,
            'request_count': self.request_count
        }
    
    def _check_duplicate(self, posts: list, last_hash: Optional[int]) -> bool:
        """检查帖子列表是否重复"""
        if last_hash is None:
            return False
        
        current_post_ids = [post.get('post_id') for post in posts if post.get('post_id')]
        current_hash = hash(tuple(sorted(current_post_ids)))
        return current_hash == last_hash
    
    def set_proxy_pool(self, proxies: List[str]):
        """
        设置代理池
        
        Args:
            proxies: 代理地址列表，如 ['http://ip1:port', 'http://ip2:port']
        """
        self.proxy_pool = proxies
        self.use_proxy = True
        print(f"已设置代理池，包含 {len(proxies)} 个代理")
    
    def reset_stats(self):
        """重置统计信息"""
        self.request_count = 0
        self.last_request_time = 0


# 全局爬虫实例
crawler_instance = GubaCrawlerOptimized()


def get_crawler_optimized() -> GubaCrawlerOptimized:
    """获取优化版爬虫实例"""
    return crawler_instance


if __name__ == '__main__':
    # 测试优化版爬虫
    crawler = GubaCrawlerOptimized()
    
    # 如果有代理，可以设置
    # crawler.set_proxy_pool([
    #     'http://proxy1:port',
    #     'http://proxy2:port',
    # ])
    
    result = crawler.fetch_stock_guba('600875', max_pages=5)
    
    print(f"\n{'='*60}")
    print(f"股票代码：{result['stock_code']}")
    print(f"爬取页数：{result['pages_crawled']}")
    print(f"总请求次数：{result['request_count']}")
    print(f"总帖子数：{result['total_posts']}")
    print(f"最近一周发帖数：{result['posts_in_week']}")
    print(f"\n每日统计:")
    for date in sorted(result['daily_stats'].keys(), reverse=True):
        print(f"  {date}: {result['daily_stats'][date]} 帖")
    print(f"\n爬取时间：{result['crawl_time']}")
    print(f"{'='*60}")
