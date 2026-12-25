[研究问题](../../02-研究问题/README.md)　/　[上一篇 CLIP-FSAR](../35-CLIP-FSAR/README.md)　/　[下一篇 EAST](../37-EAST/README.md)

# 36　MPL（CVPR 2026）

**两个示范动作速度不同，直接对第几帧求平均会发生什么？**

## 1. 论文与分类

可从这些问题找到这篇笔记　[05 少样本识别](../../02-研究问题/05-少样本识别/README.md)

**MPL: Match-guided Prototype Learning for Few-shot Action Recognition**

Feng Yang、Jie Zhao、Fulin Luo、Anyong Qin、Tiecheng Song、Yue Zhao、Chenqiang Gao、Junwei Han

[正式发表记录](https://openaccess.thecvf.com/content/CVPR2026/html/Yang_MPL_Match-guided_Prototype_Learning_for_Few-shot_Action_Recognition_CVPR_2026_paper.html) / [论文 PDF](https://openaccess.thecvf.com/content/CVPR2026/papers/Yang_MPL_Match-guided_Prototype_Learning_for_Few-shot_Action_Recognition_CVPR_2026_paper.pdf) / [作者代码](https://github.com/jayzh-research/MPL-FSAR)

| 研究任务 | 输入模态 | 学习范式 | 技术路线 | 应用场景 |
| --- | --- | --- | --- | --- |
| 少样本动作识别 | RGB | 少样本学习 | 原型学习、时序匹配 | 通用视频、人手与物体 |

## 2. 作者想解决什么问题？

同样是推门，一段视频第一秒就推了，另一段还在找门把手。如果把两段的对应帧直接平均，关键姿态可能被稀释。作者希望在生成类别原型之前，先看查询视频与每条示范究竟在哪里相似。

## 3. 输入和输出长什么样？

**输入**　支持集里每个动作有一条或多条示范，每条视频取 8 帧。查询视频没有标签。

**输出**　查询视频对应五个候选类别的匹配分数。表 2 的 CLIP 设置只用视觉编码器。

> 同一个开门示范，和不同查询视频最相像的时刻可能不同。本文允许查询参与生成用于这一次比较的类别表示。

## 4. 数据从哪来，训练和评测怎样分？

### [Kinetics 少样本划分](https://github.com/tobyperrett/trx/tree/main/splits)

从 Kinetics 挑选动作子集。常见小样本协议用 100 类，每类 100 段。任务采样器先抽类别，再在每类中分别抽示范和待判视频。同一个待判样本不能混进示范集。

| 训练集 | 验证集 | 测试或评测集 |
| --- | --- | --- |
| 64 个训练类，用于学习怎样比较 | 12 个验证类，用来选择超参数 | 24 个测试类，反复从中抽取五分类小任务 |

64、12、24 是类别数。5-way 5-shot 意味着每轮只给 5 个候选类、每类 5 个带标签例子。不同仓库要核对实际 splits 文件和采样规则。

## 5. 方法是怎样一步步做出来的？

1. E-Match 先比较查询与支持帧，再利用能对上的查询语义增强相应类别的表示。这样，生成原型时已经知道后面准备怎么比较。

2. K-Match 在帧级匹配中挖掘关键时刻，让少数有区分力的动作片段参与更精细的比较。

3. 每类有多条示范时，跨样本注意力聚合器 CSA 在邻近时刻寻找共同模式。它允许不同示范的动作进度有小幅偏差。

## 6. 把数据走过的路径画出来

```text
示范与查询抽帧
   ↓
视觉编码器
   ↓
预匹配帧对
   ↓
利用对应关系调整原型并挑选关键帧
   ↓
多示范聚合与分类
```

**读代码**　从[作者仓库](https://github.com/jayzh-research/MPL-FSAR)的 `runs/run.py` 看起。从 configs/projects/MPL/kinetics100 的配置进入 models，跟踪查询与支持视频之间匹配矩阵的两条轴。

**计算开销与实验设置**　第 4 节每段均匀采 8 帧，分别用 ImageNet 和 CLIP 预训练的 ResNet-50，评测平均 10,000 个随机任务。

复查门槛中等。保留支持集的顺序与抽样记录。样本数增多，匹配矩阵和跨示范聚合也要重新计时。

## 7. 和前人相比，改了哪里？

[CLIP-FSAR](../35-CLIP-FSAR/README.md) 借助动作名称来补充示范。MPL 把线索换成查询与支持视频自身的对应关系。读消融时把单示范下的两种匹配和多示范下的聚合分开，能看出设计分别针对什么条件。

## 8. 评价指标怎么算？

**5-way K-shot 任务平均准确率**　每次随机抽 5 个候选动作，每类给 K 条带标签示范。算这一轮查询视频的 Top-1，再对许多随机任务取平均。训练阶段还可以学很多其他类别。

> 算例　五选一随机猜的期望是 20%。每类示范从 1 条改到 5 条会改变可用信息。要比较匹配方法，最好固定相同类别清单、查询样本和随机任务。

## 9. 实验能说明什么？

[表 2 和表 4，Kinetics 的五分类少样本评测](https://openaccess.thecvf.com/content/CVPR2026/papers/Yang_MPL_Match-guided_Prototype_Learning_for_Few-shot_Action_Recognition_CVPR_2026_paper.pdf#page=7)

| 比较项 | 论文结果 | 读表条件 |
| --- | --- | --- |
| 表 2，ResNet-50 | 77.4% / 89.5% | 1-shot / 5-shot |
| 表 2，CLIP-RN50 | 83.7% / 93.8% | 1-shot / 5-shot，仅视觉 |
| 表 4，直接平均 | 84.7% / 88.0% | 3-shot / 5-shot |
| 表 4，CSA 聚合 | 86.2% / 89.5% | 3-shot / 5-shot |

表 4 中，改变多示范聚合方式，两档都高 1.5 个百分点。表 2 的 93.8% 还用到了不同预训练权重。另一个值得留意的地方是，表 2 的 1-shot 为 77.4%，表 3 的完整消融行为 77.1%，此处按各表原值保留。

## 10. 目前做到了什么程度？

[表 2](https://openaccess.thecvf.com/content/CVPR2026/papers/Yang_MPL_Match-guided_Prototype_Learning_for_Few-shot_Action_Recognition_CVPR_2026_paper.pdf#page=7) 的同列对照中，CLIP-RN50 仅视觉版的 CLIP-FSAR 为 82.2% / 91.2%，MPL 为 83.7% / 93.8%。[TEAM](../25-TEAM/README.md) 另有不同主干的成绩，核对训练方式以后再比。

## 11. 还有什么局限，后来怎么改？

**第一点**　匹配到的也可能是相同道具或场景。表 2 的 SSv2 一样本设置下，CLIP-RN50 组的 MPL 为 40.1%，CLIP-FSAR 为 40.3%。Kinetics 上的优势没有在这一列重复出现。

**第二点**　邻近窗口未必能处理特别长的停顿。[表 5](https://openaccess.thecvf.com/content/CVPR2026/papers/Yang_MPL_Match-guided_Prototype_Learning_for_Few-shot_Action_Recognition_CVPR_2026_paper.pdf#page=7) 比较窗口大小，但没有单独按速度差分组。暂未核实后续工作在相同条件下解决了这个问题。

## 12. 如果自己检查一次

> 待验证的思路　把同一批示范中的停顿延长，保持查询不动。比较平均聚合与 CSA 的掉分幅度，同时查看匹配峰值是否还落在手接触门把手的位置。

## 13. 汇报时可以这样讲

这篇先找出两条视频里能对上的动作，再决定每个类别该用什么来代表。要证明跨示范聚合有用，我会直接展示表 4。

---

数字来自论文或标明的公开清单，未在本地重训。这里给出有出处的对照，不宣称是实时最高分。

本地副本位置为 `paper.pdf`，公开版请点页首 PDF。需要离线阅读时可用[首页的下载脚本](../../README.md#离线阅读)。
