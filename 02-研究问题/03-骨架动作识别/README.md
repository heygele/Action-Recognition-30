[十个研究问题](../README.md)　/　[原五维分类](../../01-五维分类/README.md)

# 03　如何利用人体骨架识别动作？

拍手时，两只手在骨架连接图上隔着肩和手臂，但真正关键的是两只手何时靠近。只看关节坐标还会丢掉手里的物体。

| 论文笔记 | 发表 | 这篇回答了什么 | 原文和实现 |
| --- | --- | --- | --- |
| [33 SkateFormer](../../papers/33-SkateFormer/README.md) | ECCV 2024 | 把近邻和远距离关节与不同时间跨度交叉分组。表 4 有直接拆开两种分组的实验。 | [表 4](https://arxiv.org/pdf/2403.09508#page=13) / [发表页](https://www.ecva.net/papers/eccv_2024/papers_ECCV/papers/05796.pdf) / [PDF](https://arxiv.org/pdf/2403.09508) / [代码](https://github.com/KAIST-VICLab/SkateFormer) |
| [18 ProtoGCN](../../papers/18-ProtoGCN/README.md) | CVPR 2025 | 把重复出现的关节关系学成一组原型，帮助分辨局部动作相近的类别。 | [表 1](https://arxiv.org/pdf/2411.18941#page=6) / [发表页](https://openaccess.thecvf.com/content/CVPR2025/html/Liu_Revealing_Key_Details_to_See_Differences_A_Novel_Prototypical_Perspective_CVPR_2025_paper.html) / [PDF](https://arxiv.org/pdf/2411.18941) / [代码](https://github.com/firework8/ProtoGCN) |
| [28 SkeletonContext](../../papers/28-SkeletonContext/README.md) | CVPR 2026 | 引入语义上下文，研究没有目标类别训练示范时，能否根据骨架识别新动作。 | [表 1、2](https://openaccess.thecvf.com/content/CVPR2026/papers/Wang_SkeletonContext_Skeleton-side_Context_Prompt_Learning_for_Zero-Shot_Skeleton-based_Action_Recognition_CVPR_2026_paper.pdf#page=6) / [发表页](https://openaccess.thecvf.com/content/CVPR2026/html/Wang_SkeletonContext_Skeleton-side_Context_Prompt_Learning_for_Zero-Shot_Skeleton-based_Action_Recognition_CVPR_2026_paper.html) / [PDF](https://openaccess.thecvf.com/content/CVPR2026/papers/Wang_SkeletonContext_Skeleton-side_Context_Prompt_Learning_for_Zero-Shot_Skeleton-based_Action_Recognition_CVPR_2026_paper.pdf) / [代码](https://github.com/NingWang2049/skeletoncontext) |

## 怎么比较更公平？

跨人、跨视角、跨设备布置和留出动作类别是不同的测试条件。还要看一行分数来自一路关节，还是多个模型融合。

**可以自己验证**　先固定骨架输入，比较模型怎样连接远处关节。若换成人体姿态估计器，坐标误差也会改变结果，需要单独报告。

[02 长时动作变化](../02-长时动作变化/README.md) / [04 减少人工标注](../04-减少人工标注/README.md)
