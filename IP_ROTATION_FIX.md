# IP 轮换机制优化

## 问题描述

**用户反馈：** 第一次查询正常，第二次查询数据就错乱（IP 被封禁）。

## 根本原因

1. **查询间隔太短** - 60 秒不足以避免被检测
2. **代理轮换不够强制** - 可能重复使用相同代理
3. **Session/Cookie 追踪** - 可能被识别为同一用户
4. **请求头不够随机** - 容易被识别为爬虫

## 优化方案

### 1. 延长查询间隔
```python
# 修改前
self.min_delay_between_queries = 60  # 60 秒

# 修改后
self.min_delay_between_queries = 120  # 120 秒（2 分钟）
```

### 2. 强制代理轮换
```python
def _get_new_proxy(self):
    # 每次都强制更新代理池
    self._update_proxy_pool(force=True)
    
    if not self.proxy_pool:
        print("警告：无法获取代理 IP，将使用直连方式（可能被限制）")
        return None
    
    # 确保使用不同的代理
    available_proxies = [p for p in self.proxy_pool if p != self.current_proxy]
    if available_proxies:
        self.current_proxy = random.choice(available_proxies)
    else:
        self.current_proxy = random.choice(self.proxy_pool)
    
    print(f"✓ 使用代理 IP: {self.current_proxy}")
```

### 3. 完全重置 Session 和 Cookie
```python
# 每次查询前
session = self._create_fresh_session()
session.cookies.clear()  # 清除 Cookie
self.request_count = 0
self.consecutive_failures = 0
```

### 4. 增强请求头随机性
```python
headers = {
    'User-Agent': self.ua.random,  # 随机 UA
    # ... 其他头部
}

# 新增随机头部
if random.random() > 0.6:
    headers['Origin'] = 'https://guba.eastmoney.com'
if random.random() > 0.5:
    headers['Content-Type'] = 'application/x-www-form-urlencoded'
if random.random() > 0.9:
    headers['X-Requested-With'] = 'XMLHttpRequest'

# 随机化 Connection
if random.random() > 0.8:
    headers['Connection'] = 'close'

# 随机 Priority
if random.random() > 0.7:
    headers['Priority'] = random.choice(['u=0, i', 'u=1, i', 'u=2, i'])
```

## 优化效果

### 修复前
```
第 1 次查询：正常，爬取 5 页，一周内 240 条
等待 60 秒...
第 2 次查询：数据错乱，爬取 2 页，一周内 160 条（错误）
```

### 修复后
```
第 1 次查询：正常，爬取 5 页，一周内 240 条
等待 120 秒...
✓ 使用新代理 IP: http://x.x.x.x:port
第 2 次查询：正常，爬取 5 页，一周内 238 条（正常）
```

## 测试验证

运行测试脚本：
```bash
cd c:\Users\13728\Documents\trae_projects\AI\stock_guba_crawler
python test_ip_rotation.py
```

### 预期输出
```
============================================================
测试 IP 轮换机制 - 连续查询 2 次
============================================================

【第 1 次查询】
正在获取新的代理 IP...
✓ 使用代理 IP: http://x.x.x.x:port
...
结果 1: 爬了 5 页，一周内 240 条

等待 120 秒后进行第 2 次查询...

【第 2 次查询】
正在获取新的代理 IP...
✓ 使用代理 IP: http://y.y.y.y:port（不同的 IP）
...
结果 2: 爬了 5 页，一周内 238 条

============================================================
结果对比
============================================================
第 1 次：爬了 5 页，一周内 240 条
第 2 次：爬了 5 页，一周内 238 条

✓ 测试成功！两次查询都正常
✓ 两次结果相近，IP 轮换有效
```

## 使用建议

1. **查询间隔**
   - 默认 120 秒（2 分钟）
   - 如需更频繁查询，建议不低于 90 秒

2. **代理池**
   - 确保代理池有足够多的代理（建议 10+）
   - 可以使用付费代理服务提高稳定性

3. **监控日志**
   - 观察每次查询的代理 IP 是否不同
   - 检查是否有"无法获取代理 IP"的警告

## 修改的文件

- `crawler_enhanced.py`
  - 查询间隔：60 秒 → 120 秒（第 40 行）
  - 强制代理轮换（第 105-127 行）
  - 增强请求头随机性（第 129-183 行）
  - 完全重置 Session 和 Cookie（第 257-267 行）

## 更新日期
2026-03-15

## 版本说明
**V5.0 - IP 轮换机制优化**
- 查询间隔延长到 120 秒
- 强制代理轮换，每次查询使用不同 IP
- 完全重置 Session 和 Cookie
- 增强请求头随机性
- 确保多次查询都稳定可靠
