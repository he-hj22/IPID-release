# 图表渲染、汇总制表与交互演示

已生成的 [22 张科研图表](../figures/README.md)可直接查阅。如需从归档数据重新渲染图表、汇总统计表或编译 PDF 文稿，先在仓库根目录安装依赖：

```sh
make setup-presentation
```

## 生成命令

| 命令 | 功能 |
|---|---|
| `make figures` | 基于 Matplotlib、DejaVu Sans 与 Noto Sans CJK SC 生成全部 22 张图表的矢量 PDF 与 300 dpi PNG。[render_figures.py](render_figures.py) 内置统一样式；5 张核心配对图读取 [plots/inputs/sources.csv](plots/inputs/sources.csv)，其余图表流式读取各实验 ZIP 归档。 |
| `make tables` | 读取历史实验 ZIP 归档并在终端输出所选正式 trial 的统计汇总，不调用分配算法仿真器。聚合本地复跑产物须按[输出格式](../reproduction/output-format.md)筛选同批次路径。 |
| `make reports` | 基于现有文稿源文件与已生成插图编译 PDF。 |

重新执行 `make figures` 或 `make reports` 会覆盖同名成品；仿真复现命令（`make reproduce*`）独立于上述展示流水线运行。

## 离线交互演示

在本地浏览器打开 [interactive/index.html](interactive/index.html)，包含理想循环、trial 对比、目的地址负担与时钟粒度四个离线页面。E12 全量重标交互查询页与 32 份重标矩阵归档于独立补充包。
