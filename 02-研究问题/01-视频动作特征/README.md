[十个研究问题](../README.md)　/　[原五维分类](../../01-五维分类/README.md)

# 01　如何提取视频中的动作特征？

同一个人站在球场里，挥拍和捡球共享相同背景。看单帧能猜出是网球，但能不能分清这两个动作？

| 论文笔记 | 发表 | 这篇回答了什么 | 原文和实现 |
| --- | --- | --- | --- |
| [26 ViFi-CLIP](../../papers/26-ViFi-CLIP/README.md) | CVPR 2023 | 把逐帧的图像特征汇聚起来，再与类别文本匹配。先建立一个简单的起点。 | [表 4](https://arxiv.org/pdf/2212.03640#page=5) / [发表页](https://openaccess.thecvf.com/content/CVPR2023/html/Rasheed_Fine-Tuned_CLIP_Models_Are_Efficient_Video_Learners_CVPR_2023_paper.html) / [PDF](https://arxiv.org/pdf/2212.03640) / [代码](https://github.com/muzairkhattak/ViFi-CLIP) |
| [11 InternVideo2](../../papers/11-InternVideo2/README.md) | ECCV 2024 | 通过不同教师学习外观和运动线索。查看端到端微调后，帧数增加是否总有收益。 | [表 2](https://arxiv.org/pdf/2403.15377#page=7) / [发表页](https://www.ecva.net/papers/eccv_2024/papers_ECCV/papers/11491.pdf) / [PDF](https://arxiv.org/pdf/2403.15377) / [代码](https://github.com/OpenGVLab/InternVideo/tree/main/InternVideo2) |
| [31 InternVideo-Next](../../papers/31-InternVideo-Next/README.md) | CVPR 2026 | 先学细节和语义，再遮挡连续区域预测特征。冻结 Large 主干时，SSv2 从 65.5% 到 73.0%。 | [表 5](https://openaccess.thecvf.com/content/CVPR2026/papers/Wang_InternVideo-Next_Towards_World-Understanding_Video_Models_CVPR_2026_paper.pdf#page=6) / [发表页](https://openaccess.thecvf.com/content/CVPR2026/html/Wang_InternVideo-Next_Towards_World-Understanding_Video_Models_CVPR_2026_paper.html) / [PDF](https://openaccess.thecvf.com/content/CVPR2026/papers/Wang_InternVideo-Next_Towards_World-Understanding_Video_Models_CVPR_2026_paper.pdf) / [代码](https://github.com/OpenGVLab/InternVideo/tree/main/InternVideo-Next) |

## 怎么比较更公平？

冻结编码器和端到端微调的结果分开读。在同一篇、同一评测方式下看阶段差异，通常比直接比较两个最高分更有用。

**可以自己验证**　先用相同的主干和分类头比较特征，再把帧顺序打乱。若打乱后准确率几乎不变，先检查数据里有多少类别只凭场景就能猜对。

[02 长时动作变化](../02-长时动作变化/README.md)
