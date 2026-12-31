# E20　最终预留检验

**同等表预算与相同时钟下，最终预留批效果如何？**

B 使用 2,048 桶，每桶 8 字节。PDRS 使用 256 桶，每桶 64 字节。两者均为 16 KiB，每窗三格且格界相同。冻结规则后使用新的 32 条合成路径。

## 运行

从项目根目录运行以下命令。省略 TRIAL 运行全部预设试次。

```sh
make reproduce EXP=E20 TRIAL=0
```

[实现](run.py) · [专用配置](../../../configs/allocation/E20.yaml) · [共享参数](../../../configs/README.md) · [输入、字段及协议](../../../reproduction/protocols/final-evaluation.md)

新结果写入 `runs/E20_final_evaluation/<时间与随机后缀>/trial-XX/`。主要输出为 observations.jsonl。记录以本次输入为准，不读取历史结果填充新数据。

## 历史参照

潜在冲突率从 14.96588% 降至 12.69960%。32 条路径均下降，平均每条少 118,819 个冲突包。配对差 2.26628 个百分点，95% t 区间为 [2.11239, 2.42017]。

相对降幅为 15.14%。收回与逐键短保护下界差距的 45.58% 使用另一个分母。固定轮转 R 比 PDRS 高 2.62352 个百分点，支持选组顺序对结果有贡献。

[方法与图 F20](../../../docs/allocation/evaluation.md) · [发布结果](../../../results/allocation/E20_final_evaluation/README.md) · [结论索引 C131–C177](../../../reproduction/claims.md)
