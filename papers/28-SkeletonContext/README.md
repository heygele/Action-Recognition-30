[返回目录](../../README.md)　/　[上一篇 FROSTER](../27-FROSTER/README.md)　/　[下一篇 Assembly101](../29-Assembly101/README.md)

# 28　SkeletonContext（CVPR 2026）

**骨架看不见杯子，类别文字能给动作补多少线索？**

## 1. 论文与分类

**SkeletonContext: Skeleton-side Context Prompt Learning for Zero-Shot Skeleton-based Action Recognition**

Ning Wang、Tieyue Wu、Naeha Sharif、Farid Boussaid、Guangming Zhu、Lin Mei、Mohammed Bennamoun、Liang Zhang

[正式发表记录](https://openaccess.thecvf.com/content/CVPR2026/html/Wang_SkeletonContext_Skeleton-side_Context_Prompt_Learning_for_Zero-Shot_Skeleton-based_Action_Recognition_CVPR_2026_paper.html) / [论文 PDF](https://openaccess.thecvf.com/content/CVPR2026/papers/Wang_SkeletonContext_Skeleton-side_Context_Prompt_Learning_for_Zero-Shot_Skeleton-based_Action_Recognition_CVPR_2026_paper.pdf) / [作者代码](https://github.com/NingWang2049/skeletoncontext)

| [研究任务](../../01-五维分类/01-研究任务/README.md) | [输入模态](../../01-五维分类/02-输入模态/README.md) | [学习范式](../../01-五维分类/03-学习范式/README.md) | [技术路线](../../01-五维分类/04-技术路线/README.md) | [应用场景](../../01-五维分类/05-应用场景/README.md) |
| --- | --- | --- | --- | --- |
| 开放词汇识别、单标签识别 | 骨架、文本、多模态 | 零样本学习、广义零样本学习 | GCN、视觉语言模型、提示学习 | 室内人体动作 |

## 2. 作者想解决什么问题？

手移到嘴边，骨架里没有杯子，也没有食物。类别名和动作描述能不能帮模型理解这段姿态？作者试着把文字提供的上下文引入骨架表示，同时保留手、头等身体部位的运动线索。

## 3. 输入和输出长什么样？

**输入**　输入包括关节随时间变化的序列，以及每个候选类的语义描述。原文采用在已见类上预训练的 Shift-GCN 和 BERT-base-uncased，每个动作类生成 10 条描述。

**输出**　模型综合上下文和局部身体部位两条线索，预测候选动作。常规零样本只允许输出未见类，广义版本允许所有已见与未见类。

> 假设手中拿的是杯子，文字可以提示喝水时哪些部位往往一起动。它不能证明视频里真的有杯子。分类器利用的是语义先验，这和直接观测物体有区别。

## 4. 数据从哪来，训练和评测怎样分？

### [NTU 的零样本划分](https://github.com/NingWang2049/skeletoncontext)

沿用 NTU 的三维关节文件，再按类别留出训练时完全没标注过的动作。每个类别都有文本描述。这里用类别划分考察模型能否把动作语义迁移给陌生类。

| 训练集 | 验证集 | 测试或评测集 |
| --- | --- | --- |
| NTU60 用 55 或 48 个已见类。NTU120 用 110 或 96 个已见类 | 未另列统一验证类数，按作者引用的 Neuron 配置核查 | 分别留 5、12、10、24 个新类。广义协议还会评价已见类 |

只允许在 5 个新类里挑和允许在全部 60 类中挑，答题难度完全不同。复现要保存类别编号和类别到文本的映射。

## 5. 方法是怎样一步步做出来的？

1. 从类别描述获得上下文，在骨架端加入提示，让动作表示可以利用关节轨迹以外的类别语义。测试时各候选都要有描述，不能偷偷传入当前真值类名。

2. 部位级路径进一步比较动作和局部身体变化的对应关系，避免全身平均后错过手腕这类小范围变化。

3. 广义评测容易偏向已见类。作者沿用校准设置修正已见类分数，再汇合两个分支，候选集和校准参数都影响结果。

## 6. 把数据走过的路径画出来

```text
骨架与动作描述
   ↓
上下文提示 + 身体部位表示
   ↓
分支语义匹配
   ↓
已见类校准
   ↓
汇总
```

**读代码**　从[作者仓库](https://github.com/NingWang2049/skeletoncontext)的 `model 与作者链接的 Neuron` 看起。本仓库提供模型目录，环境、数据、训练和评估需配合 Neuron。两个项目的类别清单必须一致。

**计算开销与实验设置**　第 4.2 节使用 RTX 3090，批量 64，SGD 初始学习率 0.1，第 10、20 轮各缩小为十分之一。

除了权重，还要保存各类描述、类别排序、校准值和划分文件。生成式描述换了版本，实际输入也随之变化。

## 7. 和前人相比，改了哪里？

[Neuron（CVPR 2025）](https://openaccess.thecvf.com/content/CVPR2025/papers/Chen_Neuron_Learning_Context-Aware_Evolving_Representations_for_Zero-Shot_Skeleton_Action_Recognition_CVPR_2025_paper.pdf) 研究骨架与语义的协同表示。这篇进一步把语言产生的上下文提示引向骨架侧。[ProtoGCN](../18-ProtoGCN/README.md) 的原型重建主要服务有标签分类，两篇的目标不同。

## 8. 评价指标怎么算？

**ZSL 准确率、广义协议 S、U 和 H**　ZSL 只在新类中识别新类样本。GZSL 允许同时选择已见和新类，用 S、U 分别记录两组识别率。H = 2 × S × U ÷ (S + U)。

> 算例　如果模型一律猜已见类，U 为 0，H 也为 0。即使单看已见类表现很好，仍然没办法用它识别新动作。

## 9. 实验能说明什么？

[表 1、2，NTU60 留 5 类的零样本与广义零样本](https://openaccess.thecvf.com/content/CVPR2026/papers/Wang_SkeletonContext_Skeleton-side_Context_Prompt_Learning_for_Zero-Shot_Skeleton-based_Action_Recognition_CVPR_2026_paper.pdf#page=6)

| 比较项 | 论文结果 | 读表条件 |
| --- | --- | --- |
| Neuron，广义 | 69.1 / 73.8 / 71.4 | 已见 / 未见 / H，单位 % |
| SkeletonContext，广义 | 78.3 / 76.1 / 77.1 | 同一 55/5 划分 |
| SkeletonContext，常规 | 89.6% | 只从五个新类选 |
| 常规，48/12 划分 | 64.4% | 改为十二个新类 |

论文表格保留一位小数，用显示值反算 H 可能有末位差异，笔记按原表抄录。即使同叫未见类，89.6% 与 76.1% 面对的候选空间也不同。作者另用 PKU-MMD 做随机划分评测。

## 10. 目前做到了什么程度？

[本篇表 1、2](https://openaccess.thecvf.com/content/CVPR2026/papers/Wang_SkeletonContext_Skeleton-side_Context_Prompt_Learning_for_Zero-Shot_Skeleton-based_Action_Recognition_CVPR_2026_paper.pdf#page=6) 的 55/5 固定划分上，常规 ZSL 为 **89.6%**，GZSL 的 H 为 **77.1%**。在 NTU120 的 110/10 划分上，H 是 63.1%，同表 Neuron 仍有 63.3%。这能直接反驳“每种设置都更好”的说法。

## 11. 还有什么局限，后来怎么改？

**第一点**　描述中提到的道具可能根本没出现。删掉物体名称或改写描述后能否保持结果，才能帮助判断模型依赖了哪类语义。

**第二点**　不同未见类集合的难度差异很大。表 3 增加随机划分评估，减少只看固定划分的风险。这项工作较新，当前核验范围内没有确认更晚、同协议且解决上述问题的论文。

## 12. 如果自己检查一次

> 待验证的思路　固定骨架、类别划分和校准参数，只替换每一类文字中的物体词。对已见和未见分别记录变化，并加入同义改写对照，排除单纯改了句式的影响。

## 13. 汇报时可以这样讲

先问模型作答时面前有几张选项卡。五选一和六十选一的数字看着都叫准确率，真正考的能力却不一样。

---

数字来自论文或标明的公开清单，未在本地重训。这里给出有出处的对照，不宣称是实时最高分。

本地副本位置为 `paper.pdf`，公开版请点页首 PDF。需要离线阅读时可用[首页的下载脚本](../../README.md#离线阅读)。
