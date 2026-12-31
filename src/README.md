# 计算模块

- algorithms 保留基础分配器、热点状态、分组调度和包序差计算。metrics 提供连续窗口、同号前驱及间隔下界。simulator/paired.cpp 暴露配对控制。
- workloads 负责合成负载、匿名链路记录和时序对照。traffic 提供面向流量实验的绑定与统计。theory 包含基线和映射积分。models 负责联合历史模型、符号对照与重标求和。statistics 放置路径级统计函数。
- 编译器输出与缓存写入 .build。Python 和 C++ 均使用离线数组。实验入口统一由 experiments.runner 调度，原始计数按试次写入 runs。
