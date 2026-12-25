# filename: core/engine.py	
import numpy as np

class MultiDimensionalPulse:
    """定义你的高维复合脉冲信号：[电压, 电磁场强度, 波峰值]"""
    def __init__(self, voltage, em_field, wave_peak):
        self.vector = np.array([float(voltage), float(em_field), float(wave_peak)], dtype=float)

    def __repr__(self):
        return f"Pulse(V={self.vector[0]:.2f}, EM={self.vector[1]:.2f}, Peak={self.vector[2]:.2f})"


class PhysicalFieldRegister:
    """
    不依赖传统晶体管的‘物理场演化寄存器’
    利用非线性干涉和向量叠加直接实现存算一体
    """
    def __init__(self, name):
        self.name = name
        # 寄存器自身的背景物理场状态
        self.internal_field = np.array([0.0, 0.0, 0.0], dtype=float)

    def receive_and_evolve(self, pulse: MultiDimensionalPulse):
        """信号注入后，与寄存器内部物理场发生‘自然碰撞与干涉’"""
        incoming = pulse.vector
        
        # 1. 电压通道：线性融合与阻尼衰减
        new_v = self.internal_field[0] * 0.3 + incoming[0]
        
        # 2. 电磁通道：非线性向量叠加（模拟磁饱和与互感）
        new_em = self.internal_field[1] + incoming[1] * np.cos(incoming[0] * 0.1)
        
        # 3. 波峰通道：波的干涉（取大或非线性增强）
        new_peak = np.maximum(self.internal_field[2], incoming[2]) * 1.05
        
        # 更新寄存器状态（流式演化）
        self.internal_field = np.array([new_v, new_em, new_peak])
        
        return MultiDimensionalPulse(*self.internal_field)


class StateRecorder:
    """旁边的‘状态记录器’：不干涉计算，只负责无损观测记录"""
    def __init__(self):
        self.history = []

    def log(self, step_name, pulse: MultiDimensionalPulse):
        self.history.append((step_name, np.copy(pulse.vector)))
        print(f"[记录器观测] -> {step_name}: {pulse}")


# === 基础流水线测试 ===
if __name__ == "__main__":
    print("=== 正在初始化高维物理场硬件仿真器 ===")
    
    # 实例化一个寄存器和一个状态记录器
    register_1 = PhysicalFieldRegister("Register_A")
    recorder = StateRecorder()
    
    # 模拟发射端发出的第一次复合脉冲：(高电压, 低电磁, 高波峰)
    p1 = MultiDimensionalPulse(voltage=5.0, em_field=0.5, wave_peak=9.0)
    recorder.log("初始发射脉冲", p1)
    
    # 信号打入寄存器，发生物理场自然碰撞演化
    output_p1 = register_1.receive_and_evolve(p1)
    recorder.log("寄存器A演化后的输出", output_p1)
    
    # 连续流向下一个演化周期
    p2 = MultiDimensionalPulse(voltage=3.2, em_field=2.1, wave_peak=6.5)
    recorder.log("第二个注入脉冲", p2)
    output_p2 = register_1.receive_and_evolve(p2)
    recorder.log("寄存器A第二次演化输出", output_p2)
