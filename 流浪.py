import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


def simulate_society_migration(
        years=50,
        init_N=10000,
        init_V=500,
        r_n=0.01,  # 自然增长率 (低)
        p=0.03,  # 流变率 (高，导致内部净流失)
        migration_n=0,  # 新增变量：每年非流浪者迁入
        migration_v=0,  # 新增变量：每年流浪者迁入
        max_life_v=5
):
    N = np.zeros(years + 1)
    V = np.zeros(years + 1)
    t = np.arange(years + 1)

    N[0] = init_N
    V[0] = init_V

    # 死亡率估算 (平均寿命 2.5 年)
    death_rate_v = 1.0 / (max_life_v / 2.0)

    for i in range(years):
        current_N = N[i]
        current_V = V[i]

        # 内部流动
        new_vagrants_internal = current_N * p

        # --- N 的变化 ---
        # 净变化 = 自然增长 - 变成流浪者 + 外部迁入
        change_N = (current_N * r_n) - new_vagrants_internal + migration_n
        next_N = current_N + change_N

        # --- V 的变化 ---
        # 净变化 = 内部转化来源 + 外部迁入 - 死亡
        deaths = current_V * death_rate_v
        next_V = current_V + new_vagrants_internal + migration_v - deaths

        N[i + 1] = max(0, next_N)
        V[i + 1] = max(0, next_V)

    return t, N, V


# ==========================================
# 参数设定：一个内部正在衰退的社会
# ==========================================
# r_n (1%) < p (3%) -> 内部净流失率为 -2%
years = 100
params = {
    'years': years,
    'init_N': 10000,
    'init_V': 500,
    'r_n': 0.01,
    'p': 0.03,
    'max_life_v': 5
}

# 情景 1: 封闭系统 (无迁入)
t, n1, v1 = simulate_society_migration(**params, migration_n=0, migration_v=0)

# 情景 2: 开放系统 (每年补充 300 名非流浪者，50 名流浪者)
# 注意：初始 10000 人，每年净流失 2% 即 200 人。补充 300 人理论上能扭转局势。
t, n2, v2 = simulate_society_migration(**params, migration_n=300, migration_v=50)

# ==========================================
# 绘图对比
# ==========================================
plt.figure(figsize=(12, 6))

# 绘制非流浪者 (N) 对比
plt.plot(t, n1, label='Closed Society (N): Collapse', color='blue', linestyle='--', alpha=0.6)
plt.plot(t, n2, label='Open Society (N): Stabilization', color='blue', linewidth=3)

# 绘制流浪者 (V) 对比
plt.plot(t, v1, label='Closed Society (V)', color='red', linestyle='--', alpha=0.6)
plt.plot(t, v2, label='Open Society (V)', color='red', linewidth=3)

plt.title('Impact of External Migration on a "Dying" Society\n(Internal Growth 1% < Conversion 3%)')
plt.xlabel('Year')
plt.ylabel('Population')
plt.legend()
plt.grid(True, alpha=0.3)

plt.show()

# 计算并打印均衡点数据
print(f"第 {years} 年的数据对比:")
print(f"封闭社会 (无迁入): 非流浪者 = {int(n1[-1])}, 流浪者 = {int(v1[-1])}")
print(f"开放社会 (有迁入): 非流浪者 = {int(n2[-1])}, 流浪者 = {int(v2[-1])}")