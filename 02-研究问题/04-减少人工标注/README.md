[十个研究问题](../README.md)　/　[原五维分类](../../01-五维分类/README.md)

# 04　如何减少对人工标注的依赖？

假设收集了很多短视频，只标得起一小部分。可以在训练分类器时利用剩下的无标签视频，也可以先从视频本身学习表示，再用标注做下游训练。

| 论文笔记 | 发表 | 这篇回答了什么 | 原文和实现 |
| --- | --- | --- | --- |
| [34 SVFormer](../../papers/34-SVFormer/README.md) | CVPR 2023 | 半监督。K400 每类约 6 条真标签，其余视频通过教师伪标签参加训练。 | [表 1](https://arxiv.org/pdf/2211.13222#page=6) / [发表页](https://openaccess.thecvf.com/content/CVPR2023/html/Xing_SVFormer_Semi-Supervised_Video_Transformer_for_Action_Recognition_CVPR_2023_paper.html) / [PDF](https://arxiv.org/pdf/2211.13222) / [代码](https://github.com/ChenHsing/SVFormer) |
| [10 VideoMAE V2](../../papers/10-VideoMAE-V2/README.md) | CVPR 2023 | 自监督。先从遮挡重建学表示，表 2 主要检验怎样减少预训练开销。 | [表 2](https://arxiv.org/pdf/2303.16727#page=7) / [发表页](https://openaccess.thecvf.com/content/CVPR2023/html/Wang_VideoMAE_V2_Scaling_Video_Masked_Autoencoders_With_Dual_Masking_CVPR_2023_paper.html) / [PDF](https://arxiv.org/pdf/2303.16727) / [代码](https://github.com/OpenGVLab/VideoMAEv2) |
| [31 InternVideo-Next](../../papers/31-InternVideo-Next/README.md) | CVPR 2026 | 预训练用公开无动作标注的视频，同时借助图像教师。读表时要交代教师带来的外部知识。 | [表 5](https://openaccess.thecvf.com/content/CVPR2026/papers/Wang_InternVideo-Next_Towards_World-Understanding_Video_Models_CVPR_2026_paper.pdf#page=6) / [发表页](https://openaccess.thecvf.com/content/CVPR2026/html/Wang_InternVideo-Next_Towards_World-Understanding_Video_Models_CVPR_2026_paper.html) / [PDF](https://openaccess.thecvf.com/content/CVPR2026/papers/Wang_InternVideo-Next_Towards_World-Understanding_Video_Models_CVPR_2026_paper.pdf) / [代码](https://github.com/OpenGVLab/InternVideo/tree/main/InternVideo-Next) |
| [40 LMFT](../../papers/40-LMFT/README.md) | CVPR 2026 | 无监督域适应。允许使用目标域无标签视频，仍然需要源域真标签。 | [表 1](https://openaccess.thecvf.com/content/CVPR2026/papers/Liu_Learnable_Motion-Focused_Tokenization_for_Effective_and_Efficient_Video_Unsupervised_Domain_CVPR_2026_paper.pdf#page=6) / [发表页](https://openaccess.thecvf.com/content/CVPR2026/html/Liu_Learnable_Motion-Focused_Tokenization_for_Effective_and_Efficient_Video_Unsupervised_Domain_CVPR_2026_paper.html) / [PDF](https://openaccess.thecvf.com/content/CVPR2026/papers/Liu_Learnable_Motion-Focused_Tokenization_for_Effective_and_Efficient_Video_Unsupervised_Domain_CVPR_2026_paper.pdf) / [代码](https://github.com/ywa826/lmft) |

## 怎么比较更公平？

若报告节省了多少标签，优先找相同标签预算的对照。预训练过程没用人工动作标签，不代表训练最终分类器时也不用。

**可以自己验证**　比较前分别写下预训练用了什么外部监督、下游给了多少真标签、是否能看到无标签的目标视频。

[03 骨架动作识别](../03-骨架动作识别/README.md) / [05 少样本识别](../05-少样本识别/README.md)
