[十个研究问题](../README.md)　/　[原五维分类](../../01-五维分类/README.md)

# 10　如何降低模型的计算成本？

一篇论文写训练快了一倍，另一篇写每秒能处理更多视频。如果要在摄像头上实时判断，真正关心的还包括一次请求要等多久。

| 论文笔记 | 发表 | 这篇回答了什么 | 原文和实现 |
| --- | --- | --- | --- |
| [10 VideoMAE V2](../../papers/10-VideoMAE-V2/README.md) | CVPR 2023 | 预训练少编码、少重建。在作者配置下，28.4 小时缩短到 15.9 小时。 | [表 2](https://arxiv.org/pdf/2303.16727#page=7) / [发表页](https://openaccess.thecvf.com/content/CVPR2023/html/Wang_VideoMAE_V2_Scaling_Video_Masked_Autoencoders_With_Dual_Masking_CVPR_2023_paper.html) / [PDF](https://arxiv.org/pdf/2303.16727) / [代码](https://github.com/OpenGVLab/VideoMAEv2) |
| [32 VideoMamba](../../papers/32-VideoMamba/README.md) | ECCV 2024 | 用双向状态空间扫描处理更长序列。图 1 对照不同帧数下的吞吐量与显存。 | [图 1](https://arxiv.org/pdf/2403.06977#page=2) / [发表页](https://www.ecva.net/papers/eccv_2024/papers_ECCV/papers/03773.pdf) / [PDF](https://arxiv.org/pdf/2403.06977) / [代码](https://github.com/OpenGVLab/VideoMamba) |
| [33 SkateFormer](../../papers/33-SkateFormer/README.md) | ECCV 2024 | 把注意力限制在不同的关节和时间分组里。对照分组前后的计算和内存。 | [表 4](https://arxiv.org/pdf/2403.09508#page=13) / [发表页](https://www.ecva.net/papers/eccv_2024/papers_ECCV/papers/05796.pdf) / [PDF](https://arxiv.org/pdf/2403.09508) / [代码](https://github.com/KAIST-VICLab/SkateFormer) |
| [40 LMFT](../../papers/40-LMFT/README.md) | CVPR 2026 | 进入主干前筛掉运动较弱的视觉标记。训练提速看表 4，推理吞吐量看表 5。 | [表 4、5](https://openaccess.thecvf.com/content/CVPR2026/papers/Liu_Learnable_Motion-Focused_Tokenization_for_Effective_and_Efficient_Video_Unsupervised_Domain_CVPR_2026_paper.pdf#page=7) / [发表页](https://openaccess.thecvf.com/content/CVPR2026/html/Liu_Learnable_Motion-Focused_Tokenization_for_Effective_and_Efficient_Video_Unsupervised_Domain_CVPR_2026_paper.html) / [PDF](https://openaccess.thecvf.com/content/CVPR2026/papers/Liu_Learnable_Motion-Focused_Tokenization_for_Effective_and_Efficient_Video_Unsupervised_Domain_CVPR_2026_paper.pdf) / [代码](https://github.com/ywa826/lmft) |

## 怎么比较更公平？

LMFT 表 5 的 M → H 中，266 → 217 GFLOPs，吞吐量 3.8 → 3.9 段每秒。看运算量会觉得节省很多，上机速度的变化小得多。

**可以自己验证**　先固定硬件、输入长度、分辨率、批大小和测试视图数。把参数量、运算量、训练时间、峰值显存、吞吐量和单视频延迟分开登记。

[09 多模态融合](../09-多模态融合/README.md)
