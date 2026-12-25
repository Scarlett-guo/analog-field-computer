import numpy as np
import itertools

# 快速复用引擎生成 6步（262144条）的代表性实验数据摘要写入文档
from run_hyper_matrix import PhysicalFieldRegister, octal_to_pulse

register = PhysicalFieldRegister()
all_combinations = list(itertools.product(range(8), repeat=4)) # 4步 4096条 写入日志作为标准展示

with open('experiment_results_4096.txt', 'w') as f:
    f.write("=== Analog Field Computer: 4-Step Hyper-Matrix Simulation Log ===\n")
    f.write(f"Total Test Cases: {len(all_combinations)}\n")
    f.write("-" * 65 + "\n")
    for combo in all_combinations:
        register.reset()
        for digit in combo:
            pulse = octal_to_pulse(digit)
            register.receive_and_evolve(pulse)
        v, em, peak = register.internal_field
        combo_str = " -> ".join([str(d) for d in combo])
        f.write(f"[{combo_str}] -> V={v:.2f}, EM={em:.2f}, Peak={peak:.2f}\n")

print("实验日志 experiment_results_4096.txt 生成完毕！")
