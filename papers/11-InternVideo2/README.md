[返回目录](../../README.md)　/　[上一篇 VideoMAE V2](../10-VideoMAE-V2/README.md)　/　[下一篇 ST-GCN](../12-ST-GCN/README.md)

# 11　InternVideo2（ECCV 2024）

**一个视频模型怎样兼顾动作分类、检索和对话？**

## 1. 论文与分类

**InternVideo2: Scaling Foundation Models for Multimodal Video Understanding**

Yi Wang、Kunchang Li、Xinhao Li、Jiashuo Yu、Yinan He、Chenting Wang、Guo Chen、Baoqi Pei、Ziang Yan、Rongkun Zheng、Jilan Xu、Zun Wang、Yansong Shi、Tianxiang Jiang、Songze Li、Hongjie Zhang、Yifei Huang、Yu Qiao、Yali Wang、Limin Wang

[正式发表记录](https://www.ecva.net/papers/eccv_2024/papers_ECCV/papers/11491.pdf) / [论文 PDF](https://arxiv.org/pdf/2403.15377) / [作者代码](https://github.com/OpenGVLab/InternVideo/tree/main/InternVideo2) / [仓库副本](paper.pdf)

| [研究任务](../../01-五维分类/01-研究任务/README.md) | [输入模态](../../01-五维分类/02-输入模态/README.md) | [学习范式](../../01-五维分类/03-学习范式/README.md) | [技术路线](../../01-五维分类/04-技术路线/README.md) | [应用场景](../../01-五维分类/05-应用场景/README.md) |
| --- | --- | --- | --- | --- |
| 单标签识别、细粒度识别、开放词汇识别 | RGB、音频、文本、多模态 | 自监督学习、视觉语言预训练、迁移学习 | Transformer、视觉语言模型、掩码建模 | 通用视频、人手与物体、第一视角 |

## 2. 作者想解决什么问题？

同一段视频可以用来做动作分类、检索描述或回答问题。读这篇时先把目标缩小到一件事，单独拿出视觉编码器，能不能把一段动作分对？这样就能读懂论文表 2 用的到底是哪一部分模型。

## 3. 输入和输出长什么样？

**输入**　表 2 读 RGB 序列，比较 8 帧和 16 帧、分辨率 224×224 的视觉模型。整个研究还有音频、文字和图像数据，它们在不同阶段承担不同角色。

**输出**　动作分类分支为每个候选类别输出分数。视频和文字对齐时的相似度、对话模型生成的句子，都有各自的评价办法。

> 把 16 帧输入换成 8 帧时，类别数仍为 400 或 174。模型名字里的 1B 和 6B 提示参数规模，不代表输入帧数或类别数。

## 4. 数据从哪来，训练和评测怎样分？

### [Kinetics-400](https://github.com/google-deepmind/kinetics-i3d)

人们上传的 YouTube 短片，覆盖 400 类，典型长度约 10 秒。标注用视频编号、时间区间和动作名定位样本。RGB 帧、光流和估计骨架可以由同一个区间产生。

| 训练集 | 验证集 | 测试或评测集 |
| --- | --- | --- |
| 原始规模约 24 万段 | 约 2 万段，常用来报告论文分数 | 另有官方测试划分，未明确写 test 的验证结果不并入该列 |

下载时部分源视频可能失效，论文版本之间实际样本数有出入。测试一个片段和测试同一视频的多个时间段、多个裁剪，再平均打分，成本差很多。

### [Something-Something V2](https://github.com/MCG-NJU/VideoMAE/blob/main/DATASET.md)

众包拍摄的手物交互短片，共 174 类、220,847 段。标签保留动作关系，具体道具可换成占位符。模型要从运动方向、接触和结果判断类别。

| 训练集 | 验证集 | 测试或评测集 |
| --- | --- | --- |
| 168,913 段 | 24,777 段 | 27,157 段，官方测试标签单独管理 |

读表时先找 SSv2 或 Sth-Sth V2，再找 val 或 test。少样本子集、只看动作前缀和完整视频分类也要分开。

## 5. 方法是怎样一步步做出来的？

1. 第一阶段把视频块的一部分藏起来，让学生根据可见内容学习教师提供的图像和视频表示。作者用这种方式结合空间语义与动态信息。

2. 第二阶段把不同模态的表示对齐，支持用文字检索视频等任务。第三阶段连接语言模型，让视觉上下文参与生成。

3. 现在沿分类分支返回第一阶段。表 2 更新整个视觉模型，表 3 冻结特征提取器另训注意力读出层，这个差别影响需要投入多少下游算力。

## 6. 把数据走过的路径画出来

```text
掩码视频与教师特征
   ↓
视觉编码器
   ↓
分类微调。另一条训练路线继续做跨模态对齐和语言学习
```

**读代码**　从[作者仓库](https://github.com/OpenGVLab/InternVideo/tree/main/InternVideo2)的 `InternVideo2 子项目` 看起。按阶段查看说明，先定位 action recognition 配置。不要把对话模型的输入模板套到单独的视觉编码器。

**计算开销与实验设置**　论文给出的 6B 系列首阶段使用 256 张 A100 训练 18 天。第二阶段和语言对接的成本另算。

用现成权重跑分类、训练一个读出层、重做教师监督是三种不同的复现目标。阅读模型库时要检查文件名里的阶段。

## 7. 和前人相比，改了哪里？

[VideoMAE V2](../10-VideoMAE-V2/README.md) 主要围绕像素重建和规模扩展。InternVideo2 把多种教师信号和分阶段训练整合起来。对动作识别而言，能分离出独立视觉模型很重要，否则难判断成绩来自哪一部分。

## 8. 评价指标怎么算？

**视频级 Top-1**　对每个样本取分数最高的动作。准确率 = 最高分等于真值的视频数 ÷ 评测视频总数。两个数据集或两种划分各算各的。

> 算例　有 100 条视频时，常见类 90 条全对，稀有类 10 条全错。按样本算有 90%，先算两类再平均只有 50%。比较两行前先核对分母。

## 9. 实验能说明什么？

[表 2，第一阶段视觉模型端到端微调，K400 与 SSv2 的 Top-1](https://arxiv.org/pdf/2403.15377#page=7)

| 比较项 | 论文结果 | 读表条件 |
| --- | --- | --- |
| 1B，8 帧 | 91.3% / 77.1% | IV-1.1M |
| 1B，16 帧 | 91.6% / 77.1% | 同组数据 |
| 6B，8 帧 | 91.9% / 77.5% | IV-2M |
| 6B，16 帧 | 92.1% / 77.4% | 同组数据 |

在 6B 下，帧数翻倍时 K400 高 0.2 个百分点，SSv2 反而低 0.1 个。没有多次训练的波动范围，不能判定后者稳定退步。比较 1B 和 6B 时数据规模也跟着变了。

## 10. 目前做到了什么程度？

沿表 2 的 6B 路线，K400 达到 **92.1%**，SSv2 达到 **77.5%**，两者的最高行使用的帧数不同。[InternVideo-Next（CVPR 2026）表 5](https://openaccess.thecvf.com/content/CVPR2026/papers/Wang_InternVideo-Next_Towards_World-Understanding_Video_Models_CVPR_2026_paper.pdf) 将主干冻结，Large 二阶段在 K400、SSv2 分别报告 88.4%、73.0%。要判断主干代际变化，先统一读出层和训练范围。

## 11. 还有什么局限，后来怎么改？

**第一点**　很大的教师和训练数据让其他实验室难以逐项拆解贡献。读 [VideoMAE](../09-VideoMAE/README.md) 的小规模消融更容易看到控制变量如何设置。

**第二点**　完整视频分类可以同时看到动作起点和终点，不能直接回答只有开头时是否可靠。[TemPr](../20-TemPr/README.md) 给出了固定观察比例的另一个问题。后来的 [InternVideo-Next](https://openaccess.thecvf.com/content/CVPR2026/papers/Wang_InternVideo-Next_Towards_World-Understanding_Video_Models_CVPR_2026_paper.pdf) 另报冻结模型的探测结果。

## 12. 如果自己检查一次

> 待验证的思路　先在同一份冻结特征上分别训练线性头和注意力头，再考虑微调整网。若仅更换读出头就有变化，报告结果时要怎样描述主干的能力？

## 13. 汇报时可以这样讲

一篇论文里有很多模型。我要引用的 92.1% 有三个限定，第一阶段的 6B 视觉模型、16 帧输入、K400 端到端微调。

---

数字来自论文或标明的公开清单，未在本地重训。这里给出有出处的对照，不宣称是实时最高分。

[仓库 PDF](paper.pdf) 按 [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) 保留原文，未做修改。[来源与署名](https://arxiv.org/abs/2403.15377)。
