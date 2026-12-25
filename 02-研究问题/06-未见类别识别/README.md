[十个研究问题](../README.md)　/　[原五维分类](../../01-五维分类/README.md)

# 06　如何识别训练时没见过的动作？

假如训练时没给过划船的示范，但测试时提供了动作名称，模型可以把视频和文字描述对齐。这里的新类别指下游训练划分留出的类别，预训练见过什么要另外交代。

| 论文笔记 | 发表 | 这篇回答了什么 | 原文和实现 |
| --- | --- | --- | --- |
| [26 ViFi-CLIP](../../papers/26-ViFi-CLIP/README.md) | CVPR 2023 | 用图文模型迁移到视频。本文笔记表 4 是监督基线，零样本比较应回原文的泛化实验。 | [表 1、2](https://arxiv.org/pdf/2212.03640#page=4) / [发表页](https://openaccess.thecvf.com/content/CVPR2023/html/Rasheed_Fine-Tuned_CLIP_Models_Are_Efficient_Video_Learners_CVPR_2023_paper.html) / [PDF](https://arxiv.org/pdf/2212.03640) / [代码](https://github.com/muzairkhattak/ViFi-CLIP) |
| [27 FROSTER](../../papers/27-FROSTER/README.md) | ICLR 2024 | 通过冻结教师约束微调，观察已见类和新类的平衡。表 1 中 K400 新类为 64.3%。 | [表 1](https://arxiv.org/pdf/2402.03241#page=7) / [发表页](https://proceedings.iclr.cc/paper_files/paper/2024/hash/382e8f8ad004bee5780350f032f6af48-Abstract-Conference.html) / [PDF](https://arxiv.org/pdf/2402.03241) / [代码](https://github.com/Visual-AI/FROSTER) |
| [28 SkeletonContext](../../papers/28-SkeletonContext/README.md) | CVPR 2026 | 把问题换到骨架。只在新类中选择和在新旧类中一起选择，评测难度不同。 | [表 1、2](https://openaccess.thecvf.com/content/CVPR2026/papers/Wang_SkeletonContext_Skeleton-side_Context_Prompt_Learning_for_Zero-Shot_Skeleton-based_Action_Recognition_CVPR_2026_paper.pdf#page=6) / [发表页](https://openaccess.thecvf.com/content/CVPR2026/html/Wang_SkeletonContext_Skeleton-side_Context_Prompt_Learning_for_Zero-Shot_Skeleton-based_Action_Recognition_CVPR_2026_paper.html) / [PDF](https://openaccess.thecvf.com/content/CVPR2026/papers/Wang_SkeletonContext_Skeleton-side_Context_Prompt_Learning_for_Zero-Shot_Skeleton-based_Action_Recognition_CVPR_2026_paper.pdf) / [代码](https://github.com/NingWang2049/skeletoncontext) |

## 怎么比较更公平？

只报新类准确率可能掩盖已见类遗忘。同时看两组准确率和调和平均。跨数据集和同一数据集内留类也别混算。

**可以自己验证**　把测试候选集合写出来。只从未见类中选、从已见和未见类一起选、允许拒绝未知输入，分别检验不同能力。

[05 少样本识别](../05-少样本识别/README.md) / [07 早期动作识别](../07-早期动作识别/README.md)
