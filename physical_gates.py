# filename: physical_gates.py
import numpy as np

class PhysicalLogicGates:
    """
    基于你刚刚跑出的 26 万条物理场全景数据，
    正式定义的非二进制多维物理逻辑门组。
    """
    
    @staticmethod
    def gate_voltage_clock(v_val):
        """
        1. 电压门 (Voltage Clock Gate)
        作用：充当系统的时钟与基底记忆。
        规则：以 4.98 为中线，大于等于为 High(1)，小于为 Low(0)。
        """
        return 1 if v_val >= 4.98 else 0

    @staticmethod
    def gate_peak_schmitt(peak_val):
        """
        2. 波峰施密特触发器门 (Peak Schmitt Trigger Gate)
        作用：充当严苛的饱和截断与突变开关。
        规则：由于均值高达 8.08，它对高能量冲击极其敏感。
        """
        return 1 if peak_val >= 8.08 else 0

    @staticmethod
    def gate_em_xor_multiplier(em_val):
        """
        3. 电磁非线性乘积门 (EM Non-linear Multiplier / XOR-like Gate)
        作用：充当最敏感的模拟乘法器或异或判定。
        规则：以 13.68 均值为界，处理复杂的交叉干扰。
        """
        return 1 if em_val >= 13.68 else 0

    @classmethod
    def evaluate_composite_state(cls, final_vector):
        """
        4. 复合状态合成门 (Composite State Vector Gate)
        将 V、EM、Peak 三个维度的逻辑门输出打包，
        瞬间吐出一个三维逻辑态 [V_logic, EM_logic, Peak_logic]。
        """
        v_out = cls.gate_voltage_clock(final_vector[0])
        em_out = cls.gate_em_xor_multiplier(final_vector[1])
        peak_out = cls.gate_peak_schmitt(final_vector[2])
        
        return np.array([v_out, em_out, peak_out])

# === 验证测试 ===
if __name__ == "__main__":
    print("=== 正在测试原生物理逻辑门输出 ===")
    
    # 假设我们拿到了某次 6 步碰撞后的最终物理向量 [V, EM, Peak]
    test_vector_1 = np.array([5.40, 15.20, 8.50])
    logic_state_1 = PhysicalLogicGates.evaluate_composite_state(test_vector_1)
    print(f"输入向量 {test_vector_1} -> 经物理逻辑门判定后的多维逻辑态: {logic_state_1}")
    
    test_vector_2 = np.array([2.10, 8.40, 7.20])
    logic_state_2 = PhysicalLogicGates.evaluate_composite_state(test_vector_2)
    print(f"输入向量 {test_vector_2} -> 经物理逻辑门判定后的多维逻辑态: {logic_state_2}")
