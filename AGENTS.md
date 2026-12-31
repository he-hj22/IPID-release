# IPID 研究发布版

此仓库呈现三个研究问题。开发仓库独立保留原始证据。按主题维护文档，保留负结果、样本边界与数据来源。只用 .venv/bin/python，研究限离线合成与匿名链路时序回放。发布改动按功能单独英文提交。

使用 configs 的共享字段和各实验覆盖项，入口由 reproduction/experiment-index.csv 注册。参考 reproduction/README.md。已运行 make plan EXP=all、make reproduce EXP=E01 和 E10 的单试次，未整组复跑。实验不做展示处理。用 scientific-figure-making 与 visualization/render_figures.py 绘图。修改章节后用 scripts/reports.py 生成四版文稿。历史表仅按需读取，禁止改写。重要交付后更新 HANDOFF.md。
