import numpy as np
import matplotlib.pyplot as plt

# 定义参数
years = 75
simulations = 1000000
age_start = 16

# 状态定义
STABLE = 0
RISKY = 1
MIXED = 2

# 转移概率矩阵 [from_state][to_state]
transition_matrix = [
    [0.45, 0.35, 0.20],  # 稳定期
    [0.35, 0.30, 0.35],  # 高风险期
    [0.50, 0.35, 0.15],  # 混合期
]

# 状态对应的年死亡概率
death_probs = {
    STABLE: 0.008,
    RISKY: 0.06,
    MIXED: 0.03
}

# 模拟
death_ages = []

for _ in range(simulations):
    age = age_start
    state = STABLE
    while age < age_start + years:
        if np.random.rand() < death_probs[state]:
            death_ages.append(age)
            break
        state = np.random.choice([STABLE, RISKY, MIXED], p=transition_matrix[state])
        age += 1
    else:
        death_ages.append(age)

# 绘图
plt.figure(figsize=(10, 6))
plt.hist(death_ages, bins=range(age_start, age_start + years + 1), edgecolor='black', alpha=0.75)
plt.axvline(np.mean(death_ages), color='red', linestyle='--', label=f'平均寿命 ≈ {np.mean(death_ages):.1f} 岁')
plt.title('三状态马尔可夫模型：双相障碍患者寿命模拟', fontsize=14)
plt.xlabel('死亡年龄', fontsize=12)
plt.ylabel('模拟人数', fontsize=12)
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()