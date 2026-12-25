[返回目录](../../README.md)　/　[上一篇 TimeSformer](../07-TimeSformer/README.md)　/　[下一篇 VideoMAE](../09-VideoMAE/README.md)

# 08　Video Swin（CVPR 2022）

**只在小窗口里计算注意力，窗口外的手怎么办？**

## 1. 论文与分类

**Video Swin Transformer**

Ze Liu、Jia Ning、Yue Cao、Yixuan Wei、Zheng Zhang、Stephen Lin、Han Hu

[正式发表记录](https://openaccess.thecvf.com/content/CVPR2022/html/Liu_Video_Swin_Transformer_CVPR_2022_paper.html) / [论文 PDF](https://arxiv.org/pdf/2106.13230) / [作者代码](https://github.com/SwinTransformer/Video-Swin-Transformer) / [仓库副本](paper.pdf)

| [研究任务](../../01-五维分类/01-研究任务/README.md) | [输入模态](../../01-五维分类/02-输入模态/README.md) | [学习范式](../../01-五维分类/03-学习范式/README.md) | [技术路线](../../01-五维分类/04-技术路线/README.md) | [应用场景](../../01-五维分类/05-应用场景/README.md) |
| --- | --- | --- | --- | --- |
| 单标签识别、细粒度识别 | RGB | 监督学习、迁移学习 | Transformer | 通用视频、人手与物体 |

## 2. 作者想解决什么问题？

手从窗户左边移到右边，刚好跨过网络划分的窗口边界。若每个小窗口永远只看自己，前后两段动作可能联系不起来。Video Swin 希望同时做到局部计算便宜、相邻窗口又能交流。

## 3. 输入和输出长什么样？

**输入**　连续 RGB 帧切成大小为 2×4×4 的时空块。以 32 帧 224×224 为例，初始网格有 16 个时间位置，每个位置含 56×56 个空间块。

**输出**　经四个阶段提取不同尺度的时空特征，全局平均后由线性层输出每个动作的得分。

> 设两个相邻窗口原来各看四个格子，下一层把边界平移两个格子。新窗口里就能同时出现旧窗口两侧的特征，模型有机会对上跨界的动作。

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

1. 先把注意力限定在局部时空邻域，典型窗口为 8×7×7 个特征块。相对位置偏置告诉模型两个块相隔多远。

2. 相邻模块交替使用普通窗口和错位窗口。实现时还需要遮罩，使循环移位后原本相隔很远的边缘不会错误相邻。

3. 阶段切换时合并邻近空间块，逐步扩大感受范围，同时保留时间分辨率。二维图像模型的权重可以扩展到三维使用。

## 6. 把数据走过的路径画出来

```text
时空分块
   ↓
窗口内注意力
   ↓
错位窗口注意力
   ↓
空间合并与增宽
   ↓
池化分类
```

**读代码**　从[作者仓库](https://github.com/SwinTransformer/Video-Swin-Transformer)的 `configs 与 mmaction` 看起。从 Swin-T 配置找窗口、块大小和层数。再搜索 shift_size，确认相邻层的窗口是否错开。

**计算开销与实验设置**　表 1 的 Swin-T 约 28.2M 参数、88 GFLOPs 每视图。4 个时间片段乘 3 个裁剪，共 12 视图。

同为 Swin，Tiny 和 Base 以及 ImageNet-1K、21K 初始化不能混在一行。对比窗口实验时看表 6 固定的小模型。

## 7. 和前人相比，改了哪里？

[TimeSformer](../07-TimeSformer/README.md) 从时间轴和空间轴两个方向拆开计算。Video Swin 改为限制每次看多大一片区域，在这块区域里联合比较时空信息。更省还是更准，需要结合窗口和输入尺寸判断。

## 8. 评价指标怎么算？

**Top-1 与 Top-5**　Top-1 要求正确动作排第一。Top-5 只要正确动作排进前五就记一次命中。先合并同一视频的测试视图，一条视频最终只贡献一次判断。

> 算例　真值在第 3 位，Top-1 记 0，Top-5 记 1。两列差距大，表示有些答案进入了候选名单，最终排序还会出错。

## 9. 实验能说明什么？

[表 6，K400 的 Swin-T 窗口移动实验](https://arxiv.org/pdf/2106.13230#page=9)

| 比较项 | 论文结果 | 读表条件 |
| --- | --- | --- |
| 完全不移动窗口 | 78.1% / 93.3% | 局部边界固定 |
| 仅保留空间移动 | 78.5% / 93.5% | 关闭时间移动 |
| 完整三维移动 | 78.8% / 93.6% | 含时间移动 |

在这组对照里，额外打开时间移动只多 0.3 个百分点。表 1 还给出 Swin-T 的 28.2M 参数和 4×3 测试视图。别拿单个视图的开销当成全部十二个视图的总开销。

## 10. 目前做到了什么程度？

[InternVideo2 表 2](https://arxiv.org/pdf/2403.15377#page=7) 在 K400 端到端微调中报告 **92.1% Top-1**，6B 模型，16 帧，224×224。[InternVideo-Next（CVPR 2026）表 5](https://openaccess.thecvf.com/content/CVPR2026/papers/Wang_InternVideo-Next_Towards_World-Understanding_Video_Models_CVPR_2026_paper.pdf) 的 Large 二阶段模型在冻结主干后训练注意力读出层，得到 **88.4%**。后者更新的参数少，两行回答的是不同训练条件下的问题。

## 11. 还有什么局限，后来怎么改？

**第一点**　远隔多个窗口的线索要走好几层才碰得上。可以回看 [TimeSformer](../07-TimeSformer/README.md) 的全局时间注意力，比较两种设计对快速跨区动作的取舍。

**第二点**　窗口移动的总增益不能说明每一类都受益。[VideoMAE](../09-VideoMAE/README.md) 和 [VideoMAE V2](../10-VideoMAE-V2/README.md) 进一步改动预训练目标与可见块比例，换了数据、训练时长和骨干，分差不能直接归给窗口。

---

[仓库 PDF](paper.pdf) 按 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) 保留原文，未做修改。[来源与署名](https://arxiv.org/abs/2106.13230)。
