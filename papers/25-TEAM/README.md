[返回目录](../../README.md)　/　[上一篇 TRX](../24-TRX/README.md)　/　[下一篇 ViFi-CLIP](../26-ViFi-CLIP/README.md)

# 25　TEAM（CVPR 2025）

**两个人动作快慢不同，匹配时必须逐帧对齐吗？**

## 1. 论文与分类

**Temporal Alignment-Free Video Matching for Few-shot Action Recognition**

SuBeen Lee、WonJun Moon、Hyun Seok Seong、Jae-Pil Heo

[正式发表记录](https://openaccess.thecvf.com/content/CVPR2025/html/Lee_Temporal_Alignment-Free_Video_Matching_for_Few-shot_Action_Recognition_CVPR_2025_paper.html) / [论文 PDF](https://openaccess.thecvf.com/content/CVPR2025/papers/Lee_Temporal_Alignment-Free_Video_Matching_for_Few-shot_Action_Recognition_CVPR_2025_paper.pdf) / [作者代码](https://github.com/leesb7426/TEAM)

| [研究任务](../../01-五维分类/01-研究任务/README.md) | [输入模态](../../01-五维分类/02-输入模态/README.md) | [学习范式](../../01-五维分类/03-学习范式/README.md) | [技术路线](../../01-五维分类/04-技术路线/README.md) | [应用场景](../../01-五维分类/05-应用场景/README.md) |
| --- | --- | --- | --- | --- |
| 单标签识别、细粒度识别 | RGB | 少样本学习 | Transformer、原型学习、时序关系建模 | 通用视频、人手与物体 |

## 2. 作者想解决什么问题？

两个人同时做开门动作，一个人直接推门，另一个人先停下来找门把手。若固定拿两段视频的第三帧相比，可能碰巧在比较两个完全不同的阶段。TEAM 想让可以比较的内容由模型自己提取。

## 3. 输入和输出长什么样？

**输入**　从每条支持视频和查询视频提取帧特征，用一组可学习的模式向量读取有判别力的内容。还在 SSv2-Small、UCF101 和 HMDB51 上做少样本评估。

**输出**　每条视频被整理成固定数量的模式表示，比较支持与查询的对应模式，给本轮的五个候选类打分。

> 示意地说，一条片有 8 帧，另一条有 16 帧。若两边最后各输出 4 个模式，就能按这 4 个槽位交流。这里的 4 用于讲维度，具体数量看论文图 3。

## 4. 数据从哪来，训练和评测怎样分？

### [Kinetics 少样本划分](https://github.com/tobyperrett/trx/tree/main/splits)

从 Kinetics 挑选动作子集。常见小样本协议用 100 类，每类 100 段。任务采样器先抽类别，再在每类中分别抽示范和待判视频。同一个待判样本不能混进示范集。

| 训练集 | 验证集 | 测试或评测集 |
| --- | --- | --- |
| 64 个训练类，用于学习怎样比较 | 12 个验证类，用来选择超参数 | 24 个测试类，反复从中抽取五分类小任务 |

64、12、24 是类别数。5-way 5-shot 意味着每轮只给 5 个候选类、每类 5 个带标签例子。不同仓库要核对实际 splits 文件和采样规则。

## 5. 方法是怎样一步步做出来的？

1. 模式向量可从整条视频挑选信息，关注位置不必固定在第几帧。动作快慢不同，负责读取某类变化的向量仍有机会找到它。

2. 适应步骤利用当前小任务中不同类别的表示，识别类别间共有的内容，降低它们对分类的影响。

3. 比较时直接利用对应模式，不必给两个视频列出所有帧对。特征提取仍需读帧，省下的是视频间匹配的一部分工作。

## 6. 把数据走过的路径画出来

```text
帧特征
   ↓
可学习模式读取视频
   ↓
去除类别间公共成分
   ↓
对应模式比较
   ↓
任务内分类
```

**读代码**　从[作者仓库](https://github.com/leesb7426/TEAM)的 `splits、model.py 与 run_eval.py` 看起。先确定骨干和每类示范数，找出模式向量的数量。看序列变长后哪一步计算规模保持不变。

**计算开销与实验设置**　表 5 报告 ResNet 版约 32.0M、224 GFLOPs，ViT 版约 87.0M、813 GFLOPs，沿用作者少样本对照口径。

模型使用固定数量的模式并不保证每一项总计算都更少。把提帧特征和支持集到查询集的匹配时间分开计更清楚。

## 7. 和前人相比，改了哪里？

[TRX](../24-TRX/README.md) 显式列举元组，再让查询去匹配。TEAM 将比较单位换成可学习模式，还根据这一轮候选类别调整表示。两种方法对动作顺序保留到什么程度，值得另做反序试验。

## 8. 评价指标怎么算？

**5-way K-shot 任务平均准确率**　每次随机抽 5 个候选动作，每类给 K 条带标签示范。算这一轮查询视频的 Top-1，再对许多随机任务取平均。训练阶段还可以学很多其他类别。

> 算例　五选一随机猜的期望是 20%。每类示范从 1 条改到 5 条会改变可用信息。要比较匹配方法，最好固定相同类别清单、查询样本和随机任务。

## 9. 实验能说明什么？

[表 1，Kinetics 五分类，依次列每类一个示范与五个示范](https://openaccess.thecvf.com/content/CVPR2025/papers/Lee_Temporal_Alignment-Free_Video_Matching_for_Few-shot_Action_Recognition_CVPR_2025_paper.pdf#page=6)

| 比较项 | 论文结果 | 读表条件 |
| --- | --- | --- |
| TRX，ResNet | 63.6% / 85.9% | 表中已有方法 |
| TEAM，ResNet | 75.1% / 88.2% | 相同主干类别 |
| 作者复现 TRX，ViT | 76.8% / 90.4% | 带星号的复现 |
| TEAM，ViT | 83.3% / 92.9% | 视觉 Transformer |

在 ResNet 组，单样本相差 11.5 个百分点，五样本相差 2.3 个。若拿 TEAM 的 ViT 与 TRX 的 ResNet 相减，就混入了骨干差异。严格归因还要核对各自训练策略和预训练。

## 10. 目前做到了什么程度？

[MPL（CVPR 2026）表 2](https://openaccess.thecvf.com/content/CVPR2026/papers/Yang_MPL_Match-guided_Prototype_Learning_for_Few-shot_Action_Recognition_CVPR_2026_paper.pdf#page=7) 在 Kinetics 五选一、每类五个示范的条件下，ResNet-50 报 **89.5%**，使用 CLIP 的 RN50 视觉编码器为 **93.8%**。同一张表中每类一个示范时分别为 77.4% 和 83.7%。比较时要同时固定主干、预训练和任务列表。

## 11. 还有什么局限，后来怎么改？

**第一点**　固定数量的模式遇到一段包含多次短操作的视频，可能略过出现次数最少的一次。原实验主要针对短视频，不能直接推广到任意长度。

**第二点**　去掉各类共有成分可能影响细微动作的辨别。[MPL（CVPR 2026）](https://openaccess.thecvf.com/content/CVPR2026/papers/Yang_MPL_Match-guided_Prototype_Learning_for_Few-shot_Action_Recognition_CVPR_2026_paper.pdf) 从匹配质量改进原型构造，是后续可对照的路线。不同主干和抽样结果要分组记录。

## 12. 如果自己检查一次

> 待验证的思路　把同一动作的准备段复制一遍，主体过程保持原样，检查模式注意力和最终分类变化。再把主体过程倒放，区分模型对时长和方向各有多敏感。

## 13. 汇报时可以这样讲

TEAM 把问题从哪两帧应该对齐，改成两条视频各自能提炼出哪些可比内容。它减少了显式匹配，但还要检验是否漏掉很短的关键动作。

---

数字来自论文或标明的公开清单，未在本地重训。这里给出有出处的对照，不宣称是实时最高分。

本地副本位置为 `paper.pdf`，公开版请点页首 PDF。需要离线阅读时可用[首页的下载脚本](../../README.md#离线阅读)。
