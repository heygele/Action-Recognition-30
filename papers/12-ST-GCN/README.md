[返回目录](../../README.md)　/　[上一篇 InternVideo2](../11-InternVideo2/README.md)　/　[下一篇 2s-AGCN](../13-2s-AGCN/README.md)

# 12　ST-GCN（AAAI 2018）

**只看一个会动的火柴人，能认出他在鼓掌吗？**

## 1. 论文与分类

**Spatial Temporal Graph Convolutional Networks for Skeleton-Based Action Recognition**

Sijie Yan、Yuanjun Xiong、Dahua Lin

[正式发表记录](https://aaai.org/papers/12328-spatial-temporal-graph-convolutional-networks-for-skeleton-based-action-recognition/) / [论文 PDF](https://arxiv.org/pdf/1801.07455) / [作者代码](https://github.com/yysijie/st-gcn)

| [研究任务](../../01-研究任务/README.md) | [输入模态](../../02-输入模态/README.md) | [学习范式](../../03-学习范式/README.md) | [技术路线](../../04-技术路线/README.md) | [应用场景](../../05-应用场景/README.md) |
| --- | --- | --- | --- | --- |
| 单标签识别 | 骨架 | 监督学习 | GCN | 室内人体动作、通用视频 |

[AAAI 正式 PDF](https://ojs.aaai.org/index.php/AAAI/article/download/12328/12187) / [原实现说明](https://github.com/yysijie/st-gcn/blob/master/OLD_README.md) / [网络定义](https://github.com/yysijie/st-gcn/blob/master/net/st_gcn.py#L39-L50) / [数据生成](https://github.com/yysijie/st-gcn/blob/master/tools/ntu_gendata.py)

## 2. 作者想解决什么问题？

把鼓掌视频里的脸、衣服和背景都去掉，只剩一个会动的火柴人。你仍会留意两只手什么时候靠近，又在什么时候分开。作者希望模型一边看同一时刻身体各处的连接，一边看这些位置怎样随时间变化。

## 3. 输入和输出长什么样？

**输入**　NTU 输入为连续三维关节坐标。公开代码使用 N×C×T×V×M，依次是批量、每点特征、时间、关节、人数。预处理最多保留两个人，预留 300 帧。

**输出**　对整段动作给一个类别。16 条 NTU60 样本可从 16×3×300×25×2 变成 16×60。每行是分数，可以用 argmax 选出预测。

> 文件 S001C002P003R002A010 表示第 1 套拍摄设置、2 号相机、3 号参与者、第 2 次重复、第 10 类鼓掌。脚本把类别减一，所以数组标签是 9。NTU 的评测文件命名为 val。

## 4. 数据从哪来，训练和评测怎样分？

### [NTU RGB+D 60](https://github.com/shahroudy/NTURGB-D)

40 名参与者，三台 Kinect v2 同步采集 60 类动作，共 56,880 个原始样本。文件名按设置、相机、人物、重复次数、动作编号排列。每人每帧 25 个三维关节，另有 RGB、深度和红外数据。

| 训练集 | 验证集 | 测试或评测集 |
| --- | --- | --- |
| 跨人 X-Sub 用 20 人共 40,320 段。跨视角 X-View 用相机 2、3 共 37,920 段 | 两套标准协议均未单设验证集 | 跨人留另外 20 人共 16,560 段。跨视角留相机 1 共 18,960 段 |

表中是清洗前的官方数。官方另列出 302 个骨架缺失或不完整的样本。若从 RGB 重新估计姿态或使用深度图，要核实该论文实际过滤了哪些文件。

### [Kinetics-Skeleton](https://github.com/yysijie/st-gcn/blob/master/OLD_README.md)

由 Kinetics-400 的网络视频逐帧提取。OpenPose 估计每人的 18 个关键点。每点储存横坐标、纵坐标和估计置信度。最后一维数值低，可能只是检测器没看清。

| 训练集 | 验证集 | 测试或评测集 |
| --- | --- | --- |
| 沿用 K400 训练划分，原文约 24 万段 | 约 2 万段，常用作报告集 | 本组骨架结果主要来自验证集 |

这里第三个数是置信度，NTU 三维坐标里的第三个数才是深度坐标。两种数组即使形状碰巧一样，也不能直接互换。

## 5. 方法是怎样一步步做出来的？

1. 在同一帧里用骨骼连接关节，在相邻帧里把同一关节对应起来。这样左肘既能收到肩膀和手腕的信息，又能保留沿时间的变化。

2. 以肘为中心，论文将邻域区分为自身、相对靠近身体中心的邻居、相对远离中心的邻居，对三类信息分别学习参数。

3. 各层可学习已有边的重要性。沿时间再做卷积，堆叠不同宽度的模块。论文为 64、128、256 三个阶段，每阶段三块，末端池化汇总。

## 6. 把数据走过的路径画出来

```text
关节坐标
   ↓
输入归一化
   ↓
空间图卷积与时间卷积
   ↓
全局池化
   ↓
256 维表示
   ↓
分类
```

**读代码**　从[作者仓库](https://github.com/yysijie/st-gcn)的 `OLD_README.md 与 net/st_gcn.py` 看起。先读 forward 的五维输入和图矩阵乘法。论文写 9 个模块，公开版 ModuleList 能数出 10 个，复现时要记下选用的版本。

**计算开销与实验设置**　论文实验使用 8 张 TITAN X。官方 tools/ntu_gendata.py 生成数据数组和标签文件，形状与评测分组都可在这里核对。

训练前把第一个样本的动作编号和类别下标打印出来。明明是鼓掌却拿到相邻类别，先排查从 1 到 0 的索引转换。

## 7. 和前人相比，改了哪里？

[H-RNN（CVPR 2015）](https://openaccess.thecvf.com/content_cvpr_2015/papers/Du_Hierarchical_Recurrent_Neural_2015_CVPR_paper.pdf) 预先划分四肢和躯干，分别建模再合并。这篇把关节留作独立节点，沿自然连接共享局部运算，让特征从邻近关节逐步传播。

## 8. 评价指标怎么算？

**视频级 Top-1**　对每个样本取分数最高的动作。准确率 = 最高分等于真值的视频数 ÷ 评测视频总数。两个数据集或两种划分各算各的。

> 算例　有 100 条视频时，常见类 90 条全对，稀有类 10 条全错。按样本算有 90%，先算两类再平均只有 50%。比较两行前先核对分母。

## 9. 实验能说明什么？

[表 3，NTU60 跨人和跨视角，两个数字分别表示 X-Sub 与 X-View](https://arxiv.org/pdf/1801.07455#page=8)

| 比较项 | 论文结果 | 读表条件 |
| --- | --- | --- |
| H-RNN | 59.1% / 64.0% | 历史方法 |
| C-CNN + MTLN | 79.6% / 84.8% | 表中已有工作 |
| ST-GCN | 81.5% / 88.3% | 本文完整模型 |

还可以看 [AAAI 正式版表 1](https://ojs.aaai.org/index.php/AAAI/article/download/12328/12187#page=7) 的 Kinetics 验证对照。时间卷积为 25.1%（本地 arXiv 版同一格写 20.3%），图上把所有邻居统一处理只有 19.3%，按空间位置分组是 29.9%，再学边权到 30.7%。画成图以后，怎么聚合信息仍是关键。AAAI 版第 4.1 节另报 NTU 跨人 39,889 / 16,390，跨视角 37,462 / 18,817。两组均按训练 / 评测排列。本地 arXiv 版给的是上方原始划分，两版差异原因未核清。

## 10. 目前做到了什么程度？

[ProtoGCN 表 1](https://arxiv.org/pdf/2411.18941#page=6) 六路集成在 NTU60 跨人、跨视角为 **93.8%、97.8%**。[Gamba（CVPR 2026）表 1](https://openaccess.thecvf.com/content/CVPR2026/papers/Zhou_Gamba_Mamba-based_graph_convolutional_network_with_dynamic_graph_topology_learning_CVPR_2026_paper.pdf#page=7) 对应 93.4%、97.3%。这是同一数据集和划分下的两个已发表参照。预处理、骨架表示及模型数量可能不同，分数不能分解成某个模块的贡献。

## 11. 还有什么局限，后来怎么改？

**第一点**　左右手的直接连边初值为零，乘上任何学习权重依旧为零。多层网络能绕道传播，单层却不能靠乘法创建新边。[2s-AGCN](../13-2s-AGCN/README.md) 专门增加可学习图和样本相关关系。

**第二点**　先做空间再做时间卷积，异帧的不同关节往往要经过中间节点。[MS-G3D](../14-MS-G3D/README.md) 让窗口内的跨时空节点直接交流。另一个问题是骨架里看不到手握的东西，[PoseC3D](../16-PoseC3D/README.md) 还试了 RGB 与姿态融合。

## 12. 如果自己检查一次

> 待验证的思路　画一张只有肩、肘、腕的三点图，把肩到腕的邻接位置填零。先将它乘一个很大的数，再把另一张可学习关系矩阵加上去。哪一步真正允许新边出现？

## 13. 汇报时可以这样讲

ST-GCN 把骨架变成跨帧相连的图。学边权让模型知道哪些连接重要，但鼓掌时两只手很重要，并不意味着原始图里就有一条手到手的边。

---

数字来自论文或标明的公开清单，未在本地重训。这里给出有出处的对照，不宣称是实时最高分。

本地副本位置为 `paper.pdf`，公开版请点页首 PDF。需要离线阅读时可用[首页的下载脚本](../../README.md#离线阅读)。
