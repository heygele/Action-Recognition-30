[仓库首页](../README.md)　/　[原五维分类](../01-五维分类/README.md)　/　[筛选这 20 篇](problems.csv)

# 动作识别的十个研究问题

选了 2023 至 2026 年正式发表于 CVPR、ECCV、NeurIPS、ICLR、IJCV 的 20 篇论文。其中 10 篇沿用原笔记，10 篇新增。每个问题下可以重复出现同一篇，按论文编号去重。这里关注视频中的动作识别。兼做检索、定位或下一动作预测的论文，只取与识别相关的实验。

**十个问题可以交叉。** 第 03 题规定了用什么信息，第 07 题规定能看到什么时候，第 10 题限制计算成本。所以“只能看前半段骨架，还得实时识别”同时属于这三题。下面按阅读时最先遇到的困难分组，编号沿用原来的顺序。

| 研究问题 | 依据 | 可直接打开的笔记 |
| --- | --- | --- |
| [01 如何提取视频中的动作特征？](01-视频动作特征/README.md) | 动作线索 | [ViFi-CLIP](../papers/26-ViFi-CLIP/README.md)、[InternVideo2](../papers/11-InternVideo2/README.md)、[InternVideo-Next](../papers/31-InternVideo-Next/README.md) |
| [02 如何理解长时间的动作变化？](02-长时动作变化/README.md) | 动作线索 | [VideoMamba](../papers/32-VideoMamba/README.md)、[InternVideo-Next](../papers/31-InternVideo-Next/README.md)、[TIM](../papers/39-TIM/README.md) |
| [03 如何利用人体骨架识别动作？](03-骨架动作识别/README.md) | 输入信息 | [SkateFormer](../papers/33-SkateFormer/README.md)、[ProtoGCN](../papers/18-ProtoGCN/README.md)、[SkeletonContext](../papers/28-SkeletonContext/README.md) |
| [04 如何减少对人工标注的依赖？](04-减少人工标注/README.md) | 标注与泛化 | [SVFormer](../papers/34-SVFormer/README.md)、[VideoMAE V2](../papers/10-VideoMAE-V2/README.md)、[InternVideo-Next](../papers/31-InternVideo-Next/README.md)、[LMFT](../papers/40-LMFT/README.md) |
| [05 如何利用少量样本识别动作？](05-少样本识别/README.md) | 标注与泛化 | [CLIP-FSAR](../papers/35-CLIP-FSAR/README.md)、[TEAM](../papers/25-TEAM/README.md)、[MPL](../papers/36-MPL/README.md) |
| [06 如何识别训练时没见过的动作？](06-未见类别识别/README.md) | 标注与泛化 | [ViFi-CLIP](../papers/26-ViFi-CLIP/README.md)、[FROSTER](../papers/27-FROSTER/README.md)、[SkeletonContext](../papers/28-SkeletonContext/README.md) |
| [07 如何在动作尚未完成时识别它？](07-早期动作识别/README.md) | 可见时长 | [TemPr](../papers/20-TemPr/README.md)、[EAST](../papers/37-EAST/README.md) |
| [08 如何区分非常相似的动作？](08-细粒度动作识别/README.md) | 动作线索 | [Frame2Freq](../papers/38-Frame2Freq/README.md)、[ProtoGCN](../papers/18-ProtoGCN/README.md)、[CPR-Coach](../papers/30-CPR-Coach/README.md) |
| [09 如何融合不同模态的信息？](09-多模态融合/README.md) | 输入信息 | [TIM](../papers/39-TIM/README.md)、[SimMMDG](../papers/23-SimMMDG/README.md)、[CLIP-FSAR](../papers/35-CLIP-FSAR/README.md)、[CPR-Coach](../papers/30-CPR-Coach/README.md) |
| [10 如何降低模型的计算成本？](10-计算成本/README.md) | 计算预算 | [VideoMAE V2](../papers/10-VideoMAE-V2/README.md)、[VideoMamba](../papers/32-VideoMamba/README.md)、[SkateFormer](../papers/33-SkateFormer/README.md)、[LMFT](../papers/40-LMFT/README.md) |

## 问题之间怎么联系？

```mermaid
flowchart TD
  A["视频动作识别"] --> B["哪些证据能区分动作"]
  B --> B1["01 动作特征"]
  B --> B2["02 长时变化"]
  B --> B3["08 细粒度差异"]
  A --> C["输入和观察条件"]
  C --> C1["03 人体骨架"]
  C --> C2["09 多模态"]
  C --> C3["07 早期识别"]
  A --> D["能给模型多少监督"]
  D --> D1["04 减少标注"]
  D --> D2["05 少样本"]
  D --> D3["06 未见类别"]
  A --> E["10 计算成本"]
  C1 -. "SkeletonContext" .-> D3
  D2 -. "CLIP-FSAR" .-> C2
  B2 -. "VideoMamba" .-> E
  C1 -. "ProtoGCN" .-> B3
```

实线是阅读分组，虚线标出能同时回答两个问题的论文。比如 SkeletonContext 用人体骨架识别训练阶段留出的动作类，既可以问它怎样处理关节，也可以问它怎样推广到新类。

## 最容易混淆的三组问题

- **04、05、06**　先检查测试动作在下游训练时是否出现过。SVFormer 只给已知类别的一小部分视频贴标签。少样本识别会给新类别几条示范。零样本识别不给新类别视频示范，但通常提供类别名或描述。
- **02、07**　长时建模关心信息跨多远，早期识别关心哪些未来画面严禁使用。一个模型能处理几分钟视频，也可能依赖结尾才能给出答案。
- **03、09**　只给关节坐标就可以做骨架识别。再引入声音、图像或文本时，还要交代每种信息在训练和推理的哪个阶段使用。

## 20 篇论文与原文

每篇笔记保留任务、输入输出、数据划分、技术路线、实验表格、局限、后续工作和汇报讲法。跨论文的数字只作有条件的对照。表内的项目页单独标出，EAST 暂未核实可运行实现。

| 论文笔记 | 会议或期刊 | 问题编号 | 原文与作者仓库 |
| --- | --- | --- | --- |
| [10 VideoMAE V2](../papers/10-VideoMAE-V2/README.md) | CVPR 2023 | 04、10 | [发表页](https://openaccess.thecvf.com/content/CVPR2023/html/Wang_VideoMAE_V2_Scaling_Video_Masked_Autoencoders_With_Dual_Masking_CVPR_2023_paper.html) / [PDF](https://arxiv.org/pdf/2303.16727) / [代码](https://github.com/OpenGVLab/VideoMAEv2) |
| [11 InternVideo2](../papers/11-InternVideo2/README.md) | ECCV 2024 | 01 | [发表页](https://www.ecva.net/papers/eccv_2024/papers_ECCV/papers/11491.pdf) / [PDF](https://arxiv.org/pdf/2403.15377) / [代码](https://github.com/OpenGVLab/InternVideo/tree/main/InternVideo2) |
| [18 ProtoGCN](../papers/18-ProtoGCN/README.md) | CVPR 2025 | 03、08 | [发表页](https://openaccess.thecvf.com/content/CVPR2025/html/Liu_Revealing_Key_Details_to_See_Differences_A_Novel_Prototypical_Perspective_CVPR_2025_paper.html) / [PDF](https://arxiv.org/pdf/2411.18941) / [代码](https://github.com/firework8/ProtoGCN) |
| [20 TemPr](../papers/20-TemPr/README.md) | CVPR 2023 | 07 | [发表页](https://openaccess.thecvf.com/content/CVPR2023/html/Stergiou_The_Wisdom_of_Crowds_Temporal_Progressive_Attention_for_Early_Action_CVPR_2023_paper.html) / [PDF](https://arxiv.org/pdf/2204.13340) / [代码](https://github.com/alexandrosstergiou/progressive-action-prediction) |
| [23 SimMMDG](../papers/23-SimMMDG/README.md) | NeurIPS 2023 | 09 | [发表页](https://proceedings.neurips.cc/paper_files/paper/2023/hash/f88bec15cc4cb56b432ee040bb63f94f-Abstract-Conference.html) / [PDF](https://arxiv.org/pdf/2310.19795) / [代码](https://github.com/donghao51/SimMMDG) |
| [25 TEAM](../papers/25-TEAM/README.md) | CVPR 2025 | 05 | [发表页](https://openaccess.thecvf.com/content/CVPR2025/html/Lee_Temporal_Alignment-Free_Video_Matching_for_Few-shot_Action_Recognition_CVPR_2025_paper.html) / [PDF](https://openaccess.thecvf.com/content/CVPR2025/papers/Lee_Temporal_Alignment-Free_Video_Matching_for_Few-shot_Action_Recognition_CVPR_2025_paper.pdf) / [代码](https://github.com/leesb7426/TEAM) |
| [26 ViFi-CLIP](../papers/26-ViFi-CLIP/README.md) | CVPR 2023 | 01、06 | [发表页](https://openaccess.thecvf.com/content/CVPR2023/html/Rasheed_Fine-Tuned_CLIP_Models_Are_Efficient_Video_Learners_CVPR_2023_paper.html) / [PDF](https://arxiv.org/pdf/2212.03640) / [代码](https://github.com/muzairkhattak/ViFi-CLIP) |
| [27 FROSTER](../papers/27-FROSTER/README.md) | ICLR 2024 | 06 | [发表页](https://proceedings.iclr.cc/paper_files/paper/2024/hash/382e8f8ad004bee5780350f032f6af48-Abstract-Conference.html) / [PDF](https://arxiv.org/pdf/2402.03241) / [代码](https://github.com/Visual-AI/FROSTER) |
| [28 SkeletonContext](../papers/28-SkeletonContext/README.md) | CVPR 2026 | 03、06 | [发表页](https://openaccess.thecvf.com/content/CVPR2026/html/Wang_SkeletonContext_Skeleton-side_Context_Prompt_Learning_for_Zero-Shot_Skeleton-based_Action_Recognition_CVPR_2026_paper.html) / [PDF](https://openaccess.thecvf.com/content/CVPR2026/papers/Wang_SkeletonContext_Skeleton-side_Context_Prompt_Learning_for_Zero-Shot_Skeleton-based_Action_Recognition_CVPR_2026_paper.pdf) / [代码](https://github.com/NingWang2049/skeletoncontext) |
| [30 CPR-Coach](../papers/30-CPR-Coach/README.md) | CVPR 2024 | 08、09 | [发表页](https://openaccess.thecvf.com/content/CVPR2024/html/Wang_CPR-Coach_Recognizing_Composite_Error_Actions_based_on_Single-class_Training_CVPR_2024_paper.html) / [PDF](https://openaccess.thecvf.com/content/CVPR2024/papers/Wang_CPR-Coach_Recognizing_Composite_Error_Actions_based_on_Single-class_Training_CVPR_2024_paper.pdf) / [代码](https://github.com/Shunli-Wang/CPR-Coach/tree/main/code) |
| [31 InternVideo-Next](../papers/31-InternVideo-Next/README.md) | CVPR 2026 | 01、02、04 | [发表页](https://openaccess.thecvf.com/content/CVPR2026/html/Wang_InternVideo-Next_Towards_World-Understanding_Video_Models_CVPR_2026_paper.html) / [PDF](https://openaccess.thecvf.com/content/CVPR2026/papers/Wang_InternVideo-Next_Towards_World-Understanding_Video_Models_CVPR_2026_paper.pdf) / [代码](https://github.com/OpenGVLab/InternVideo/tree/main/InternVideo-Next) |
| [32 VideoMamba](../papers/32-VideoMamba/README.md) | ECCV 2024 | 02、10 | [发表页](https://www.ecva.net/papers/eccv_2024/papers_ECCV/papers/03773.pdf) / [PDF](https://arxiv.org/pdf/2403.06977) / [代码](https://github.com/OpenGVLab/VideoMamba) |
| [33 SkateFormer](../papers/33-SkateFormer/README.md) | ECCV 2024 | 03、10 | [发表页](https://www.ecva.net/papers/eccv_2024/papers_ECCV/papers/05796.pdf) / [PDF](https://arxiv.org/pdf/2403.09508) / [代码](https://github.com/KAIST-VICLab/SkateFormer) |
| [34 SVFormer](../papers/34-SVFormer/README.md) | CVPR 2023 | 04 | [发表页](https://openaccess.thecvf.com/content/CVPR2023/html/Xing_SVFormer_Semi-Supervised_Video_Transformer_for_Action_Recognition_CVPR_2023_paper.html) / [PDF](https://arxiv.org/pdf/2211.13222) / [代码](https://github.com/ChenHsing/SVFormer) |
| [35 CLIP-FSAR](../papers/35-CLIP-FSAR/README.md) | IJCV 2024 | 05、09 | [发表页](https://doi.org/10.1007/s11263-023-01917-4) / [PDF](https://arxiv.org/pdf/2303.02982) / [代码](https://github.com/alibaba-mmai-research/CLIP-FSAR) |
| [36 MPL](../papers/36-MPL/README.md) | CVPR 2026 | 05 | [发表页](https://openaccess.thecvf.com/content/CVPR2026/html/Yang_MPL_Match-guided_Prototype_Learning_for_Few-shot_Action_Recognition_CVPR_2026_paper.html) / [PDF](https://openaccess.thecvf.com/content/CVPR2026/papers/Yang_MPL_Match-guided_Prototype_Learning_for_Few-shot_Action_Recognition_CVPR_2026_paper.pdf) / [代码](https://github.com/jayzh-research/MPL-FSAR) |
| [37 EAST](../papers/37-EAST/README.md) | ICLR 2026 | 07 | [发表页](https://proceedings.iclr.cc/paper_files/paper/2026/hash/d56ea595db387181a59d9a33c6036554-Abstract-Conference.html) / [PDF](https://arxiv.org/pdf/2604.18367) / [作者项目页](https://github.com/ivasovic/EAST) |
| [38 Frame2Freq](../papers/38-Frame2Freq/README.md) | CVPR 2026 | 08 | [发表页](https://openaccess.thecvf.com/content/CVPR2026/html/Ponbagavathi_Frame2Freq_Spectral_Adapters_for_Fine-Grained_Video_Understanding_CVPR_2026_paper.html) / [PDF](https://openaccess.thecvf.com/content/CVPR2026/papers/Ponbagavathi_Frame2Freq_Spectral_Adapters_for_Fine-Grained_Video_Understanding_CVPR_2026_paper.pdf) / [代码](https://github.com/th-nesh/Frame2Freq) |
| [39 TIM](../papers/39-TIM/README.md) | CVPR 2024 | 02、09 | [发表页](https://openaccess.thecvf.com/content/CVPR2024/html/Chalk_TIM_A_Time_Interval_Machine_for_Audio-Visual_Action_Recognition_CVPR_2024_paper.html) / [PDF](https://openaccess.thecvf.com/content/CVPR2024/papers/Chalk_TIM_A_Time_Interval_Machine_for_Audio-Visual_Action_Recognition_CVPR_2024_paper.pdf) / [代码](https://github.com/JacobChalk/TIM) |
| [40 LMFT](../papers/40-LMFT/README.md) | CVPR 2026 | 04、10 | [发表页](https://openaccess.thecvf.com/content/CVPR2026/html/Liu_Learnable_Motion-Focused_Tokenization_for_Effective_and_Efficient_Video_Unsupervised_Domain_CVPR_2026_paper.html) / [PDF](https://openaccess.thecvf.com/content/CVPR2026/papers/Liu_Learnable_Motion-Focused_Tokenization_for_Effective_and_Efficient_Video_Unsupervised_Domain_CVPR_2026_paper.pdf) / [代码](https://github.com/ywa826/lmft) |

旧笔记保留整理时的内容。后续对照见各问题页，尤其是[早期识别的两篇对照](07-早期动作识别/README.md)。PDF 版本及[离线阅读](../README.md#离线阅读)由仓库首页统一说明。
