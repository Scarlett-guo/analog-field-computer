# Analog Field Computer - Hardware MVP Blueprints
> 纯分立元件、无芯片、多维物理场计算原型机（面包板级物理实现蓝图）

## 🛠️ 物料清单 (BOM)
1. **实验底座**：MB-102 中号面包板 + 专用电源模块 (3.3V/5V)
2. **信号隔离与加法器**：LM358 双运放集成块（若干）
3. **电磁场产生源**：自制漆包线电磁线圈（约 20~30 匝）
4. **状态记录器**：ESP32 或 Arduino Nano 开发板（仅作 ADC 采样记录，不参与底层逻辑计算）
5. **控制元件**：10K 电位器、基础电阻、电容、发光二极管 (LED)

---

## 📐 系统硬件拓扑与连线蓝图 (Physical Topology)

整个 MVP 硬件由三个核心物理舱室组成：**信号发出舱**、**存算一体碰撞舱**、以及**状态记录舱**。

```text
[ 1. 信号发出舱 (Generator) ]
  (电位器调压) -------> [ 运放缓冲隔离 (LM358 Buffer) ] ----+
  (脉冲/开关)   -------> [ 脉冲整形与波形调制网络 ]   ----|---> (物理导线)
  (自制线圈)    -------> [ 恒流源电磁场发生器 ]       ----|
                                                           |
                                                           v
[ 2. 存算一体碰撞舱 (Analog Collision Tank) ] <------------+
  - 纯模拟无源/分立节点：
    这里没有晶体管开关，信号汇聚在同一个物理节点。
    电压、电磁感应与波形在此处【自然发生基尔霍夫叠加与非线性交织】。
                                                           |
                                                           v
[ 3. 状态记录舱 (State Recorder) ] ------------------------+
  - 将碰撞后的混合模拟电压直接送入 [ ESP32 的 ADC 采样引脚 ]。
  - 单片机仅作为‘无损观测器’，将最终特征向量通过串口打印或存储。
🔌 面包板实物接线指南 (Breadboard Wiring Guide)
模块 A：电源与基底
将 MB-102 电源模块插在面包板两侧，提供稳定的 5V 直流电。
用电位器接入 5V，引出一条模拟电压可调的控制线（代表电压维度的高/低基底）。
模块 B：LM358 隔离跟随器
将 LM358 的第 3 脚（同相输入）接电位器输出。
第 1 脚（输出）用一根跳线连回第 2 脚（反相输入）——这构成了标准的电压跟随器（Buffer），用来消除通道间的逆向串扰。
模块 C：物理场碰撞节点（存算一体）
将电压通道的输出、脉冲信号源、以及自制漆包线线圈的引脚，在面包板的某一个空白列**“硬连线汇聚在一起”**。
当信号同时输入时，线圈周围产生真实磁场，节点处的电压发生瞬时叠加。
模块 D：状态观测
从上述汇聚节点引出一根线，连接到 ESP32 开发板的 ADC0（模拟输入引脚）。
编写简单的单片机固件读取该引脚的数值，即完成了物理碰撞结果的无损记录。 EOF
创建一个硬件说明的 Python 辅助脚本，方便后续固件烧录或模拟读取
cat << 'EOF' > hardware_design/esp32_recorder_stub.ino
/* 

对应硬件蓝图中的【状态记录舱】ESP32 采样固件源码桩
仅用于通过 ADC 读取物理场碰撞后的复合模拟电压，不参与运算。 */ const int analogInPin = 34; // 接入物理碰撞节点的 ADC 引脚
void setup() {
  Serial.begin(115200);
  delay(1000);
  Serial.println("AFC Hardware State Recorder Initialized.");
}

void loop() {
  int sensorValue = analogRead(analogInPin);
  float voltage = sensorValue * (3.3 / 4095.0); // 转换为模拟电压值

  Serial.print("Physical Collision State Captured -> ADC Raw: ");
  Serial.print(sensorValue);
  Serial.print(" | Voltage Equivalent: ");
  Serial.print(voltage);
  Serial.println(" V");

  delay(500); // 每半秒采样一次状态快照
}
