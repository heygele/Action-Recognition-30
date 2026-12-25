[研究问题](../../02-研究问题/README.md)　/　[上一篇 TIM](../39-TIM/README.md)

# 40　LMFT（CVPR 2026）

**换个拍摄环境，能否把不动的背景少算一点，同时保住动作线索？**

## 1. 论文与分类

可从这些问题找到这篇笔记　[04 减少人工标注](../../02-研究问题/04-减少人工标注/README.md) / [10 计算成本](../../02-研究问题/10-计算成本/README.md)

**Learnable Motion-Focused Tokenization for Effective and Efficient Video Unsupervised Domain Adaptation**

Tzu Ling Liu、Ian Stavness、Mrigank Rochan

[正式发表记录](https://openaccess.thecvf.com/content/CVPR2026/html/Liu_Learnable_Motion-Focused_Tokenization_for_Effective_and_Efficient_Video_Unsupervised_Domain_CVPR_2026_paper.html) / [论文 PDF](https://openaccess.thecvf.com/content/CVPR2026/papers/Liu_Learnable_Motion-Focused_Tokenization_for_Effective_and_Efficient_Video_Unsupervised_Domain_CVPR_2026_paper.pdf) / [作者代码](https://github.com/ywa826/lmft)

| 研究任务 | 输入模态 | 学习范式 | 技术路线 | 应用场景 |
| --- | --- | --- | --- | --- |
| 跨域动作识别 | RGB | 无监督域适应 | Transformer、强化学习、视觉标记筛选 | 跨环境、日常活动 |

## 2. 作者想解决什么问题？

模型在一个视频库里学会了动作，换个环境可能被背景误导。作者试着同时减少背景干扰和计算量，让网络在输入端就少处理重复不动的区域。这里必须说明一个前提，训练时允许看到没有标签的目标域视频。

## 3. 输入和输出长什么样？

**输入**　有标签的源域 RGB 片段和无标签的目标域 RGB 片段，测试时只给目标域视频。

**输出**　目标域动作类别分数。筛掉多少图像块由学习到的策略决定。

> 人在做动作，墙面一直不变。少处理一些墙面可能有用。镜头开始晃动时，背景同样会产生大量变化。

## 4. 数据从哪来，训练和评测怎样分？

### [Daily-DA](https://openaccess.thecvf.com/content/CVPR2026/papers/Liu_Learnable_Motion-Focused_Tokenization_for_Effective_and_Efficient_Video_Unsupervised_Domain_CVPR_2026_paper.pdf#page=5)

由 ARID、HMDB51、Moments-in-Time、Kinetics-600 四个视频来源的 8 个共有动作组成，共 18,949 条。每次指定一个源域和另一个目标域。

| 训练集 | 验证集 | 测试或评测集 |
| --- | --- | --- |
| 源域有标签，目标域训练样本隐藏真值 | 在目标域验证集报告 Top-1 | 表 5 未另给独立测试集成绩 |

M 代表 Moments-in-Time，H 代表 HMDB51。M → H 表示从前者迁移到后者。四个域的总量不能当作这一对的训练量，逐域数量未在所引表中列出。

## 5. 方法是怎样一步步做出来的？

1. 比较相同空间位置在相邻时刻的差异，得到每个图像块的运动强度。每条视频单独归一化，最开始的时间段保留，作为外观参照。

2. 训练时用强化学习选择阈值。奖励同时考虑分类损失和保留的标记比例，鼓励在不严重损失识别能力时减少输入。

3. 源域用真标签，目标域采用经过置信度筛选的伪标签。测试时使用确定的阈值筛选输入，再让 ViT-B/16 输出动作类别。

## 6. 把数据走过的路径画出来

```text
相邻片段的局部变化
   ↓
计算并归一化运动强度
   ↓
策略学习筛选阈值
   ↓
保留变化较大的视觉标记
   ↓
ViT 分类
```

**读代码**　从[作者仓库](https://github.com/ywa826/lmft)的 `src/train.py` 看起。先读 configs 里的迁移方向，再对照 README 的伪标签生成步骤。不能把目标域真值交给训练器。

**计算开销与实验设置**　实验在 NVIDIA L40 和 RTX A6000 上进行，使用 FlashAttention。表 5 的吞吐量以 16 帧片段为单位。

复查门槛较高。伪标签准备、强化学习训练和最终推理是三笔开销。速度对比要统一显卡、批大小和读盘方式。

## 7. 和前人相比，改了哪里？

随机删除可能删掉恰好发生动作的位置。LMFT 在进入主干前按局部变化挑选，并把保留多少交给学习过程。[VideoMAE V2](../10-VideoMAE-V2/README.md) 则削减自监督预训练的编码与重建工作，两者节省的阶段不同。

## 8. 评价指标怎么算？

**目标域 Top-1、GFLOPs 与吞吐量**　Top-1 看目标域验证集猜对多少。GFLOPs 估算浮点运算次数，吞吐量看单位时间实际处理多少个片段。

> 算例　若批量推理一秒跑完 20 段，平均分摊是每段 50 毫秒。单个请求可能还要排队和等待整批完成，延迟需单独测。

## 9. 实验能说明什么？

[表 4 与表 5，Daily-DA 的 M → H，16 帧片段](https://openaccess.thecvf.com/content/CVPR2026/papers/Liu_Learnable_Motion-Focused_Tokenization_for_Effective_and_Efficient_Video_Unsupervised_Domain_CVPR_2026_paper.pdf#page=7)

| 比较项 | 论文结果 | 读表条件 |
| --- | --- | --- |
| 标准 ViT-B/16 | 72.1% / 266 G / 3.8 段每秒 | 准确率 / GFLOPs / 吞吐量 |
| 随机筛选 | 71.7% / 216 G / 3.6 段每秒 | 同一迁移方向 |
| LMFT | 74.2% / 217 G / 3.9 段每秒 | 同一迁移方向 |
| 训练时间 | 3,810 秒 → 2,784 秒 | 表 4，标准输入 → LMFT |

计算量约下降 18.4%，实测吞吐量按表中显示值仅增加约 2.6%。表 4 的 1.4 倍描述训练提速，不能拿来当作推理加速比。

## 10. 目前做到了什么程度？

[表 5](https://openaccess.thecvf.com/content/CVPR2026/papers/Liu_Learnable_Motion-Focused_Tokenization_for_Effective_and_Efficient_Video_Unsupervised_Domain_CVPR_2026_paper.pdf#page=7) 换成 H → M 后，准确率从 57.5% 到 60.0%，计算量从 266 到 218 GFLOPs，吞吐量从 3.5 到 3.7 段每秒。两个方向都值得看，单报最好的一行容易掩盖环境差异。

## 11. 还有什么局限，后来怎么改？

**第一点**　移动摄像机会让背景也发生变化，静止的道具又可能恰好是分类依据。[Frame2Freq](../38-Frame2Freq/README.md) 对不同时间频段做分析，提供另一种观察运动的视角。尚未核实有后续工作在相同迁移协议下解决镜头干扰。

**第二点**　[SimMMDG](../23-SimMMDG/README.md) 的域泛化要求训练时完全看不到目标环境。LMFT 能接触目标域无标签视频，不能把它在域适应上的收益直接推广到陌生环境首次上线的情况。

## 12. 如果自己检查一次

> 待验证的思路　保持片段、批大小和显卡相同，把读盘、筛选和主干前向分开计时。再按镜头是否移动分组统计误删的区域，观察计算量和真实速度是否同步变化。

## 13. 汇报时可以这样讲

这篇适合用来解释为什么少算不一定快很多。论文把计算量、吞吐量和训练时间都列了出来，三个数字要分开读。

---

数字来自论文或标明的公开清单，未在本地重训。这里给出有出处的对照，不宣称是实时最高分。

本地副本位置为 `paper.pdf`，公开版请点页首 PDF。需要离线阅读时可用[首页的下载脚本](../../README.md#离线阅读)。
