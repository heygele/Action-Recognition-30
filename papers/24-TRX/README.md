[返回目录](../../README.md)　/　[上一篇 SimMMDG](../23-SimMMDG/README.md)　/　[下一篇 TEAM](../25-TEAM/README.md)

# 24　TRX（CVPR 2021）

**每类只有五条示范，应该拿哪几帧来比？**

## 1. 论文与分类

**Temporal-Relational CrossTransformers for Few-Shot Action Recognition**

Toby Perrett、Alessandro Masullo、Tilo Burghardt、Majid Mirmehdi、Dima Damen

[正式发表记录](https://openaccess.thecvf.com/content/CVPR2021/html/Perrett_Temporal-Relational_CrossTransformers_for_Few-Shot_Action_Recognition_CVPR_2021_paper.html) / [论文 PDF](https://arxiv.org/pdf/2101.06184) / [作者代码](https://github.com/tobyperrett/trx) / [仓库副本](paper.pdf)

| [研究任务](../../01-五维分类/01-研究任务/README.md) | [输入模态](../../01-五维分类/02-输入模态/README.md) | [学习范式](../../01-五维分类/03-学习范式/README.md) | [技术路线](../../01-五维分类/04-技术路线/README.md) | [应用场景](../../01-五维分类/05-应用场景/README.md) |
| --- | --- | --- | --- | --- |
| 单标签识别、细粒度识别 | RGB | 少样本学习 | 2D CNN、Transformer、原型学习 | 通用视频、人手与物体 |

## 2. 作者想解决什么问题？

要教模型认一个从没参加过训练的动作，现在每类只能拿出五条示范。五个人做得有快有慢，有的人还把手挡住了。能不能先看看要判断的这条视频，再决定参考哪些示范片段？

## 3. 输入和输出长什么样？

**输入**　一次任务提供有标签的支持集和待分类的查询视频。每条视频常取 8 帧，先抽出二维外观特征，再组成有时间先后的二元组和三元组。

**输出**　为当前查询、当前候选类生成有针对性的类表示，用查询与各表示间的距离决定属于哪一类。还在 SSv2、HMDB51、UCF101 等少样本设置评估。

> 5-way 5-shot 一共 25 条带标签示范。8 帧能形成 28 个二元组和 56 个三元组，合计 84 组。视频数和帧组数在不同维度上增长。

## 4. 数据从哪来，训练和评测怎样分？

### [Kinetics 少样本划分](https://github.com/tobyperrett/trx/tree/main/splits)

从 Kinetics 挑选动作子集。常见小样本协议用 100 类，每类 100 段。任务采样器先抽类别，再在每类中分别抽示范和待判视频。同一个待判样本不能混进示范集。

| 训练集 | 验证集 | 测试或评测集 |
| --- | --- | --- |
| 64 个训练类，用于学习怎样比较 | 12 个验证类，用来选择超参数 | 24 个测试类，反复从中抽取五分类小任务 |

64、12、24 是类别数。5-way 5-shot 意味着每轮只给 5 个候选类、每类 5 个带标签例子。不同仓库要核对实际 splits 文件和采样规则。

## 5. 方法是怎样一步步做出来的？

1. 帧特征加上位置编码，再挑选先后有序的若干帧组成元组。二元组描述一次变化，三元组还可能包含中间的接触状态。

2. 查询元组去每个候选类的全部示范中找相关的元组。注意力权重大，说明这一部分示范对当前查询的表示贡献更高。

3. 同一类别换一条查询，就能得到另一套加权表示。分别比较不同长度的元组，再合并距离，选最相近的候选。

## 6. 把数据走过的路径画出来

```text
支持和查询帧
   ↓
构造有序元组
   ↓
查询对支持做交叉注意力
   ↓
类原型
   ↓
距离分类
```

**读代码**　从[作者仓库](https://github.com/tobyperrett/trx)的 `splits、video_reader.py 与 model.py` 看起。先查当前任务中哪些视频给了答案，哪些需要预测。再在模型中追踪帧组索引和每一类的表示。

**计算开销与实验设置**　第 4.1 节使用 4 张 2080 Ti。表 4 专门分析保留帧组比例对显存和识别的影响。

每轮示范数从 1 变为 5，待比较的支持特征也会增多。只记录一段视频的编码耗时，不能说明整个少样本任务有多快。

## 7. 和前人相比，改了哪里？

[TRN](../04-TRN/README.md) 用帧关系完成固定类别分类。TRX 借用有序帧组，把分类变成和少量示范的比较。类别原型随查询改变，减少所有示范一律平均带来的稀释。

## 8. 评价指标怎么算？

**5-way K-shot 任务平均准确率**　每次随机抽 5 个候选动作，每类给 K 条带标签示范。算这一轮查询视频的 Top-1，再对许多随机任务取平均。训练阶段还可以学很多其他类别。

> 算例　五选一随机猜的期望是 20%。每类示范从 1 条改到 5 条会改变可用信息。要比较匹配方法，最好固定相同类别清单、查询样本和随机任务。

## 9. 实验能说明什么？

[表 1，5-way 5-shot，10,000 个随机任务上的平均准确率](https://arxiv.org/pdf/2101.06184#page=5)

| 比较项 | 论文结果 | 读表条件 |
| --- | --- | --- |
| Kinetics | 85.9% | 标准少样本子集 |
| SSv2 小样本划分 | 59.1% | 表 1 标有 † 的列 |
| SSv2 另一划分 | 64.6% | 星号列 |
| UCF101 / HMDB51 | 96.1% / 75.6% | 各自的少样本协议 |

59.1 和 64.6 来自同一个方法、两套划分。后一套训练时每类有更多视频。表 2 的帧组消融中，二元加三元在 Kinetics 为 85.9%，再加四元为 85.3%。组合更多没有保证成绩更高。

## 10. 目前做到了什么程度？

[MPL（CVPR 2026）表 2](https://openaccess.thecvf.com/content/CVPR2026/papers/Yang_MPL_Match-guided_Prototype_Learning_for_Few-shot_Action_Recognition_CVPR_2026_paper.pdf#page=7) 在 Kinetics 五选一、每类五个示范的条件下，ResNet-50 报 **89.5%**，使用 CLIP 的 RN50 视觉编码器为 **93.8%**。同一张表中每类一个示范时分别为 77.4% 和 83.7%。比较时要同时固定主干、预训练和任务列表。

## 11. 还有什么局限，后来怎么改？

**第一点**　帧数增加时元组数量组合式增长。[TEAM](../25-TEAM/README.md) 转而提取固定数量的模式向量，用较短的表示比较不同视频。

**第二点**　如果所有示范都在同一场地，注意力也可能对上地板而非脚步。后来的 [MPL（CVPR 2026）](https://openaccess.thecvf.com/content/CVPR2026/papers/Yang_MPL_Match-guided_Prototype_Learning_for_Few-shot_Action_Recognition_CVPR_2026_paper.pdf) 研究匹配引导的原型构建，仍需另用背景对照检查模型看了什么。

---

数字来自论文或标明的公开清单，未在本地重训。这里给出有出处的对照，不宣称是实时最高分。

[仓库 PDF](paper.pdf) 按 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) 保留原文，未做修改。[来源与署名](https://arxiv.org/abs/2101.06184)。
