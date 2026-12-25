[十个研究问题](../README.md)　/　[原五维分类](../../01-五维分类/README.md)

# 08　如何区分非常相似的动作？

拧紧和拧松可能只差手腕转动的方向。技能训练中还可能同时出现两种错误。这时先要确定标签是一种动作，还是多项错误。

| 论文笔记 | 发表 | 这篇回答了什么 | 原文和实现 |
| --- | --- | --- | --- |
| [38 Frame2Freq](../../papers/38-Frame2Freq/README.md) | CVPR 2026 | 在多个时间尺度分析动作变化，比较只用时间分支、只用频率分支和两者结合。 | [表 5](https://openaccess.thecvf.com/content/CVPR2026/papers/Ponbagavathi_Frame2Freq_Spectral_Adapters_for_Fine-Grained_Video_Understanding_CVPR_2026_paper.pdf#page=8) / [发表页](https://openaccess.thecvf.com/content/CVPR2026/html/Ponbagavathi_Frame2Freq_Spectral_Adapters_for_Fine-Grained_Video_Understanding_CVPR_2026_paper.html) / [PDF](https://openaccess.thecvf.com/content/CVPR2026/papers/Ponbagavathi_Frame2Freq_Spectral_Adapters_for_Fine-Grained_Video_Understanding_CVPR_2026_paper.pdf) / [代码](https://github.com/th-nesh/Frame2Freq) |
| [18 ProtoGCN](../../papers/18-ProtoGCN/README.md) | CVPR 2025 | 把相似动作的差异落实到关节关系。查单路与多路集成分别用了哪些信息。 | [表 1](https://arxiv.org/pdf/2411.18941#page=6) / [发表页](https://openaccess.thecvf.com/content/CVPR2025/html/Liu_Revealing_Key_Details_to_See_Differences_A_Novel_Prototypical_Perspective_CVPR_2025_paper.html) / [PDF](https://arxiv.org/pdf/2411.18941) / [代码](https://github.com/firework8/ProtoGCN) |
| [30 CPR-Coach](../../papers/30-CPR-Coach/README.md) | CVPR 2024 | 从单项错误学习组合错误。关心的是每一种错误能否被找出来。 | [表 5](https://openaccess.thecvf.com/content/CVPR2024/papers/Wang_CPR-Coach_Recognizing_Composite_Error_Actions_based_on_Single-class_Training_CVPR_2024_paper.pdf#page=7) / [发表页](https://openaccess.thecvf.com/content/CVPR2024/html/Wang_CPR-Coach_Recognizing_Composite_Error_Actions_based_on_Single-class_Training_CVPR_2024_paper.html) / [PDF](https://openaccess.thecvf.com/content/CVPR2024/papers/Wang_CPR-Coach_Recognizing_Composite_Error_Actions_based_on_Single-class_Training_CVPR_2024_paper.pdf) / [代码](https://github.com/Shunli-Wang/CPR-Coach/tree/main/code) |

## 怎么比较更公平？

频率变化、关节关系、动作组合是三种可能的判别线索。CPR-Coach 每段允许多个标签，用 mAP，不能与单标签准确率相减。

**可以自己验证**　先看最容易互相认错的类别对，再看总体分数。遮住手部或打乱关键几帧，能检查模型是否真的依赖预期细节。

[07 早期动作识别](../07-早期动作识别/README.md) / [09 多模态融合](../09-多模态融合/README.md)
