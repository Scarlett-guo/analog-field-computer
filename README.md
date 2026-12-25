# Analog Field Computer (AFC)
> A Non-Binary, Multi-Dimensional Physical Field Computing Architecture based on Maxwellian Dynamics and Reservoir Computing.

## 🌌 项目愿景 (Vision)
传统硅基二进制（0和1）计算机正在逼近物理极限与能耗墙。本项目旨在抛弃臃肿的数字逻辑门与冯·诺依曼瓶颈，通过**电压 (Voltage)、电磁场 (Electromagnetic Field)、波峰包络 (Wave Peak)** 三个正交的物理维度，利用非线性物理场的自然碰撞、干涉与串扰，实现**“存算一体、流式演化”**的原生多维计算。

---

## ⚙️ 硬件构架与元器件设计 (Hardware Architecture)

### 1. 信号发出器构架 (Multi-dimensional Composite Pulse Generator)
本系统不发射单一的高低电平，而是发射携带复合物理场的脉冲：
* **电压通道**：决定底座电位与能量基底。
* **电磁通道**：通过无源电磁线圈产生实时的磁通量变化。
* **波形/波峰通道**：通过交变调制器塑造脉冲的动态包络。
* *（注：通过运放隔离与施密特比较器判决，可实现多信号并行无串扰输出）*

### 2. 物理场流式演化寄存器 (Physical Field Evolution Register)
* **抛弃传统寄存器**：不使用由晶体管D触发器组成的死板存储单元。
* **物理场共振腔**：信息直接以“电压静电场 + 磁芯磁畴 + 谐振腔驻波”的复合状态存在。
* **存算分离 / 瞬时演化**：计算不通过算术逻辑单元（ALU）加减，而是靠物理场在寄存器内部“自然相撞、畸变”瞬间涌现出计算结果。旁边的无源观测器（State Recorder）只负责抓取当前状态快照并向下流转。

---

## 📊 实验数据与状态空间收敛性 (Simulation & Results)
本项目在软件层进行了从 2 步（64组合）、3 步（512组合）到 6 步（262,144组合）的全景穷举模拟：
* **状态收敛性**：复杂的非线性动力学演化没有导致信号崩塌，而是自动坍缩、聚类成了具有高度规律性的宏观物理特征指纹。
* **实验日志文件**：
  * `experiment_results_4096.txt`：记录了 4 步连续碰撞下的完整 4096 条状态向量映射表。

---

## 🛠️ 代码结构说明 (Repository Structure)
* `core/engine.py`：核心非线性物理场演化引擎。
* `run_octal_simulation.py`：8进制单/双脉冲碰撞互动验证脚本。
* `run_matrix_simulation.py`：多步连续碰撞矩阵全景扫描器。
* `run_hyper_matrix.py`：超大规模全景穷举测试。
* `physical_gates.py`：基于物理场均值衍生的多维原生逻辑门实现。
* `experiment_results_4096.txt`：全景物理模拟结果记录文件。

---

## 📜 开源协议 (License)
本项目采用 **CERN Open Hardware License (CERN OHL)** 与 **MIT License** 双重开源。欢迎全球所有厌倦了二进制内卷的极客共同参与这场底层革命！
