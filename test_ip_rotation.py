"""测试 IP 轮换机制 - 连续查询 2 次"""
from crawler_enhanced import GubaCrawlerEnhanced
import time

print("="*60)
print("测试 IP 轮换机制 - 连续查询 2 次")
print("="*60)

crawler = GubaCrawlerEnhanced()

# 第 1 次查询
print("\n【第 1 次查询】")
result1 = crawler.fetch_stock_guba('600875', max_pages=3)
print(f"\n结果 1: 爬了{result1['pages_crawled']}页，一周内{result1['posts_in_week']}条\n")

# 等待一段时间
print("等待 120 秒后进行第 2 次查询...")
time.sleep(120)

# 第 2 次查询
print("\n【第 2 次查询】")
result2 = crawler.fetch_stock_guba('600875', max_pages=3)
print(f"\n结果 2: 爬了{result2['pages_crawled']}页，一周内{result2['posts_in_week']}条\n")

# 对比结果
print("\n" + "="*60)
print("结果对比")
print("="*60)
print(f"第 1 次：爬了{result1['pages_crawled']}页，一周内{result1['posts_in_week']}条")
print(f"第 2 次：爬了{result2['pages_crawled']}页，一周内{result2['posts_in_week']}条")

if result1['posts_in_week'] > 0 and result2['posts_in_week'] > 0:
    print("\n✓ 测试成功！两次查询都正常")
    if abs(result1['posts_in_week'] - result2['posts_in_week']) < 20:
        print("✓ 两次结果相近，IP 轮换有效")
    else:
        print("⚠ 两次结果差异较大，可能需要更多代理")
else:
    print("\n✗ 测试失败！某次查询返回 0 条数据")
