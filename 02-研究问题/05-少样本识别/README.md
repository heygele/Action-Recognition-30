[十个研究问题](../README.md)　/　[原五维分类](../../01-五维分类/README.md)

# 05　如何利用少量样本识别动作？

训练阶段已经学过许多动作。考试时才拿出五个新类别，每类给一条标好名字的视频，再给一段没有标签的视频，这就是 5-way 1-shot。

| 论文笔记 | 发表 | 这篇回答了什么 | 原文和实现 |
| --- | --- | --- | --- |
| [35 CLIP-FSAR](../../papers/35-CLIP-FSAR/README.md) | IJCV 2024 | 给示范加上动作名称，让语义帮助形成类别原型。† 行还融合了图文得分。 | [表 1](https://arxiv.org/pdf/2303.02982#page=6) / [发表页](https://doi.org/10.1007/s11263-023-01917-4) / [PDF](https://arxiv.org/pdf/2303.02982) / [代码](https://github.com/alibaba-mmai-research/CLIP-FSAR) |
| [25 TEAM](../../papers/25-TEAM/README.md) | CVPR 2025 | 同一个动作有快慢之分，用一组可学习的模式分别读取示范和查询，再比较对应模式。 | [表 1](https://openaccess.thecvf.com/content/CVPR2025/papers/Lee_Temporal_Alignment-Free_Video_Matching_for_Few-shot_Action_Recognition_CVPR_2025_paper.pdf#page=6) / [发表页](https://openaccess.thecvf.com/content/CVPR2025/html/Lee_Temporal_Alignment-Free_Video_Matching_for_Few-shot_Action_Recognition_CVPR_2025_paper.html) / [PDF](https://openaccess.thecvf.com/content/CVPR2025/papers/Lee_Temporal_Alignment-Free_Video_Matching_for_Few-shot_Action_Recognition_CVPR_2025_paper.pdf) / [代码](https://github.com/leesb7426/TEAM) |
| [36 MPL](../../papers/36-MPL/README.md) | CVPR 2026 | 先找对应帧再生成原型。看表 4，五个示范时，直接平均 88.0%，跨示范聚合 89.5%。 | [表 4](https://openaccess.thecvf.com/content/CVPR2026/papers/Yang_MPL_Match-guided_Prototype_Learning_for_Few-shot_Action_Recognition_CVPR_2026_paper.pdf#page=7) / [发表页](https://openaccess.thecvf.com/content/CVPR2026/html/Yang_MPL_Match-guided_Prototype_Learning_for_Few-shot_Action_Recognition_CVPR_2026_paper.html) / [PDF](https://openaccess.thecvf.com/content/CVPR2026/papers/Yang_MPL_Match-guided_Prototype_Learning_for_Few-shot_Action_Recognition_CVPR_2026_paper.pdf) / [代码](https://github.com/jayzh-research/MPL-FSAR) |

## 怎么比较更公平？

CLIP 既能给图像特征，也能提供类别文字。表中只使用它的视觉编码器和显式读取类名的设置要分开比较。

**可以自己验证**　把示范视频、查询视频、预训练权重和文字信息固定，再看匹配方法的变化。换一组示范，分数也可能变化，因此通常要平均许多轮任务。

[04 减少人工标注](../04-减少人工标注/README.md) / [06 未见类别识别](../06-未见类别识别/README.md)
