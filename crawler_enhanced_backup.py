import requests
from datetime import datetime, timedelta
import json
import re
import time
import random
from typing import Optional, Set, List, Dict
from fake_useragent import UserAgent
import httpx


class GubaCrawlerEnhanced:
    """
    东方财富股吧爬虫 - 增强版
    
    专门解决多次查询后数据错乱问题：
    1. 每次查询强制更换 IP（代理池轮换）
    2. 完全重置 Session 和 Cookie
    3. 查询间隔强制等待
    4. 自动获取免费代理 IP
    5. 更激进的防反爬策略
    """
    
    def __init__(self):
        self.ua = UserAgent()
        
        # 代理池
        self.proxy_pool = []
        self.current_proxy = None
        self.proxy_last_update = 0
        self.proxy_update_interval = 300  # 5 分钟更新一次
        
        # 请求统计
        self.request_count = 0
        self.query_count = 0
        self.last_query_time = 0
        
        # 请求间隔配置
        self.min_delay_between_queries = 120  # 两次查询之间最少等待 120 秒（2 分钟）
        self.base_delay = 8.0  # 翻页基础延迟
        self.max_delay = 15.0  # 最大延迟
        
        # 重试配置
        self.max_retries = 5
        self.retry_delay = 15.0
        
        # 数据验证
        self.last_post_ids_hash = None
        self.consecutive_failures = 0
    
    def _get_free_proxies(self, count: int = 10) -> List[str]:
        """
        从免费 API 获取代理 IP
        
        使用多个免费代理源：
        - 站代代理
        - 快代理
        - 代理云
        """
        proxy_sources = [
            'http://demo.spiderpy.cn/get/',
            # 可以添加更多免费代理源
        ]
        
        proxies = []
        
        for source_url in proxy_sources:
            try:
                response = requests.get(source_url, timeout=5)
                data = response.json()
                if data.get('proxy'):
                    proxy = data['proxy']
                    proxies.append(f'http://{proxy}')
            except:
                continue
        
        # 如果免费代理获取失败，使用备用列表
        if not proxies:
            # 这里可以手动添加一些已知的免费代理
            backup_proxies = [
                # 示例：'http://123.123.123.123:8080',
            ]
            proxies = backup_proxies
        
        return proxies[:count]
    
    def _update_proxy_pool(self, force: bool = False):
        """更新代理池"""
        current_time = time.time()
        
        # 检查是否需要更新
        if not force and (current_time - self.proxy_last_update < self.proxy_update_interval):
            if self.proxy_pool:
                return
        
        print("正在获取新的代理 IP...")
        new_proxies = self._get_free_proxies(10)
        
        if new_proxies:
            self.proxy_pool = new_proxies
            self.proxy_last_update = current_time
            print(f"已更新代理池，共 {len(self.proxy_pool)} 个代理")
        else:
            print("警告：无法获取代理 IP，将使用直连方式")
    
    def _get_new_proxy(self) -> Optional[Dict]:
        """获取新的代理 IP（每次查询强制更换）"""
        # 每次都强制更新代理池
        self._update_proxy_pool(force=True)
        
        if not self.proxy_pool:
            print("警告：无法获取代理 IP，将使用直连方式（可能被限制）")
            return None
        
        # 随机选择一个代理（确保与上次不同）
        available_proxies = [p for p in self.proxy_pool if p != self.current_proxy]
        
        if available_proxies:
            self.current_proxy = random.choice(available_proxies)
        else:
            # 如果只有一个代理，也使用它
            self.current_proxy = random.choice(self.proxy_pool)
        
        print(f"✓ 使用代理 IP: {self.current_proxy}")
        
        return {
            'http': self.current_proxy,
            'https': self.current_proxy
        }
    
    def _create_fresh_session(self) -> requests.Session:
        """
        创建全新的 Session（完全重置）
        
        每次查询都使用新的 Session，避免 Cookie 追踪
        """
        session = requests.Session()
        
        # 完全随机的请求头
        headers = {
            'User-Agent': self.ua.random,
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
            'Accept-Language': f'zh-CN,zh;q=0.{random.randint(1,9)};en-US;q=0.{random.randint(1,9)};en;q=0.{random.randint(1,9)}',
            'Accept-Encoding': 'gzip, deflate, br',
            'Connection': 'keep-alive',
            'Upgrade-Insecure-Requests': '1',
            'Cache-Control': 'no-cache',  # 不使用缓存
            'Pragma': 'no-cache',
            'Referer': 'https://guba.eastmoney.com/',
            'sec-ch-ua': f'"Not_A Brand";v="{random.randint(1,99)}", "Chromium";v="{random.randint(100,120)}", "Google Chrome";v="{random.randint(100,120)}"',
            'sec-ch-ua-mobile': '?0',
            'sec-ch-ua-platform': '"Windows"',
            'TE': 'Trailers' if random.random() > 0.5 else '',
        }
        
        # 随机添加额外头部 - 增强版
        if random.random() > 0.7:
            headers['DNT'] = '1'
        if random.random() > 0.8:
            headers['Sec-Fetch-Dest'] = 'document'
            headers['Sec-Fetch-Mode'] = 'navigate'
            headers['Sec-Fetch-Site'] = 'none'
            headers['Sec-Fetch-User'] = '?1'
        
        # 新增：更多随机头部以增强防反爬
        if random.random() > 0.6:
            headers['Origin'] = 'https://guba.eastmoney.com'
        if random.random() > 0.5:
            headers['Content-Type'] = 'application/x-www-form-urlencoded'
        if random.random() > 0.9:
            headers['X-Requested-With'] = 'XMLHttpRequest'
        
        # 随机化 Connection 值
        if random.random() > 0.8:
            headers['Connection'] = 'close'
        
        # 随机添加 Priority 头部
        if random.random() > 0.7:
            headers['Priority'] = random.choice(['u=0, i', 'u=1, i', 'u=2, i'])
        
        session.headers.update(headers)
        
        # 不保存 Cookie（每次都是新的）
        session.cookies.clear()
        
        return session
    
    def _enforce_query_interval(self):
        """强制查询间隔等待"""
        if self.last_query_time > 0:
            elapsed = time.time() - self.last_query_time
            if elapsed < self.min_delay_between_queries:
                wait_time = self.min_delay_between_queries - elapsed
                print(f"为避免 IP 封禁，等待 {wait_time:.0f} 秒...")
                time.sleep(wait_time)
        
        self.last_query_time = time.time()
        self.query_count += 1
    
    def _smart_delay(self, page: int):
        """智能延迟（更激进）"""
        if self.request_count > 0:
            # 基础延迟 + 更大范围的随机波动
            delay = self.base_delay + random.uniform(-3, 5)
            
            # 每 3 页增加额外延迟
            if page % 3 == 0:
                delay += 10.0
            
            # 第 1 页后额外等待
            if page == 2:
                delay += 15.0  # 第 1 页爬完后多等一会
            
            delay = min(delay, self.max_delay)
            print(f"等待 {delay:.1f} 秒...")
            time.sleep(delay)
    
    def _validate_data_integrity(self, posts: List[Dict], page: int) -> bool:
        """
        验证数据完整性（检测数据是否错乱）
        
        检查项：
        1. 帖子 ID 是否重复
        2. 帖子时间是否合理
        3. 帖子数量是否正常
        """
        if not posts or len(posts) < 20:
            return False
        
        # 检查帖子 ID 重复
        current_post_ids = [post.get('post_id') for post in posts if post.get('post_id')]
        current_hash = hash(tuple(sorted(current_post_ids)))
        
        if self.last_post_ids_hash == current_hash:
            print(f"第{page}页：检测到数据重复（与上一页相同）")
            return False
        
        self.last_post_ids_hash = current_hash
        
        # 检查时间分布
        now = datetime.now()
        one_month_ago = now - timedelta(days=30)
        
        recent_count = 0
        for post in posts:
            post_time_str = post.get('post_publish_time', '')
            if post_time_str:
                try:
                    post_time = datetime.strptime(post_time_str, '%Y-%m-%d %H:%M:%S')
                    if post_time > one_month_ago:
                        recent_count += 1
                except:
                    pass
        
        # 如果最近一个月的帖子太少，说明数据可能有问题
        if recent_count < len(posts) * 0.5:
            print(f"第{page}页：警告，时间分布异常（{recent_count}/{len(posts)}）")
            return False
        
        return True
    
    def fetch_stock_guba(self, stock_code: str, max_pages: int = 20) -> dict:
        """
        爬取指定股票的股吧发帖数据（增强版）
        
        关键改进：
        1. 每次查询前强制更换 IP
        2. 完全重置 Session
        3. 强制查询间隔
        4. 更严格的数据验证
        """
        # 强制查询间隔
        self._enforce_query_interval()
        
        # 获取新代理（每次查询强制更换 IP）
        proxy = self._get_new_proxy()
        
        # 创建全新 Session（完全重置）
        session = self._create_fresh_session()
        
        # 完全重置爬虫状态
        self.request_count = 0
        self.consecutive_failures = 0
        
        # 重置 Cookie（防止被追踪）
        session.cookies.clear()
        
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
        
        print(f"\n{'='*60}")
        print(f"开始爬取股票 {stock_code} 的股吧数据（增强版）")
        print(f"目标：爬取最近一周（{one_week_ago.strftime('%Y-%m-%d')} 至今）的数据")
        print(f"使用策略：每次查询更换 IP + 完全重置 Session + 强制间隔")
        if proxy:
            print(f"使用代理：{proxy['http']}")
        else:
            print("警告：使用直连方式（建议配置代理）")
        print(f"{'='*60}\n")
        
        while current_page <= max_pages:
            try:
                # 构建 URL
                if current_page == 1:
                    url = f'https://guba.eastmoney.com/list,{stock_code},f.html'
                else:
                    url = f'https://guba.eastmoney.com/list,{stock_code},f_{current_page}.html'
                
                print(f"第{current_page}页：请求 URL: {url}")
                
                # 翻页延迟
                if current_page > 1:
                    self._smart_delay(current_page)
                
                # 每页都更换 User-Agent
                session.headers['User-Agent'] = self.ua.random
                
                # 发送请求
                self.request_count += 1
                print(f"第{current_page}页：请求中...")
                
                # 重试机制（更激进）
                retry_count = 0
                success = False
                response = None
                
                while retry_count < self.max_retries and not success:
                    try:
                        # 如果没有可用代理，使用直连
                        request_kwargs = {'timeout': 15}  # 缩短超时时间
                        if proxy:
                            request_kwargs['proxies'] = proxy
                        
                        response = session.get(url, **request_kwargs)
                        
                        # 检查响应状态
                        if response.status_code != 200:
                            print(f"第{current_page}页：状态码异常 ({response.status_code})")
                            retry_count += 1
                            if retry_count < self.max_retries:
                                print(f"更换代理后重试...")
                                proxy = self._get_new_proxy()
                                time.sleep(5)
                            continue
                        
                        # 检查响应内容是否有效
                        if 'article_list' not in response.text:
                            print(f"第{current_page}页：响应内容异常")
                            retry_count += 1
                            if retry_count < self.max_retries:
                                proxy = self._get_new_proxy()
                                time.sleep(5)
                            continue
                        
                        success = True
                        
                    except requests.exceptions.ProxyError as e:
                        print(f"第{current_page}页：代理连接失败 ({e})")
                        retry_count += 1
                        if retry_count < self.max_retries:
                            # 代理失败，立即尝试直连
                            print(f"尝试直连方式...")
                            proxy = None
                            session = self._create_fresh_session()
                            try:
                                response = session.get(url, timeout=15)
                                if 'article_list' in response.text:
                                    success = True
                                    print(f"直连成功")
                            except Exception as direct_e:
                                print(f"直连也失败：{direct_e}")
                                proxy = self._get_new_proxy()
                                time.sleep(5)
                        else:
                            # 所有重试都失败，使用直连
                            print(f"使用直连方式重试...")
                            proxy = None
                            session = self._create_fresh_session()
                            try:
                                response = session.get(url, timeout=15)
                                if 'article_list' in response.text:
                                    success = True
                            except:
                                pass
                                
                    except requests.exceptions.Timeout as e:
                        print(f"第{current_page}页：连接超时 ({e})")
                        retry_count += 1
                        if retry_count < self.max_retries:
                            # 超时，更换代理或尝试直连
                            if proxy:
                                print(f"代理超时，尝试直连...")
                                proxy = None
                                session = self._create_fresh_session()
                            else:
                                proxy = self._get_new_proxy()
                                session = self._create_fresh_session()
                            time.sleep(5)
                        else:
                            # 所有重试都失败，使用直连
                            print(f"使用直连方式重试...")
                            proxy = None
                            session = self._create_fresh_session()
                            try:
                                response = session.get(url, timeout=15)
                                if 'article_list' in response.text:
                                    success = True
                            except:
                                pass
                                
                    except Exception as e:
                        print(f"第{current_page}页：请求失败 ({e})")
                        retry_count += 1
                        if retry_count < self.max_retries:
                            # 更换代理和 Session 后重试
                            print(f"更换代理和 Session 后重试...")
                            proxy = self._get_new_proxy()
                            session = self._create_fresh_session()
                            time.sleep(5)
                
                if not success or response is None:
                    print(f"第{current_page}页：多次重试失败，跳过")
                    if current_page == 1:
                        break
                    current_page += 1
                    continue
                
                print(f"第{current_page}页：请求成功")
                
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
                
                # 验证数据完整性
                if not self._validate_data_integrity(posts, current_page):
                    self.consecutive_failures += 1
                    if self.consecutive_failures >= 2:
                        print("连续 2 页数据异常，停止爬取")
                        break
                    current_page += 1
                    continue
                
                self.consecutive_failures = 0
                
                # 数据重复检查已移除 - 容易误判
                # 直接使用简化的停止条件：只要有本周帖子就继续
                
                # 处理帖子数据
                week_posts_this_page = 0
                new_posts_this_page = 0
                page_post_times: List[datetime] = []
                
                for post in posts:
                    post_id = post.get('post_id')
                    post_time_str = post.get('post_publish_time', '')
                    
                    if post_id and post_id in all_post_ids:
                        continue
                    if post_id:
                        all_post_ids.add(post_id)
                    
                    if post_time_str:
                        time.sleep(random.uniform(0.002, 0.005))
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
                            print(f"解析时间失败：{post_time_str}")
                
                print(f"第{current_page}页：共{len(posts)}条，一周内{week_posts_this_page}条")
                print(f"累计：总{total_posts}条，一周内{posts_in_week}条")
                
                # 检查停止条件 - 基于非本周帖子数量
                non_week_posts = len(posts) - week_posts_this_page
                non_week_ratio = non_week_posts / len(posts) if len(posts) > 0 else 0
                
                print(f"  非本周帖子：{non_week_posts}条 ({non_week_ratio:.0%})")
                
                # 如果非本周帖子超过 50 条（超过一半），说明已经爬取完一周的数据
                if non_week_posts >= 50 and current_page > 1:
                    print(f"  → 非本周帖子过多 (>=50 条)，停止爬取")
                    break
                
                # 如果完全没有本周帖子，且已经爬取过一些数据
                if week_posts_this_page == 0 and current_page > 1 and posts_in_week > 0:
                    print(f"  → 本页无本周帖子，停止爬取")
                    break
                
                # 继续爬取
                if week_posts_this_page > 0:
                    print(f"  → 本周帖子充足，继续爬取...")
                else:
                    print(f"  → 继续检查下一页...")
                
                # 如果帖子数量太少，可能是最后一页
                if len(posts) < 50:
                    print(f"  → 帖子数量过少，可能是最后一页")
                    break
                
                pages_crawled = current_page
                current_page += 1
                
            except Exception as e:
                print(f"爬取第{current_page}页时出错：{e}")
                time.sleep(random.uniform(10.0, 20.0))
                current_page += 1
        
        print(f"\n{'='*60}")
        print(f"爬取完成！")
        print(f"共爬取{pages_crawled}页，总请求{self.request_count}次")
        print(f"总帖子数：{total_posts}，最近一周发帖数：{posts_in_week}")
        print(f"{'='*60}")
        
        return {
            'stock_code': stock_code,
            'total_posts': total_posts,
            'posts_in_week': posts_in_week,
            'daily_stats': daily_stats,
            'crawl_time': now.strftime('%Y-%m-%d %H:%M:%S'),
            'pages_crawled': pages_crawled,
            'request_count': self.request_count,
            'proxy_used': self.current_proxy is not None,
            'query_count': self.query_count
        }
    
    def set_manual_proxies(self, proxies: List[str]):
        """手动设置代理池"""
        self.proxy_pool = proxies
        print(f"已设置 {len(proxies)} 个代理 IP")
    
    def reset(self):
        """完全重置爬虫状态"""
        self.request_count = 0
        self.last_post_ids_hash = None
        self.consecutive_failures = 0
        self.last_query_time = 0


# 全局爬虫实例
crawler_instance = GubaCrawlerEnhanced()


def get_crawler_enhanced() -> GubaCrawlerEnhanced:
    """获取增强版爬虫实例"""
    return crawler_instance


if __name__ == '__main__':
    print("测试增强版爬虫 - 多次查询")
    print("="*60)
    
    crawler = GubaCrawlerEnhanced()
    
    # 第一次查询
    print("\n【第 1 次查询】")
    result1 = crawler.fetch_stock_guba('600875', max_pages=3)
    print(f"结果 1: 总{result1['total_posts']}条，一周内{result1['posts_in_week']}条\n")
    
    # 等待一段时间
    print("等待 30 秒后进行第 2 次查询...")
    time.sleep(30)
    
    # 第二次查询
    print("\n【第 2 次查询】")
    result2 = crawler.fetch_stock_guba('600875', max_pages=3)
    print(f"结果 2: 总{result2['total_posts']}条，一周内{result2['posts_in_week']}条\n")
    
    # 对比结果
    print("\n【结果对比】")
    print(f"第 1 次：总{result1['total_posts']}条，一周内{result1['posts_in_week']}条")
    print(f"第 2 次：总{result2['total_posts']}条，一周内{result2['posts_in_week']}条")
    
    if result1['posts_in_week'] == result2['posts_in_week']:
        print("✓ 两次查询结果一致，爬虫稳定！")
    else:
        print("⚠ 两次查询结果不一致，可能需要更多代理 IP")
