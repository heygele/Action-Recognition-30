[研究问题](../../02-研究问题/README.md)　/　[上一篇 InternVideo-Next](../31-InternVideo-Next/README.md)　/　[下一篇 SkateFormer](../33-SkateFormer/README.md)

# 32　VideoMamba（ECCV 2024）

**一段做早餐的视频有好几分钟。模型能不能一直记住前面做过的事？**

## 1. 论文与分类

可从这些问题找到这篇笔记　[02 长时动作变化](../../02-研究问题/02-长时动作变化/README.md) / [10 计算成本](../../02-研究问题/10-计算成本/README.md)

**VideoMamba: State Space Model for Efficient Video Understanding**

Kunchang Li、Xinhao Li、Yi Wang、Yinan He、Yali Wang、Limin Wang、Yu Qiao

[正式发表记录](https://www.ecva.net/papers/eccv_2024/papers_ECCV/papers/03773.pdf) / [论文 PDF](https://arxiv.org/pdf/2403.06977) / [作者代码](https://github.com/OpenGVLab/VideoMamba) / [仓库副本](paper.pdf)

| 研究任务 | 输入模态 | 学习范式 | 技术路线 | 应用场景 |
| --- | --- | --- | --- | --- |
| 单标签识别、长视频动作识别 | RGB | 监督学习、自监督学习 | 状态空间模型、掩码建模 | 操作教学、厨房操作 |

同年另有题名相近的工作。此处指 Kunchang Li 等人的 ECCV 论文，源码来自 OpenGVLab。

## 2. 作者想解决什么问题？

看几秒切菜，可能认得出切这个动作。但要判断整段教学视频是在做哪道菜，还得参考前后出现的步骤。作者想在帧数增加时控制计算增长，让长视频也能直接训练。本文同时做短动作和长视频任务，这里取长视频分类部分。

## 3. 输入和输出长什么样？

**输入**　从整条教学视频采样的 RGB 帧，表 6 比较 32 帧和 64 帧。

**输出**　整段视频所属任务的类别。每个操作的开始和结束时间不在这一列里。

> 把 2 分钟的视频压成 32 帧，平均约 3.75 秒才有一帧。即使模型能记很久，短促的动作也可能根本没被采到。

## 4. 数据从哪来，训练和评测怎样分？

### [COIN](https://openaccess.thecvf.com/content_CVPR_2019/papers/Tang_COIN_A_Large-Scale_Dataset_for_Comprehensive_Instructional_Video_Analysis_CVPR_2019_paper.pdf)

从 YouTube 收集的 11,827 条教学视频，跨 12 个领域，共 180 项任务。整条视频有任务名，里面的步骤还有时间区间和步骤标签。

| 训练集 | 验证集 | 测试或评测集 |
| --- | --- | --- |
| 9,030 条视频 | 原始划分没有另列统一验证集 | 2,797 条视频 |

这里用整条视频的任务标签算准确率。步骤定位另需起止时刻，不能和整段任务分类混算。

## 5. 方法是怎样一步步做出来的？

1. 先将视频切成小块，加入空间和时间位置信息。作者比较多种扫描次序，采用先排完一帧的空间块，再排下一帧的方案。

2. 状态空间层读取序列时不断更新一份状态，决定保留哪些内容。双向扫描让同一位置同时参考前面和后面的信息，主要序列运算量随长度线性增长。

3. 最后读出分类标记，映射到任务类别。表 6 还对照了是否先做掩码预训练，带 † 的行要单独看。

## 6. 把数据走过的路径画出来

```text
长视频抽帧
   ↓
三维分块和时空位置编码
   ↓
逐帧排列图像块
   ↓
双向状态空间层
   ↓
分类标记
   ↓
整段任务
```

**读代码**　从[作者仓库](https://github.com/OpenGVLab/VideoMamba)的 `videomamba/` 看起。按作者首页的 Long-term Video Understanding 进入 video_sm 对应的脚本和模型，留意帧数以及预训练权重。

**计算开销与实验设置**　表 1 的 Ti、S、M 分别约 7M、26M、74M 参数。图 1 的速度测量用 A100 80GB，批大小为 128，不能当作单条视频延迟。

复查门槛较高。先检查 causal-conv1d 和 mamba 扩展与本机环境是否兼容，再确认拿到长视频对应的数据清单。

## 7. 和前人相比，改了哪里？

有些长视频方法先离线提特征，再训练一个网络整合时间。VideoMamba 直接从采样帧到标签一起优化。与 [Video Swin](../08-Video-Swin/README.md) 这类注意力网络相比，长距离信息通过扫描状态传递，不必显式构造所有位置两两之间的注意力矩阵。

## 8. 评价指标怎么算？

**视频级 Top-1**　对每个样本取分数最高的动作。准确率 = 最高分等于真值的视频数 ÷ 评测视频总数。两个数据集或两种划分各算各的。

> 算例　有 100 条视频时，常见类 90 条全对，稀有类 10 条全错。按样本算有 90%，先算两类再平均只有 50%。比较两行前先核对分母。

## 9. 实验能说明什么？

[表 6，COIN 的整段任务分类，K400 预训练](https://arxiv.org/pdf/2403.06977#page=13)

| 比较项 | 论文结果 | 读表条件 |
| --- | --- | --- |
| VideoMamba-S，32 → 64 帧 | 88.4% → 88.7% | COIN，普通预训练组 |
| VideoMamba-M，32 → 64 帧 | 88.3% → 89.5% | COIN，同组 |
| VideoMamba-M†，32 → 64 帧 | 89.6% → 90.4% | COIN，含掩码预训练 |

普通 M 版增加采样后提升 1.2 个百分点。固定在 32 帧，换预训练方式也能提升 1.3 个百分点。讨论更多帧的作用时，至少要保证模型和预训练相同。

## 10. 目前做到了什么程度？

[InternVideo-Next](../31-InternVideo-Next/README.md) 的[表 5](https://openaccess.thecvf.com/content/CVPR2026/papers/Wang_InternVideo-Next_Towards_World-Understanding_Video_Models_CVPR_2026_paper.pdf#page=6) 后来在 COIN 报告 93.6%，采用冻结 Large 主干和可训练的注意力头。两篇都给整段任务分类成绩，训练数据、主干和读出方式不同，不能据此判断扫描和注意力谁更适合长时记忆。

## 11. 还有什么局限，后来怎么改？

**第一点**　整段标签允许利用固定场景或工具猜答案。[TIM](../39-TIM/README.md) 进一步要求对指定时间区间给答案，能检查模型是否关注了指定时段。它与本文同年，解决的时间尺度不同。

**第二点**　双向扫描能看到后面的帧，直接部署在动作未结束的场合会改变可见信息。[EAST](../37-EAST/README.md) 在推理时只开放前缀，提供了检查这一限制的评测方法。

---

数字来自论文或标明的公开清单，未在本地重训。这里给出有出处的对照，不宣称是实时最高分。

[仓库 PDF](paper.pdf) 按 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) 保留原文，未做修改。[来源与署名](https://arxiv.org/abs/2403.06977)。
