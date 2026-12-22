from decimal import Decimal

monthly_fee = Decimal("150")      # 示例：月订阅支出
extra_credits = Decimal("50")     # 示例：额外额度
api_spend = Decimal("100")        # 示例：独立 API 账单
completed_tasks = 40              # 本月实际完成的开发任务
hours_saved = Decimal("12")       # 本月实际节省的工时
hour_value = Decimal("80")        # 用于内部评估的每小时价值

total = monthly_fee + extra_credits + api_spend
cost_per_task = (
    total / completed_tasks if completed_tasks else None
)
estimated_value = hours_saved * hour_value
net_value = estimated_value - total

print(f"月度总支出：{total:.2f} 元")
if cost_per_task is None:
    print("每个已完成任务成本：无数据")
else:
    print(f"每个已完成任务成本：{cost_per_task:.2f} 元")
print(f"示例估计净价值：{net_value:.2f} 元")
