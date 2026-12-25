[返回目录](../../README.md)　/　[上一篇 Assembly101](../29-Assembly101/README.md)

# 30　CPR-Coach（CVPR 2024）

**只见过一次犯一个错的示范，能找出同时出现的两种错误吗？**

## 1. 论文与分类

**CPR-Coach: Recognizing Composite Error Actions based on Single-class Training**

Shunli Wang、Shuaibing Wang、Dingkang Yang、Mingcheng Li、Haopeng Kuang、Xiao Zhao、Liuzhen Su、Peng Zhai、Lihua Zhang

[正式发表记录](https://openaccess.thecvf.com/content/CVPR2024/html/Wang_CPR-Coach_Recognizing_Composite_Error_Actions_based_on_Single-class_Training_CVPR_2024_paper.html) / [论文 PDF](https://openaccess.thecvf.com/content/CVPR2024/papers/Wang_CPR-Coach_Recognizing_Composite_Error_Actions_based_on_Single-class_Training_CVPR_2024_paper.pdf) / [作者代码](https://github.com/Shunli-Wang/CPR-Coach/tree/main/code)

| [研究任务](../../01-五维分类/01-研究任务/README.md) | [输入模态](../../01-五维分类/02-输入模态/README.md) | [学习范式](../../01-五维分类/03-学习范式/README.md) | [技术路线](../../01-五维分类/04-技术路线/README.md) | [应用场景](../../01-五维分类/05-应用场景/README.md) |
| --- | --- | --- | --- | --- |
| 多标签识别、细粒度识别、组合动作识别 | RGB、骨架、光流、多模态 | 监督学习、组合泛化 | 特征融合、2D CNN、GCN | 医学技能训练 |

[作者项目主页](https://github.com/Shunli-Wang/CPR-Coach) 的统计与原文不同，笔记直接链接实际的 code 子目录。

## 2. 作者想解决什么问题？

一段技能训练录像里可能同时出现两种错误。实际标注时，收齐所有错误组合要比收集单项困难得多。作者问，能否只用分开录制的单错视频，训练出能在同一条视频里指出多个问题的分类器？

## 3. 输入和输出长什么样？

**输入**　训练时从 Set-1 取两条单项视频的特征，来自 RGB 或骨架等骨干。测试时只有一条真实的复合错误视频。论文比较 TSN、TSM、ST-GCN 等不同特征来源。

**输出**　给每个错误类别一个分数，允许多个标签同时为真。Set-2 的 74 指观察到的组合类型，不能把它当作 74 选 1 的普通分类。

> 假设三个候选错误为甲、乙、丙。单项标签可写为 [1,0,0] 和 [0,1,0]，合成训练目标可以同时启用前两项。这个例子只解释多标签编码。

## 4. 数据从哪来，训练和评测怎样分？

### [CPR-Coach](https://github.com/Shunli-Wang/CPR-Coach)

四个机位记录 12 名参与者在模拟训练中的动作，标注含正确动作、单项错误和多项错误组合。可使用 RGB、光流、姿态等输入。这里讨论视频分类实验，不提供操作指导。

| 训练集 | 验证集 | 测试或评测集 |
| --- | --- | --- |
| 组合识别实验用 Set-1，含 1 种正确动作和 13 种单错 | 该跨集合实验未给出统一的第三份验证清单 | Set-2 有 74 种复合错误组合，同一视频允许多个标签 |

原论文表 2 写 5,664 条视频，作者仓库统计表写 4,544 条。两个版本的差异尚未核清，不能靠猜测补上每个集合的样本量。

## 5. 方法是怎样一步步做出来的？

1. 先把视频变成特征，再在特征空间模拟不同错误一起出现的情况。这样不用人为把两段原始视频逐像素叠加。

2. 论文考察全连接、注意力等实现，以及不同聚合方式。表 5 选择 ImagineNet-FC 和直接迁移做对照，表 7 另有聚合实验。

3. 训练看两份特征，推理只有一份。第 4.3 节说明作者复制同一测试特征填入两个位置，不能拿第二条带答案的示范帮忙。

## 6. 把数据走过的路径画出来

```text
单错片段
   ↓
两组视频特征
   ↓
ImagineNet 学习组合
   ↓
多标签监督
   ↓
单条复合视频评测
```

**读代码**　从[作者仓库](https://github.com/Shunli-Wang/CPR-Coach/tree/main/code)的 `code 目录里的 ImagineNet` 看起。作者提供特征与评估示例。先核对示例特征所用的骨干，公开示例不含论文所有骨干的特征。

**计算开销与实验设置**　第 5 节用到 NVIDIA A800。作者代码提供部分预提特征和 ImagineNet-FC 的评估入口，无法据此覆盖论文的每一个骨干。

先核实当前例子对应哪组特征和数据清单。面对原文与作者 README 不同的视频总数，应按文件版本分别报告。

## 7. 和前人相比，改了哪里？

[TSM](../06-TSM/README.md) 和 [ST-GCN](../12-ST-GCN/README.md) 原本都可以做普通分类。这里把它们当作可更换的特征源，主要改动是怎样利用单项监督构造组合训练任务。判断效果时必须固定骨干。

## 8. 评价指标怎么算？

**多标签 mAP 与 MMIT-mAP**　按类别算 AP 时，固定一个错误类别，把所有样本按置信度从高到低排列，对真正命中位置的精确率求平均。各类 AP 再平均得到 mAP。MMIT-mAP 则在每个样本内部排标签再按样本平均。

> 算例　对某类错误，若仅有的两条正例排第 1 和第 3，常用非插值 AP 为 (1 + 2/3) ÷ 2，约 0.8333。0.70 的 mAP 不能读成七成视频的全部标签都猜对。

## 9. 实验能说明什么？

[表 5，Set-1 训练、Set-2 测试，按错误类别平均的 mAP](https://openaccess.thecvf.com/content/CVPR2024/papers/Wang_CPR-Coach_Recognizing_Composite_Error_Actions_based_on_Single-class_Training_CVPR_2024_paper.pdf#page=7)

| 比较项 | 论文结果 | 读表条件 |
| --- | --- | --- |
| TSN 直接迁移 → 加 FC | 0.5598 → 0.6259 | 同一输入骨干 |
| TSM 直接迁移 → 加 FC | 0.5662 → 0.7053 | 同一输入骨干 |
| ST-GCN 直接迁移 → 加 FC | 0.5776 → 0.6404 | 姿态输入 |

TSM 的 mAP 增加 0.1391，也就是换成百分制后的 13.91 个百分点。同期 mmit mAP 是 0.6618 到 0.7566，平均对象不同。仓库示例用部分特征，不能把示例输出当作表 5 全部复现。

## 10. 目前做到了什么程度？

在这个训练和测试划分下，[表 8](https://openaccess.thecvf.com/content/CVPR2024/papers/Wang_CPR-Coach_Recognizing_Composite_Error_Actions_based_on_Single-class_Training_CVPR_2024_paper.pdf#page=8) 的 RGB 与骨架跨注意力版本给出 **0.7110 mAP**。论文还用 187 条额外训练场景视频做初步检查。未核实到新的同协议结果，这里的分数只说明该视频分类任务的表现。

## 11. 还有什么局限，后来怎么改？

**第一点**　两条独立视频生成的特征组合，未必表现同一个人同时出现两项偏差时的相互作用。作者用真实 Set-2 评测缓解了只在合成数据上验证的问题。

**第二点**　参与者、模拟设备和摄像机数量有限。作者图 7 比较不同视角组合，本次未核实到相同跨集合协议下解决跨场地泛化的后续顶会结果。研究分数也不能直接解释为实际技能评定的可靠性。

## 12. 如果自己检查一次

> 待验证的思路　固定特征提取器和参与者划分，按同时出现的标签数分组，分别计算每类 AP。再把同一事件的不同视角放在同一侧，排查重复录像带来的偏差。

## 13. 汇报时可以这样讲

这篇最重要的变化是答案从一个类别变成一组标签。比较之前要先确认训练见过哪些组合，以及最后的平均是在类别之间还是视频之间做的。

---

数字来自论文或标明的公开清单，未在本地重训。这里给出有出处的对照，不宣称是实时最高分。

本地副本位置为 `paper.pdf`，公开版请点页首 PDF。需要离线阅读时可用[首页的下载脚本](../../README.md#离线阅读)。
