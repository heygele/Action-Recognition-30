[返回目录](../../README.md)　/　[上一篇 TemPr](../20-TemPr/README.md)　/　[下一篇 EPIC-Fusion](../22-EPIC-Fusion/README.md)

# 21　GroupFormer（ICCV 2021）

**同一场排球赛里，谁的动作最能说明全队在做什么？**

## 1. 论文与分类

**GroupFormer: Group Activity Recognition with Clustered Spatial-Temporal Transformer**

Shuaicheng Li、Qianggang Cao、Lingbo Liu、Kunlin Yang、Shinan Liu、Jun Hou、Shuai Yi

[正式发表记录](https://openaccess.thecvf.com/content/ICCV2021/html/Li_GroupFormer_Group_Activity_Recognition_With_Clustered_Spatial-Temporal_Transformer_ICCV_2021_paper.html) / [论文 PDF](https://arxiv.org/pdf/2108.12630) / [作者代码](https://github.com/xueyee/GroupFormer)

| [研究任务](../../01-五维分类/01-研究任务/README.md) | [输入模态](../../01-五维分类/02-输入模态/README.md) | [学习范式](../../01-五维分类/03-学习范式/README.md) | [技术路线](../../01-五维分类/04-技术路线/README.md) | [应用场景](../../01-五维分类/05-应用场景/README.md) |
| --- | --- | --- | --- | --- |
| 群体动作识别、个体动作识别 | RGB、光流、骨架、多模态 | 监督学习 | Transformer、时序关系建模 | 体育运动、群体互动 |

## 2. 作者想解决什么问题？

排球场上同时有人扣球、有人拦网、也有人站着等。哪怕每个人的动作都识别对了，简单数票也可能把人数最多的等待当成全队正在做的事。作者想让模型根据人和人之间的关系判断这一回合发生了什么。

## 3. 输入和输出长什么样？

**输入**　取标注帧附近的视频片段以及人物框，提取每个人的区域特征和整幅画面的上下文。增强版还使用光流或姿态。另一个基准是 Collective Activity。

**输出**　一条输出给每名参与者分配动作，另一条给整段视频分配群体活动。排球任务中的左右队信息属于群体标签。

> 一段里出现 12 名球员时，个人头可产生 12 行各 9 项的分数，群体头只有 1 行 8 项。不能把两种预测混进同一个分母。

## 4. 数据从哪来，训练和评测怎样分？

### [Volleyball](https://arxiv.org/abs/2108.12630)

55 段比赛录像提供 4,830 个标注中心帧。短片围绕中心帧采样，个人有 9 类动作，场上有 8 类活动。群体标签包含左右队和传球、扣球等事件。

| 训练集 | 验证集 | 测试或评测集 |
| --- | --- | --- |
| 3,493 个标注时刻 | 未另报第三个固定子集 | 1,337 个标注时刻 |

同一段里可以有人在起跳、有人在等待。按人物统计的正确数不能直接除以视频段数。还要看测试时人物框从哪里来。

## 5. 方法是怎样一步步做出来的？

1. 先用视觉主干提取特征，从人物区域读出个体表示，群体表示生成器 GRG 提供可更新的整体信息。

2. 把人物关系分组，先处理组内的局部配合，再让不同组之间交换信息。实际分组由特征决定，不能默认学到的组正好对应两支球队。

3. 时空 Transformer 联合更新人和群体的特征，训练中同时使用两层标签。可以观察群体提升时，个人分类是否也改善。

## 6. 把数据走过的路径画出来

```text
片段与人物框
   ↓
人物区域和群体初始特征
   ↓
分组时空交互
   ↓
个人分类 + 群体分类
```

**读代码**　从[作者仓库](https://github.com/xueyee/GroupFormer)的 `config/cluster_tr 与 group` 看起。确认人物区域来源和分支开关，分开找个体、群体两个分类头。多卡脚本里的路径需要改成自己的目录。

**计算开销与实验设置**　论文第 4 节使用 8 张 V100。后续 Bi-Causal 补充材料表 3 将 GroupFormer 列为 81.52M、10.99G。

先看表头有无 Flow 和 Pose，再检查人物框从哪里来。外部姿态网络的成本是否包含在内，会改变速度结论。

## 7. 和前人相比，改了哪里？

[ST-GCN](../12-ST-GCN/README.md) 等模型主要围绕人体内部关节传播信息。这里把交互单位换成人和群体，专门给群体一个可学习的表示，避免靠简单汇总来决定谁最重要。

## 8. 评价指标怎么算？

**群体准确率与个体准确率**　群体分数按场景片段统计，个人分数按带标注的人物统计。两项都取最高分预测，再分别除以自己的样本数。

> 算例　两段各有 4 人，全部 8 人中只认对 6 人，个人准确率 75%。如果两次群体事件都猜对，群体准确率仍是 100%。

## 9. 实验能说明什么？

[表 1，Volleyball，先列群体准确率，再列个人准确率](https://arxiv.org/pdf/2108.12630#page=6)

| 比较项 | 论文结果 | 读表条件 |
| --- | --- | --- |
| Inception-v3 去掉 GRG | 93.4% / 83.2% | 群体 / 个体 |
| Inception-v3 完整 | 94.1% / 83.7% | 同主干 |
| I3D 加光流 | 94.9% / 84.0% | 更换主干与输入 |
| 再加姿态 | 95.7% / 85.6% | 完整多线索版本 |

前两行更适合评价 GRG，群体分数提高 0.7 个百分点，个人提高 0.5 个。把第一行直接减到最后一行，还把更换主干、光流、姿态的影响都算了进去。

## 10. 目前做到了什么程度？

[Bi-Causal（CVPR 2024）表 1](https://openaccess.thecvf.com/content/CVPR2024/papers/Zhang_Bi-Causal_Group_Activity_Recognition_via_Bidirectional_Causality_CVPR_2024_paper.pdf#page=5) 在 Volleyball 上为 **96.1%**。[附录表 3](https://openaccess.thecvf.com/content/CVPR2024/supplemental/Zhang_Bi-Causal_Group_Activity_CVPR_2024_supplemental.pdf#page=5) 同时列出 GroupFormer 的 95.7% 和该方法的 96.1%。使用的姿态输入和主干不同。相差 0.4 个百分点，不能由此判定在所有比赛场景都占优。

## 11. 还有什么局限，后来怎么改？

**第一点**　如果球员框丢了或者身份在帧间混淆，后面的聚类也可能跟着错。[PoseC3D](../16-PoseC3D/README.md) 的多人热图提供另一种表示思路，但它对个体身份的处理方式不同。

**第二点**　球场边界和队员位置可能提供捷径。后来的 [Bi-Causal（CVPR 2024）](https://openaccess.thecvf.com/content/CVPR2024/papers/Zhang_Bi-Causal_Group_Activity_Recognition_via_Bidirectional_Causality_CVPR_2024_paper.pdf) 讨论群体任务中的偏差。仅靠一个完整测试集的高分，无法确认模型主要依据传球配合。

## 12. 如果自己检查一次

> 待验证的思路　先左右翻转同一段视频，并同步互换左右队标签。保持人框和画面对齐，再比较预测是否也切换到另一侧。标签没改对会制造假错误。

## 13. 汇报时可以这样讲

群体动作不能靠人数投票。读表时我会先看去掉群体初始化以后，两种准确率分别发生了什么。

---

数字来自论文或标明的公开清单，未在本地重训。这里给出有出处的对照，不宣称是实时最高分。

本地副本位置为 `paper.pdf`，公开版请点页首 PDF。需要离线阅读时可用[首页的下载脚本](../../README.md#离线阅读)。
