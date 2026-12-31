# IPID 研究发布版

此仓库呈现三个研究问题。开发仓库独立保留原始证据。按主题维护文档，实验配置取自 configs，保留负结果和样本边界。只用 .venv/bin/python。研究限离线合成与匿名链路时序回放。结果来源见 reproduction，进度见 HANDOFF.md。发布改动按功能单独英文提交。

在仓库根目录运行 make summarize 对应的统计脚本，make traffic、make predictability、make sample 为单路径入口。各脚本已运行，完整 make allocation 留给研究复算。图表用 scientific-figure-making 与 scripts/figures.py；正文改动后用 scripts/reports.py 同步三份 PDF。环境见 reproduction/README.md。重要交付后更新 HANDOFF.md。
