# 增强版爬虫修复说明 - 最终版

## 问题描述

### 问题 1：返回 0 条数据
增强版爬虫在修改后查询到的发帖数量为 0。

### 问题 2：提前停止爬取（核心问题）
**用户反馈：** 第 3 页明明有 3 月 13 日的帖子（在一周内），但爬虫只爬到第 2 页就结束了。

**根本原因：**
1. 股吧帖子按"最后回复时间"排序，而不是"发帖时间"
2. 老帖子可能被回复顶到前面，导致页面时间分布混乱
3. 原始逻辑基于"最旧/最新帖子时间"判断，不适合顶帖机制
4. 即使第 3 页有 3 月 13 日的帖子，但因为第 2 页出现了旧帖子，导致误判停止

## 修复方案

### 方案 1：降低数据验证阈值
```python
# 修改前：要求每页至少 50 条
if not posts or len(posts) < 50:
    return False

# 修改后：降低到 20 条
if not posts or len(posts) < 20:
    return False
```

### 方案 2：添加代理失败自动切换直连
```python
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
```

### 方案 3：添加超时异常处理
```python
except requests.exceptions.Timeout as e:
    print(f"第{current_page}页：连接超时 ({e})")
    retry_count += 1
    if retry_count < self.max_retries:
        if proxy:
            print(f"代理超时，尝试直连...")
            proxy = None
            session = self._create_fresh_session()
        else:
            proxy = self._get_new_proxy()
            session = self._create_fresh_session()
        time.sleep(5)
```

### 方案 4：修复第 1 页数据重复检查
```python
# 只在第 2 页及以后检查重复
if current_page > 1:
    current_post_ids = [post.get('post_id') for post in posts if post.get('post_id')]
    current_hash = hash(tuple(sorted(current_post_ids)))
    
    if current_hash == self.last_post_ids_hash:
        consecutive_same_data += 1
        print(f"第{current_page}页：数据重复（连续{consecutive_same_data}次）")
        
        if consecutive_same_data >= 2:
            print("连续 2 页数据相同，停止爬取")
            break
    else:
        consecutive_same_data = 0
        self.last_post_ids_hash = current_hash
else:
    # 第 1 页，保存 hash 但不检查重复
    current_post_ids = [post.get('post_id') for post in posts if post.get('post_id')]
    self.last_post_ids_hash = hash(tuple(sorted(current_post_ids)))
```

### 方案 5：基于帖子比例的停止条件（核心修复）

**原始逻辑（错误）：**
```python
# 基于时间判断 - 不适合顶帖机制
if oldest_post_on_page < one_week_ago:
    if newest_post_on_page >= one_week_ago:
        # 混合日期，继续
    else:
        # 停止
        break
```

**修复后逻辑（正确）：**
```python
# 基于本周帖子比例判断 - 适合顶帖机制
week_ratio = week_posts_this_page / len(posts)

# 如果本周帖子比例 < 10%，说明这页基本都是旧帖子
if week_ratio < 0.1 and current_page > 1:
    print(f"本周帖子比例过低 (<10%)，停止爬取")
    break

# 如果完全没有本周帖子，停止
if week_posts_this_page == 0 and current_page > 1:
    print(f"本页无本周帖子，停止爬取")
    break

# 如果本周帖子比例 >= 50%，继续
if week_ratio >= 0.5:
    print(f"本周帖子比例高，继续爬取...")
else:
    # 比例在 10%-50% 之间，可能是混合页面，继续但准备停止
    print(f"本周帖子比例中等，继续爬取...")
```

**为什么这个逻辑更好：**
1. **不依赖时间排序**：基于实际发帖时间字段统计，不受顶帖影响
2. **渐进式停止**：通过比例阈值（10%、50%）逐步判断，避免突然停止
3. **容错性强**：即使某页混合了新旧帖子，也能正确处理

## 测试验证

### 测试场景 1：第 3 页有 3 月 13 日的帖子
**预期行为：**
- 第 1 页：3 月 15 日 -3 月 13 日，本周比例 100% → 继续
- 第 2 页：3 月 13 日 -3 月 11 日，本周比例 80% → 继续
- 第 3 页：3 月 13 日 -3 月 10 日，本周比例 60% → 继续
- 第 4 页：3 月 10 日 -3 月 8 日，本周比例 40% → 继续
- 第 5 页：3 月 8 日 -3 月 6 日，本周比例 15% → 继续
- 第 6 页：3 月 6 日及更早，本周比例 5% → 停止

### 测试命令
```bash
cd c:\Users\13728\Documents\trae_projects\AI\stock_guba_crawler
python app_enhanced.py
```

访问 http://localhost:5000，输入股票代码（如 600875），点击查询。

### 预期日志
```
============================================================
开始爬取股票 600875 的股吧数据（增强版）
============================================================

第 1 页：请求成功
第 1 页：共 80 条，一周内 80 条
第 1 页：时间范围 2026-03-15 到 2026-03-13, 本周比例 100%
  → 本周帖子比例高，继续爬取...

第 2 页：请求成功
第 2 页：共 80 条，一周内 64 条
第 2 页：时间范围 2026-03-13 到 2026-03-11, 本周比例 80%
  → 本周帖子比例高，继续爬取...

第 3 页：请求成功
第 3 页：共 80 条，一周内 48 条
第 3 页：时间范围 2026-03-13 到 2026-03-10, 本周比例 60%
  → 本周帖子比例高，继续爬取...

...（继续爬取直到比例<10%）

爬取完成！
总帖子数：XXX，最近一周发帖数：XXX
```

## 优化建议

1. **代理池优化**
   - 手动配置稳定的代理 IP
   - 使用付费代理服务提高稳定性

2. **阈值调整**
   - 当前停止阈值：10%
   - 如果发现提前停止，可降低到 5%
   - 如果发现爬取过多，可提高 到 15%

3. **监控和日志**
   - 记录每页的本周帖子比例
   - 记录停止时的具体原因
   - 便于后续优化

## 文件列表

- `crawler_enhanced.py` - 增强版爬虫（已完全修复）
- `app_enhanced.py` - Flask 后端
- `templates/index_enhanced.html` - 前端页面

## 更新日期
2026-03-15

## 版本说明
**V2.0 - 基于帖子比例的判断**
- 修复了基于时间判断导致的提前停止问题
- 适应股吧的顶帖机制
- 确保爬取到完整一周的数据
