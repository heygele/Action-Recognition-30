[十个研究问题](../README.md)　/　[原五维分类](../../01-五维分类/README.md)

# 09　如何融合不同模态的信息？

手把杯子放到桌上，碰撞声可能短到只出现一瞬间。音频能帮忙，也可能混入旁边的声音。另一个常见问题是训练用的文字，到测试时是否还需要。

| 论文笔记 | 发表 | 这篇回答了什么 | 原文和实现 |
| --- | --- | --- | --- |
| [39 TIM](../../papers/39-TIM/README.md) | CVPR 2024 | 声画起止时间可以不同。在 EPIC-100 验证集，视觉动作 Top-1 从 56.4% 到 57.5%。 | [表 1](https://openaccess.thecvf.com/content/CVPR2024/papers/Chalk_TIM_A_Time_Interval_Machine_for_Audio-Visual_Action_Recognition_CVPR_2024_paper.pdf#page=6) / [发表页](https://openaccess.thecvf.com/content/CVPR2024/html/Chalk_TIM_A_Time_Interval_Machine_for_Audio-Visual_Action_Recognition_CVPR_2024_paper.html) / [PDF](https://openaccess.thecvf.com/content/CVPR2024/papers/Chalk_TIM_A_Time_Interval_Machine_for_Audio-Visual_Action_Recognition_CVPR_2024_paper.pdf) / [代码](https://github.com/JacobChalk/TIM) |
| [23 SimMMDG](../../papers/23-SimMMDG/README.md) | NeurIPS 2023 | 换一间没参加训练的厨房，分开考察声音和画面共有、独有的信息。 | [表 1](https://arxiv.org/pdf/2310.19795#page=7) / [发表页](https://proceedings.neurips.cc/paper_files/paper/2023/hash/f88bec15cc4cb56b432ee040bb63f94f-Abstract-Conference.html) / [PDF](https://arxiv.org/pdf/2310.19795) / [代码](https://github.com/donghao51/SimMMDG) |
| [35 CLIP-FSAR](../../papers/35-CLIP-FSAR/README.md) | IJCV 2024 | 将动作名称与示范视频结合，查询视频的真实标签必须隐藏。 | [表 1](https://arxiv.org/pdf/2303.02982#page=6) / [发表页](https://doi.org/10.1007/s11263-023-01917-4) / [PDF](https://arxiv.org/pdf/2303.02982) / [代码](https://github.com/alibaba-mmai-research/CLIP-FSAR) |
| [30 CPR-Coach](../../papers/30-CPR-Coach/README.md) | CVPR 2024 | 把骨架姿态和 RGB 外观结合，用交叉注意力识别多项错误。 | [表 8](https://openaccess.thecvf.com/content/CVPR2024/papers/Wang_CPR-Coach_Recognizing_Composite_Error_Actions_based_on_Single-class_Training_CVPR_2024_paper.pdf#page=8) / [发表页](https://openaccess.thecvf.com/content/CVPR2024/html/Wang_CPR-Coach_Recognizing_Composite_Error_Actions_based_on_Single-class_Training_CVPR_2024_paper.html) / [PDF](https://openaccess.thecvf.com/content/CVPR2024/papers/Wang_CPR-Coach_Recognizing_Composite_Error_Actions_based_on_Single-class_Training_CVPR_2024_paper.pdf) / [代码](https://github.com/Shunli-Wang/CPR-Coach/tree/main/code) |

## 怎么比较更公平？

多模态要写清使用阶段。视频和音频可在推理时同时读取，文本也可能只给候选类别提供名字，未必是每段视频的描述。

**可以自己验证**　同一测试集上先比单模态与融合版，再把音轨错开或拿掉。若只是换了整个训练集，很难把提升归给新增的信号。

[08 细粒度动作识别](../08-细粒度动作识别/README.md) / [10 计算成本](../10-计算成本/README.md)
