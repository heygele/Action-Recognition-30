[十个研究问题](../README.md)　/　[原五维分类](../../01-五维分类/README.md)

# 02　如何理解长时间的动作变化？

看到切菜，可以认出一个步骤。要判断在做什么菜，可能要看前后的操作。若指定第 40 到 43 秒，又得找回当时的动作。

| 论文笔记 | 发表 | 这篇回答了什么 | 原文和实现 |
| --- | --- | --- | --- |
| [32 VideoMamba](../../papers/32-VideoMamba/README.md) | ECCV 2024 | 直接读长视频。COIN 上普通 M 版从 32 帧换成 64 帧，整段分类为 88.3% → 89.5%。 | [表 6](https://arxiv.org/pdf/2403.06977#page=13) / [发表页](https://www.ecva.net/papers/eccv_2024/papers_ECCV/papers/03773.pdf) / [PDF](https://arxiv.org/pdf/2403.06977) / [代码](https://github.com/OpenGVLab/VideoMamba) |
| [31 InternVideo-Next](../../papers/31-InternVideo-Next/README.md) | CVPR 2026 | 用相同的 COIN 任务看冻结表征能保留多少信息。高分仍不能证明模型能还原操作顺序。 | [表 5](https://openaccess.thecvf.com/content/CVPR2026/papers/Wang_InternVideo-Next_Towards_World-Understanding_Video_Models_CVPR_2026_paper.pdf#page=6) / [发表页](https://openaccess.thecvf.com/content/CVPR2026/html/Wang_InternVideo-Next_Towards_World-Understanding_Video_Models_CVPR_2026_paper.html) / [PDF](https://openaccess.thecvf.com/content/CVPR2026/papers/Wang_InternVideo-Next_Towards_World-Understanding_Video_Models_CVPR_2026_paper.pdf) / [代码](https://github.com/OpenGVLab/InternVideo/tree/main/InternVideo-Next) |
| [39 TIM](../../papers/39-TIM/README.md) | CVPR 2024 | 在较长声画窗口里指定查询区间。图 7 把区间前后平移，检验模型到底在看哪一段。 | [图 7](https://openaccess.thecvf.com/content/CVPR2024/papers/Chalk_TIM_A_Time_Interval_Machine_for_Audio-Visual_Action_Recognition_CVPR_2024_paper.pdf#page=8) / [发表页](https://openaccess.thecvf.com/content/CVPR2024/html/Chalk_TIM_A_Time_Interval_Machine_for_Audio-Visual_Action_Recognition_CVPR_2024_paper.html) / [PDF](https://openaccess.thecvf.com/content/CVPR2024/papers/Chalk_TIM_A_Time_Interval_Machine_for_Audio-Visual_Action_Recognition_CVPR_2024_paper.pdf) / [代码](https://github.com/JacobChalk/TIM) |

## 怎么比较更公平？

前两篇看整段教学视频属于哪类任务。第三篇给定区间，再借长视频中的上下文识别这段动作。两种答案不能合成一张排行榜。

**可以自己验证**　保持采样帧不变，只交换中间两个步骤。这样能检查模型是否利用了顺序。单纯增加帧数还可能只是提高了关键帧被抽中的概率。

[01 视频动作特征](../01-视频动作特征/README.md) / [03 骨架动作识别](../03-骨架动作识别/README.md)
