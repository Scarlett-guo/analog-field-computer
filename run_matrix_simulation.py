# filename: run_matrix_simulation.py
import numpy as np
import itertools

class MultiDimensionalPulse:
    """定义高维复合脉冲：[电压, 电磁场强度, 波峰值]"""
    def __init__(self, voltage, em_field, wave_peak):
        self.vector = np.array([float(voltage), float(em_field), float(wave_peak)], dtype=float)

    def __repr__(self):
        return f"V={self.vector[0]:.1f}, EM={self.vector[1]:.1f}, Peak={self.vector[2]:.1f}"


class PhysicalFieldRegister:
    """物理场非线性演化寄存器（存算一体）"""
    def __init__(self, name="Register_Alpha"):
        self.name = name
        self.internal_field = np.array([0.0, 0.0, 0.0], dtype=float)

    def reset(self):
        """每次多步碰撞前重置寄存器底座状态"""
        self.internal_field = np.array([0.0, 0.0, 0.0], dtype=float)

    def receive_and_evolve(self, pulse: MultiDimensionalPulse):
        incoming = pulse.vector
        # 核心非线性物理场演化公式
        new_v = self.internal_field[0] * 0.4 + incoming[0]
        new_em = self.internal_field[1] + incoming[1] * np.cos(incoming[0] * 0.2)
        new_peak = np.maximum(self.internal_field[2], incoming[2]) * 1.1
        
        self.internal_field = np.array([new_v, new_em, new_peak])
        return MultiDimensionalPulse(*self.internal_field)


def octal_to_pulse(octal_digit: int):
    """将 0-7 的数字映射为 3 个维度的 [高/低] 物理状态"""
    v_bit = (octal_digit >> 2) & 1
    em_bit = (octal_digit >> 1) & 1
    peak_bit = octal_digit & 1
    
    v = 5.0 if v_bit else 1.0
    em = 5.0 if em_bit else 1.0
    peak = 5.0 if peak_bit else 1.0
    
    return MultiDimensionalPulse(v, em, peak)


def run_collision_matrix(depth=3):
    """
    自动跑出所有排列组合的碰撞结果
    depth = 3 时，产生 8 * 8 * 8 = 512 个结果
    """
    total_cases = 8 ** depth
    print("==================================================")
    print(f"   高维物理场计算 —— {depth}步连续碰撞矩阵全景扫描")
    print(f"   总计将测试: 8^{depth} = {total_cases} 种信号组合轨迹")
    print("==================================================")
    
    register = PhysicalFieldRegister()
    all_combinations = list(itertools.product(range(8), repeat=depth))
    
    results_summary = []
    
    for combo in all_combinations:
        register.reset()
        for digit in combo:
            pulse = octal_to_pulse(digit)
            register.receive_and_evolve(pulse)
            
        results_summary.append((combo, np.copy(register.internal_field)))
        
    print(f"\n[完成] 成功跑完所有 {len(all_combinations)} 种组合！")
    print(f"以下展示前 30 条与后 30 条采样（总计 512 条结果已全数在内存中计算完毕）：\n")
    print(f"{'输入信号序列 (8进制)':<30} | {'最终物理特征向量观测值 [V, EM, Peak]'}")
    print("-" * 75)
    
    # 如果结果太多（比如512条），为了防止刷屏太快，我们展示部分，或者全部打印
    display_list = results_summary if total_cases <= 64 else results_summary[:20] + [("...", "...") ] + results_summary[-20:]
    
    for combo, final_vector in display_list:
        if combo == "...":
            print("... [中间大量连续演化数据已折叠] ...")
            continue
        combo_str = " -> ".join([str(d) for d in combo])
        vector_str = f"V={final_vector[0]:.2f}, EM={final_vector[1]:.2f}, Peak={final_vector[2]:.2f}"
        print(f"[{combo_str}]".ljust(30) + " | " + vector_str)
        
    print("==================================================")
    # 统计有多少种不同的最终状态（去重观察系统收敛性）
    unique_states = set(tuple(np.round(v, 2)) for _, v in results_summary)
    print(f"📊 状态空间收敛性分析：")
    print(f"   - 输入总轨迹数: {total_cases} 种")
    print(f"   - 最终坍缩出的独立物理特征指纹数: {len(unique_states)} 种")
    print("==================================================")


if __name__ == "__main__":
    try:
        user_depth = int(input("👉 请设置每个序列包含几个信号组合 (建议输入 3 跑 512 结果): "))
        if user_depth < 1:
            user_depth = 3
    except ValueError:
        user_depth = 3
        
    run_collision_matrix(depth=user_depth)

