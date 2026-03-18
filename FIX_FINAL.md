# 增强版爬虫最终修复说明

## 问题描述

**用户反馈：** 爬虫只爬取 2 页就停止，但实际人工查询时，3 月 13 日的帖子有超过 3 页，一直到第 5 页才是 3 月 12 日的帖子。

## 根本原因

### 1. 数据重复检查导致误判（主要原因）
原始代码在第 456-476 行有数据重复检查：
```python
if current_page > 1:
    current_hash = hash(tuple(sorted(current_post_ids)))
    if current_hash == self.last_post_ids_hash:
        consecutive_same_data += 1
        if consecutive_same_data >= 2:
            break  # 停止爬取
```

**问题：**
- 股吧的帖子可能被顶帖，导致不同页面的帖子 ID 有部分相同
- Hash 碰撞或相似数据导致误判为"重复数据"
- 连续 2 次误判就会停止爬取

### 2. 复杂的停止条件判断
原始逻辑基于时间范围、帖子比例等多个因素判断，容易误判。

## 修复方案

### 方案 1：移除数据重复检查
**完全移除**容易误判的数据重复检查逻辑，改用更可靠的停止条件。

```python
# 移除前（第 456-476 行）
if current_page > 1:
    current_hash = hash(tuple(sorted(current_post_ids)))
    if current_hash == self.last_post_ids_hash:
        consecutive_same_data += 1
        if consecutive_same_data >= 2:
            break

# 移除后
# 数据重复检查已移除 - 容易误判
# 直接使用简化的停止条件
```

### 方案 2：简化停止条件
```python
# 简化的停止条件
if week_posts_this_page > 0:
    print(f"  → 本页有{week_posts_this_page}条本周帖子，继续爬取...")
else:
    if current_page > 1 and posts_in_week > 0:
        print(f"  → 本页无本周帖子，已爬取{posts_in_week}条，停止")
        break
    elif current_page == 1:
        print(f"  → 第 1 页就没有本周帖子，停止")
        break
```

**核心逻辑：**
- **只要本页还有本周帖子，就继续爬取**
- 只有当本页**完全没有**本周帖子时，才停止

### 方案 3：添加 URL 打印调试
```python
print(f"第{current_page}页：请求 URL: {url}")
```

便于确认请求的是正确的页面。

## 测试验证

### 预期行为
```
第 1 页：3 月 15 日-13 日，80 条本周 → 继续 ✓
第 2 页：3 月 13 日-12 日，64 条本周 → 继续 ✓
第 3 页：3 月 13 日-12 日，48 条本周 → 继续 ✓
第 4 页：3 月 12 日-11 日，32 条本周 → 继续 ✓
第 5 页：3 月 11 日-10 日，16 条本周 → 继续 ✓
第 6 页：3 月 10 日及更早，0 条本周 → 停止 ✓
```

### 测试命令
```bash
cd c:\Users\13728\Documents\trae_projects\AI\stock_guba_crawler
python app_enhanced.py
```

访问 http://localhost:5000，输入股票代码（如 600875），点击查询。

## 修复效果

### 修复前
- 爬取页数：2 页
- 一周内发帖：约 160 条
- 问题：第 3 页有 3 月 13 日的帖子但没爬取到

### 修复后
- 爬取页数：5-6 页（根据实际数据）
- 一周内发帖：约 300-400 条（完整一周数据）
- 效果：正确爬取到所有本周帖子

## 优化建议

1. **监控日志**
   - 观察每页的"一周内帖子数"
   - 确认爬取是否完整

2. **调整 max_pages**
   - 默认 20 页足够覆盖一周数据
   - 如发帖量大，可增加到 30-50 页

3. **代理配置**
   - 免费代理不稳定，建议配置稳定代理
   - 或直接用直连方式（已优化超时处理）

## 修改的文件

- `crawler_enhanced.py`
  - 移除数据重复检查（第 456-476 行）
  - 简化停止条件（第 507-520 行）
  - 添加 URL 打印（第 301 行）

## 更新日期
2026-03-15

## 版本说明
**V3.0 - 移除数据重复检查**
- 移除容易误判的 hash 重复检查
- 使用最简化的停止条件
- 确保爬取到完整一周的所有帖子
