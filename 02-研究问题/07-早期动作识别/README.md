[十个研究问题](../README.md)　/　[原五维分类](../../01-五维分类/README.md)

# 07　如何在动作尚未完成时识别它？

手已经碰到杯子，动作正在发生。只给视频开头，要求认出当前动作。若问喝完水之后会不会去洗杯子，就换成了下一动作预测。

| 论文笔记 | 发表 | 这篇回答了什么 | 原文和实现 |
| --- | --- | --- | --- |
| [20 TemPr](../../papers/20-TemPr/README.md) | CVPR 2023 | 从不同时间尺度汇聚前缀信息。回到原论文核对四个观察比例。 | [表 2c](https://arxiv.org/pdf/2204.13340#page=6) / [发表页](https://openaccess.thecvf.com/content/CVPR2023/html/Stergiou_The_Wisdom_of_Crowds_Temporal_Progressive_Attention_for_Early_Action_CVPR_2023_paper.html) / [PDF](https://arxiv.org/pdf/2204.13340) / [代码](https://github.com/alexandrosstergiou/progressive-action-prediction) |
| [37 EAST](../../papers/37-EAST/README.md) | ICLR 2026 | 训练时随机改变切点，同一个模型适应多个观察比例。完整片段只在训练时参与辅助监督。 | [表 2](https://arxiv.org/pdf/2604.18367#page=6) / [发表页](https://proceedings.iclr.cc/paper_files/paper/2026/hash/d56ea595db387181a59d9a33c6036554-Abstract-Conference.html) / [PDF](https://arxiv.org/pdf/2604.18367) / [作者项目页](https://github.com/ivasovic/EAST) |

## 同一动作看到多少才认得出来？

| SSv2 Top-1 | 10% | 30% | 50% | 70% |
| --- | --- | --- | --- | --- |
| TemPr | 20.5% | 28.6% | 41.2% | 47.1% |
| EAST | 25.6% | 34.5% | 49.0% | 59.4% |
| 相差的百分点 | 5.1 | 5.9 | 7.8 | 12.3 |

按四个共同观察点计算，(5.1 + 5.9 + 7.8 + 12.3) ÷ 4 ≈ 7.8 个百分点。[EAST 第 6 至 7 页](https://arxiv.org/pdf/2604.18367#page=6) 逐点差值与此一致，但正文另写的平均提升 28.3 pp 无法从这四列复算。引用时请保留具体观察比例。

## 怎么比较更公平？

新表补充了旧版 TemPr 笔记当时尚未收录的后续比较。两篇下表使用 SSv2 全部 174 类，不能混入 21 类子集。EAST 的 GitHub 目前只核到项目页。

**可以自己验证**　把横轴写成已观察比例，纵轴写成当前动作 Top-1。10% 的两秒动作和 10% 的十秒动作，实际等待时间差了五倍。

[06 未见类别识别](../06-未见类别识别/README.md) / [08 细粒度动作识别](../08-细粒度动作识别/README.md)
