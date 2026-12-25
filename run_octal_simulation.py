# filename: run_octal_simulation.py
import numpy as np

class MultiDimensionalPulse:
    """定义高维复合脉冲：[电压, 电磁场强度, 波峰值]"""
    def __init__(self, voltage, em_field, wave_peak):
        self.vector = np.array([float(voltage), float(em_field), float(wave_peak)], dtype=float)

    def __repr__(self):
        return f"Pulse(电压V={self.vector[0]:.1f}, 电磁EM={self.vector[1]:.1f}, 波峰Peak={self.vector[2]:.1f})"


class PhysicalFieldRegister:
    """物理场非线性演化寄存器（存算一体）"""
    def __init__(self, name):
        self.name = name
        self.internal_field = np.array([0.0, 0.0, 0.0], dtype=float)

    def receive_and_evolve(self, pulse: MultiDimensionalPulse):
        incoming = pulse.vector
        
        # 模拟物理场的非线性交叉干扰与耦合演化
        # 1. 电压：惯性衰减与新输入融合
        new_v = self.internal_field[0] * 0.4 + incoming[0]
        # 2. 电磁：非线性磁通叠加（利用电压作为交叉调制项）
        new_em = self.internal_field[1] + incoming[1] * np.cos(incoming[0] * 0.2)
        # 3. 波峰：波的干涉与能量增强
        new_peak = np.maximum(self.internal_field[2], incoming[2]) * 1.1
        
        self.internal_field = np.array([new_v, new_em, new_peak])
        return MultiDimensionalPulse(*self.internal_field)


class StateRecorder:
    """旁边的状态记录器"""
    def __init__(self):
        self.history = []

    def log(self, step_name, pulse: MultiDimensionalPulse):
        self.history.append((step_name, np.copy(pulse.vector)))
        print(f"  [记录器观测] -> {step_name}: {pulse}")


def octal_to_pulse(octal_digit: int):
    """
    将 0-7 的 8进制数字映射为 3 个物理维度的 [高/低] 状态
    比如数字 6 (二进制 110) -> 电压高(5.0), 电磁高(5.0), 波峰低(1.0)
    """
    if not (0 <= octal_digit <= 7):
        raise ValueError("请输入 0 到 7 之间的 8 进制数字！")
    
    # 拆分出 3 个比特位：位2(电压), 位1(电磁), 位0(波峰)
    v_bit = (octal_digit >> 2) & 1
    em_bit = (octal_digit >> 1) & 1
    peak_bit = octal_digit & 1
    
    # 映射到物理值：低电平 = 1.0，高电平 = 5.0
    v = 5.0 if v_bit else 1.0
    em = 5.0 if em_bit else 1.0
    peak = 5.0 if peak_bit else 1.0
    
    return MultiDimensionalPulse(v, em, peak)


if __name__ == "__main__":
    print("==================================================")
    print("   高维复合脉冲物理场计算原型机 —— 8进制碰撞实验室")
    print("   (状态编码：0~7 对应 电压/电磁/波峰 的 高[5.0]/低[1.0] 组合)")
    print("==================================================")
    
    register = PhysicalFieldRegister("Register_Alpha")
    recorder = StateRecorder()
    
    try:
        val1 = int(input("👉 请输入第一个 8 进制数字 (0-7): "))
        val2 = int(input("👉 请输入第二个 8 进制数字 (0-7): "))
    except ValueError:
        print("❌ 输入错误！请输入整数。使用默认值 3 和 6 进行演示...")
        val1, val2 = 3, 6

    print(f"\n[发射] 正在将 8进制数 [{val1}] 转化为高维复合脉冲 1...")
    p1 = octal_to_pulse(val1)
    recorder.log(f"输入脉冲 1 (对应8进制 {val1})", p1)
    
    # 第一个脉冲打入寄存器
    out1 = register.receive_and_evolve(p1)
    recorder.log("寄存器经历脉冲1后的演化状态", out1)
    
    print(f"\n[发射] 正在将 8进制数 [{val2}] 转化为高维复合脉冲 2...")
    p2 = octal_to_pulse(val2)
    recorder.log(f"输入脉冲 2 (对应8进制 {val2})", p2)
    
    # 第二个脉冲打入寄存器（连续流式演化与物理碰撞）
    out2 = register.receive_and_evolve(p2)
    recorder.log("【最终观测】脉冲2撞击后的寄存器合成输出状态", out2)
    print("==================================================")
    print("💡 观察：不需要经过二进制ALU加减法，两个不同数字的复合场")
    print("   在硬件层面直接‘撞’出了一個独一无二的物理特征向量！")


