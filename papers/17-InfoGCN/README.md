[返回目录](../../README.md)　/　[上一篇 PoseC3D](../16-PoseC3D/README.md)　/　[下一篇 ProtoGCN](../18-ProtoGCN/README.md)

# 17　InfoGCN（CVPR 2022）

**怎样让模型少记动作以外的细节？**

## 1. 论文与分类

**InfoGCN: Representation Learning for Human Skeleton-Based Action Recognition**

Hyung-gun Chi、Myoung Hoon Ha、Seunggeun Chi、Sang Wan Lee、Qixing Huang、Karthik Ramani

[正式发表记录](https://openaccess.thecvf.com/content/CVPR2022/html/Chi_InfoGCN_Representation_Learning_for_Human_Skeleton-Based_Action_Recognition_CVPR_2022_paper.html) / [论文 PDF](https://openaccess.thecvf.com/content/CVPR2022/papers/Chi_InfoGCN_Representation_Learning_for_Human_Skeleton-Based_Action_Recognition_CVPR_2022_paper.pdf) / [作者代码](https://github.com/stnoah1/infogcn)

| [研究任务](../../01-五维分类/01-研究任务/README.md) | [输入模态](../../01-五维分类/02-输入模态/README.md) | [学习范式](../../01-五维分类/03-学习范式/README.md) | [技术路线](../../01-五维分类/04-技术路线/README.md) | [应用场景](../../01-五维分类/05-应用场景/README.md) |
| --- | --- | --- | --- | --- |
| 单标签识别 | 骨架 | 监督学习 | GCN、双流与多流 | 室内人体动作 |

## 2. 作者想解决什么问题？

同一个挥手动作，有人幅度大、有人速度快。模型既要记住能识别挥手的变化，又不希望被所有个人习惯牵着走。InfoGCN 把问题放到了网络内部，想控制最终表示保留哪些信息。

## 3. 输入和输出长什么样？

**输入**　从骨架构造不同距离的相对关节表示，还可使用其时间差分。每一路都是从同一批人体坐标计算出来的。

**输出**　训练时网络产生隐变量表示和类别分数，分类之外还要约束表示分布。测试时用一个模型或多个模型的分类结果。

> 手腕减去肘部位置描述前臂，手腕相对于距离更远的上游关节则覆盖更长的运动链。同一帧坐标换参照点后，提供的是不同尺度的相对关系。

## 4. 数据从哪来，训练和评测怎样分？

### [NTU RGB+D 60](https://github.com/shahroudy/NTURGB-D)

40 名参与者，三台 Kinect v2 同步采集 60 类动作，共 56,880 个原始样本。文件名按设置、相机、人物、重复次数、动作编号排列。每人每帧 25 个三维关节，另有 RGB、深度和红外数据。

| 训练集 | 验证集 | 测试或评测集 |
| --- | --- | --- |
| 跨人 X-Sub 用 20 人共 40,320 段。跨视角 X-View 用相机 2、3 共 37,920 段 | 两套标准协议均未单设验证集 | 跨人留另外 20 人共 16,560 段。跨视角留相机 1 共 18,960 段 |

表中是清洗前的官方数。官方另列出 302 个骨架缺失或不完整的样本。若从 RGB 重新估计姿态或使用深度图，要核实该论文实际过滤了哪些文件。

### [NTU RGB+D 120](https://github.com/shahroudy/NTURGB-D)

NTU 扩展版，114,480 个原始样本、120 类、106 位参与者和 32 种拍摄设置。一个动作可有多视角记录。举例说，S002 表示第 2 套布置，C002 才是第 2 台相机。

| 训练集 | 验证集 | 测试或评测集 |
| --- | --- | --- |
| 跨人按官方 53 位训练者名单。跨设置 X-Set 用偶数编号的布置 | 官方协议不额外给出统一验证集 | 跨人用其余参与者，跨设置用奇数编号的布置 |

这里考的跨设置比单独换相机包含更多环境改变。官方列出 535 个缺失或不完整的骨架样本，复现时要记录过滤和插值策略。

## 5. 方法是怎样一步步做出来的？

1. 相对位置利用人体层级结构，配合不同距离和运动差分提供多种输入。先分清哪条路来自哪种编码，才看得懂六路集成。

2. 网络根据当前动作上下文计算关节注意力，并与图结构先验结合，让模型调节哪些连接值得关注。

3. 训练目标在分类约束之外，使用基于最大均值差异的分布匹配等项。可以把它理解为同时检查答案和产生答案的内部表示是否符合设计目标。

## 6. 把数据走过的路径画出来

```text
相对关节编码
   ↓
上下文图卷积
   ↓
隐变量与分布约束
   ↓
分类
   ↓
多路分数合并
```

**读代码**　从[作者仓库](https://github.com/stnoah1/infogcn)的 `loss.py、model 与 ensemble.py` 看起。把分类损失、隐变量约束和最后的分数融合分开读。三者作用于不同阶段。

**计算开销与实验设置**　原文使用 RTX A6000。比较六路和八路时，可以先检查融合脚本接受的各路分数文件，再决定缺哪些权重。

相对关节距离、运动差分和集成权重都会影响比较。只保留总分，很难回头解释哪一项起了作用。

## 7. 和前人相比，改了哪里？

[CTR-GCN](../15-CTR-GCN/README.md) 主要研究关节之间的信息路由。InfoGCN 又从输入参照、上下文连接和隐变量约束三个位置着手。想单看哪个设计有效，要去表 3 找逐项加入的行。

## 8. 评价指标怎么算？

**视频级 Top-1**　对每个样本取分数最高的动作。准确率 = 最高分等于真值的视频数 ÷ 评测视频总数。两个数据集或两种划分各算各的。

> 算例　有 100 条视频时，常见类 90 条全对，稀有类 10 条全错。按样本算有 90%，先算两类再平均只有 50%。比较两行前先核对分母。

## 9. 实验能说明什么？

[表 1，NTU120 跨人和跨设置](https://openaccess.thecvf.com/content/CVPR2022/papers/Chi_InfoGCN_Representation_Learning_for_Human_Skeleton-Based_Action_Recognition_CVPR_2022_paper.pdf#page=6)

| 比较项 | 论文结果 | 读表条件 |
| --- | --- | --- |
| 仅关节 | 85.1% / 86.3% | 单路 |
| 关节与骨骼 | 88.5% / 89.7% | 两路 |
| 四路集成 | 89.4% / 90.7% | 四个模型 |
| 六路集成 | 89.8% / 91.2% | 六个模型 |

[补充材料第 6 页表 8](https://openaccess.thecvf.com/content/CVPR2022/supplemental/Chi_InfoGCN_Representation_Learning_CVPR_2022_supplemental.pdf#page=6) 中，NTU120 跨人、位置与运动合并这一列，6 路为 89.8%，8 路 89.6%，16 路 89.2%。这些配置没有随路数持续上涨，表中也没有给出重复训练误差。

## 10. 目前做到了什么程度？

在 NTU120 上，[ProtoGCN 表 1](https://arxiv.org/pdf/2411.18941#page=6) 六路在跨人、跨设置分别为 **90.9%、92.2%**。[Gamba（CVPR 2026）表 1](https://openaccess.thecvf.com/content/CVPR2026/papers/Zhou_Gamba_Mamba-based_graph_convolutional_network_with_dynamic_graph_topology_learning_CVPR_2026_paper.pdf#page=7) 报告 90.1%、91.9%。表中没有统一设备上的同预算复测，不能从准确率推出谁更轻量。

## 11. 还有什么局限，后来怎么改？

**第一点**　不同路都从相同骨架生成，可能共享错误。[ProtoGCN](../18-ProtoGCN/README.md) 也给出二、四、六路结果。比较两个模型时先把路数对齐，再检查每路的定义。

**第二点**　对类内差异做压缩，可能连少数有用的细节也一起弱化。这个担忧需要按动作对检验。[ProtoGCN](../18-ProtoGCN/README.md) 的原型重建和困难类别分组提供了一种观察办法。

## 12. 如果自己检查一次

> 待验证的思路　对照六路和八路，在每个类别上分别算预测分歧和净增正确数。若额外分支与已有分支几乎总是同错，多训练两个模型能提供多少新信息？

## 13. 汇报时可以这样讲

信息瓶颈不等于简单把向量变短。它通过训练目标影响表示，集成用几路则是另一件能直接从表里读出来的事。

---

数字来自论文或标明的公开清单，未在本地重训。这里给出有出处的对照，不宣称是实时最高分。

本地副本位置为 `paper.pdf`，公开版请点页首 PDF。需要离线阅读时可用[首页的下载脚本](../../README.md#离线阅读)。
