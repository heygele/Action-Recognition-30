[返回 30 篇总目录](../README.md)　/　[研究任务](../01-研究任务/README.md) / [输入模态](../02-输入模态/README.md) / [学习范式](../03-学习范式/README.md) / [应用场景](../05-应用场景/README.md)

# 技术路线　网络怎样处理随时间变化的信息？

主干、输入处理、训练目标可以共存。读到 Transformer 时先问哪些元素在交换信息，读到多流时再问每路来自哪里。

本页共 30 篇不同论文，按 13 个标签重复列出。点论文名读笔记，点 PDF 看原文。

[3D CNN (5)](#3d-cnn)　[2D CNN (7)](#2d-cnn)　[双流与多流 (11)](#双流与多流)　[时序关系建模 (6)](#时序关系建模)　[Transformer (12)](#transformer)　[掩码建模 (3)](#掩码建模)　[视觉语言模型 (4)](#视觉语言模型)　[GCN (9)](#gcn)　[原型学习 (3)](#原型学习)　[点云网络 (1)](#点云网络)　[对比学习 (1)](#对比学习)　[提示学习 (1)](#提示学习)　[特征融合 (1)](#特征融合)

## 3D CNN

| 论文 | 会议 | 读它时想想 | 资源 |
| --- | --- | --- | --- |
| [01 C3D](../../papers/01-C3D/README.md) | ICCV 2015 | 连续看 16 帧，能学到单张照片里没有的东西吗？ | [发表页](https://openaccess.thecvf.com/content_iccv_2015/html/Tran_Learning_Spatiotemporal_Features_ICCV_2015_paper.html) / [PDF](https://arxiv.org/pdf/1412.0767) / [代码](https://github.com/facebookarchive/C3D) |
| [03 I3D](../../papers/03-I3D/README.md) | CVPR 2017 | 能把训练好的图像卷积核直接用到视频上吗？ | [发表页](https://openaccess.thecvf.com/content_cvpr_2017/html/Carreira_Quo_Vadis_Action_CVPR_2017_paper.html) / [PDF](https://arxiv.org/pdf/1705.07750) / [代码](https://github.com/google-deepmind/kinetics-i3d) |
| [05 SlowFast](../../papers/05-SlowFast/README.md) | ICCV 2019 | 为什么一条网络慢慢看，另一条要快快看？ | [发表页](https://openaccess.thecvf.com/content_ICCV_2019/html/Feichtenhofer_SlowFast_Networks_for_Video_Recognition_ICCV_2019_paper.html) / [PDF](https://arxiv.org/pdf/1812.03982) / [代码](https://github.com/facebookresearch/SlowFast) |
| [16 PoseC3D](../../papers/16-PoseC3D/README.md) | CVPR 2022 | 把关节画成一团团小光斑，能容忍定位误差吗？ | [发表页](https://openaccess.thecvf.com/content/CVPR2022/html/Duan_Revisiting_Skeleton-Based_Action_Recognition_CVPR_2022_paper.html) / [PDF](https://arxiv.org/pdf/2104.13586) / [代码](https://github.com/kennymckormick/pyskl) |
| [20 TemPr](../../papers/20-TemPr/README.md) | CVPR 2023 | 视频只播了十分之一，能认出已经开始的动作吗？ | [发表页](https://openaccess.thecvf.com/content/CVPR2023/html/Stergiou_The_Wisdom_of_Crowds_Temporal_Progressive_Attention_for_Early_Action_CVPR_2023_paper.html) / [PDF](https://arxiv.org/pdf/2204.13340) / [代码](https://github.com/alexandrosstergiou/progressive-action-prediction) |

## 2D CNN

| 论文 | 会议 | 读它时想想 | 资源 |
| --- | --- | --- | --- |
| [02 TSN](../../papers/02-TSN/README.md) | ECCV 2016 | 一段长视频只抽三小段，怎样训练才不浪费标签？ | [发表页](https://mlanthology.org/eccv/2016/wang2016eccv-temporal/) / [PDF](https://arxiv.org/pdf/1608.00859) / [代码](https://github.com/yjxiong/temporal-segment-networks) |
| [04 TRN](../../papers/04-TRN/README.md) | ECCV 2018 | 同样几张图，倒过来播放为什么就换了动作？ | [发表页](https://openaccess.thecvf.com/content_ECCV_2018/html/Bolei_Zhou_Temporal_Relational_Reasoning_ECCV_2018_paper.html) / [PDF](https://arxiv.org/pdf/1711.08496) / [代码](https://github.com/zhoubolei/TRN-pytorch) |
| [06 TSM](../../papers/06-TSM/README.md) | ICCV 2019 | 只搬动一部分特征，就能让二维网络看懂运动吗？ | [发表页](https://openaccess.thecvf.com/content_ICCV_2019/html/Lin_TSM_Temporal_Shift_Module_for_Efficient_Video_Understanding_ICCV_2019_paper.html) / [PDF](https://arxiv.org/pdf/1811.08383) / [代码](https://github.com/mit-han-lab/temporal-shift-module) |
| [22 EPIC-Fusion](../../papers/22-EPIC-Fusion/README.md) | ICCV 2019 | 手被水槽挡住了，流水声能不能帮你认出动作？ | [发表页](https://openaccess.thecvf.com/content_ICCV_2019/html/Kazakos_EPIC-Fusion_Audio-Visual_Temporal_Binding_for_Egocentric_Action_Recognition_ICCV_2019_paper.html) / [PDF](https://arxiv.org/pdf/1908.08498) / [代码](https://github.com/ekazakos/temporal-binding-network) |
| [24 TRX](../../papers/24-TRX/README.md) | CVPR 2021 | 每类只有五条示范，应该拿哪几帧来比？ | [发表页](https://openaccess.thecvf.com/content/CVPR2021/html/Perrett_Temporal-Relational_CrossTransformers_for_Few-Shot_Action_Recognition_CVPR_2021_paper.html) / [PDF](https://arxiv.org/pdf/2101.06184) / [代码](https://github.com/tobyperrett/trx) |
| [29 Assembly101](../../papers/29-Assembly101/README.md) | CVPR 2022 | 认出正在拧东西，为什么还不知道在装哪一个零件？ | [发表页](https://openaccess.thecvf.com/content/CVPR2022/html/Sener_Assembly101_A_Large-Scale_Multi-View_Video_Dataset_for_Understanding_Procedural_Activities_CVPR_2022_paper.html) / [PDF](https://assembly-101.github.io/assets/Assembly101.pdf) / [代码](https://github.com/assembly-101/assembly101-action-recognition) |
| [30 CPR-Coach](../../papers/30-CPR-Coach/README.md) | CVPR 2024 | 只见过一次犯一个错的示范，能找出同时出现的两种错误吗？ | [发表页](https://openaccess.thecvf.com/content/CVPR2024/html/Wang_CPR-Coach_Recognizing_Composite_Error_Actions_based_on_Single-class_Training_CVPR_2024_paper.html) / [PDF](https://openaccess.thecvf.com/content/CVPR2024/papers/Wang_CPR-Coach_Recognizing_Composite_Error_Actions_based_on_Single-class_Training_CVPR_2024_paper.pdf) / [代码](https://github.com/Shunli-Wang/CPR-Coach/tree/main/code) |

## 双流与多流

| 论文 | 会议 | 读它时想想 | 资源 |
| --- | --- | --- | --- |
| [02 TSN](../../papers/02-TSN/README.md) | ECCV 2016 | 一段长视频只抽三小段，怎样训练才不浪费标签？ | [发表页](https://mlanthology.org/eccv/2016/wang2016eccv-temporal/) / [PDF](https://arxiv.org/pdf/1608.00859) / [代码](https://github.com/yjxiong/temporal-segment-networks) |
| [03 I3D](../../papers/03-I3D/README.md) | CVPR 2017 | 能把训练好的图像卷积核直接用到视频上吗？ | [发表页](https://openaccess.thecvf.com/content_cvpr_2017/html/Carreira_Quo_Vadis_Action_CVPR_2017_paper.html) / [PDF](https://arxiv.org/pdf/1705.07750) / [代码](https://github.com/google-deepmind/kinetics-i3d) |
| [05 SlowFast](../../papers/05-SlowFast/README.md) | ICCV 2019 | 为什么一条网络慢慢看，另一条要快快看？ | [发表页](https://openaccess.thecvf.com/content_ICCV_2019/html/Feichtenhofer_SlowFast_Networks_for_Video_Recognition_ICCV_2019_paper.html) / [PDF](https://arxiv.org/pdf/1812.03982) / [代码](https://github.com/facebookresearch/SlowFast) |
| [13 2s-AGCN](../../papers/13-2s-AGCN/README.md) | CVPR 2019 | 两只手没有直接相连，模型能自己给它们连一条边吗？ | [发表页](https://openaccess.thecvf.com/content_CVPR_2019/html/Shi_Two-Stream_Adaptive_Graph_Convolutional_Networks_for_Skeleton-Based_Action_Recognition_CVPR_2019_paper.html) / [PDF](https://arxiv.org/pdf/1805.07694) / [代码](https://github.com/lshiwjx/2s-AGCN) |
| [14 MS-G3D](../../papers/14-MS-G3D/README.md) | CVPR 2020 | 隔着几帧、相距很远的关节，能不能直接交换信息？ | [发表页](https://openaccess.thecvf.com/content_CVPR_2020/html/Liu_Disentangling_and_Unifying_Graph_Convolutions_for_Skeleton-Based_Action_Recognition_CVPR_2020_paper.html) / [PDF](https://arxiv.org/pdf/2003.14111) / [代码](https://github.com/kenziyuliu/MS-G3D) |
| [15 CTR-GCN](../../papers/15-CTR-GCN/README.md) | ICCV 2021 | 看速度和看姿势，应该用同一张关节关系图吗？ | [发表页](https://openaccess.thecvf.com/content/ICCV2021/html/Chen_Channel-Wise_Topology_Refinement_Graph_Convolution_for_Skeleton-Based_Action_Recognition_ICCV_2021_paper.html) / [PDF](https://arxiv.org/pdf/2107.12213) / [代码](https://github.com/Uason-Chen/CTR-GCN) |
| [16 PoseC3D](../../papers/16-PoseC3D/README.md) | CVPR 2022 | 把关节画成一团团小光斑，能容忍定位误差吗？ | [发表页](https://openaccess.thecvf.com/content/CVPR2022/html/Duan_Revisiting_Skeleton-Based_Action_Recognition_CVPR_2022_paper.html) / [PDF](https://arxiv.org/pdf/2104.13586) / [代码](https://github.com/kennymckormick/pyskl) |
| [17 InfoGCN](../../papers/17-InfoGCN/README.md) | CVPR 2022 | 怎样让模型少记动作以外的细节？ | [发表页](https://openaccess.thecvf.com/content/CVPR2022/html/Chi_InfoGCN_Representation_Learning_for_Human_Skeleton-Based_Action_Recognition_CVPR_2022_paper.html) / [PDF](https://openaccess.thecvf.com/content/CVPR2022/papers/Chi_InfoGCN_Representation_Learning_for_Human_Skeleton-Based_Action_Recognition_CVPR_2022_paper.pdf) / [代码](https://github.com/stnoah1/infogcn) |
| [18 ProtoGCN](../../papers/18-ProtoGCN/README.md) | CVPR 2025 | 两个动作几乎一样，模型怎么抓住那一点区别？ | [发表页](https://openaccess.thecvf.com/content/CVPR2025/html/Liu_Revealing_Key_Details_to_See_Differences_A_Novel_Prototypical_Perspective_CVPR_2025_paper.html) / [PDF](https://arxiv.org/pdf/2411.18941) / [代码](https://github.com/firework8/ProtoGCN) |
| [22 EPIC-Fusion](../../papers/22-EPIC-Fusion/README.md) | ICCV 2019 | 手被水槽挡住了，流水声能不能帮你认出动作？ | [发表页](https://openaccess.thecvf.com/content_ICCV_2019/html/Kazakos_EPIC-Fusion_Audio-Visual_Temporal_Binding_for_Egocentric_Action_Recognition_ICCV_2019_paper.html) / [PDF](https://arxiv.org/pdf/1908.08498) / [代码](https://github.com/ekazakos/temporal-binding-network) |
| [23 SimMMDG](../../papers/23-SimMMDG/README.md) | NeurIPS 2023 | 换到陌生厨房，视频和声音还能互相帮忙吗？ | [发表页](https://proceedings.neurips.cc/paper_files/paper/2023/hash/f88bec15cc4cb56b432ee040bb63f94f-Abstract-Conference.html) / [PDF](https://arxiv.org/pdf/2310.19795) / [代码](https://github.com/donghao51/SimMMDG) |

## 时序关系建模

| 论文 | 会议 | 读它时想想 | 资源 |
| --- | --- | --- | --- |
| [04 TRN](../../papers/04-TRN/README.md) | ECCV 2018 | 同样几张图，倒过来播放为什么就换了动作？ | [发表页](https://openaccess.thecvf.com/content_ECCV_2018/html/Bolei_Zhou_Temporal_Relational_Reasoning_ECCV_2018_paper.html) / [PDF](https://arxiv.org/pdf/1711.08496) / [代码](https://github.com/zhoubolei/TRN-pytorch) |
| [06 TSM](../../papers/06-TSM/README.md) | ICCV 2019 | 只搬动一部分特征，就能让二维网络看懂运动吗？ | [发表页](https://openaccess.thecvf.com/content_ICCV_2019/html/Lin_TSM_Temporal_Shift_Module_for_Efficient_Video_Understanding_ICCV_2019_paper.html) / [PDF](https://arxiv.org/pdf/1811.08383) / [代码](https://github.com/mit-han-lab/temporal-shift-module) |
| [20 TemPr](../../papers/20-TemPr/README.md) | CVPR 2023 | 视频只播了十分之一，能认出已经开始的动作吗？ | [发表页](https://openaccess.thecvf.com/content/CVPR2023/html/Stergiou_The_Wisdom_of_Crowds_Temporal_Progressive_Attention_for_Early_Action_CVPR_2023_paper.html) / [PDF](https://arxiv.org/pdf/2204.13340) / [代码](https://github.com/alexandrosstergiou/progressive-action-prediction) |
| [21 GroupFormer](../../papers/21-GroupFormer/README.md) | ICCV 2021 | 同一场排球赛里，谁的动作最能说明全队在做什么？ | [发表页](https://openaccess.thecvf.com/content/ICCV2021/html/Li_GroupFormer_Group_Activity_Recognition_With_Clustered_Spatial-Temporal_Transformer_ICCV_2021_paper.html) / [PDF](https://arxiv.org/pdf/2108.12630) / [代码](https://github.com/xueyee/GroupFormer) |
| [25 TEAM](../../papers/25-TEAM/README.md) | CVPR 2025 | 两个人动作快慢不同，匹配时必须逐帧对齐吗？ | [发表页](https://openaccess.thecvf.com/content/CVPR2025/html/Lee_Temporal_Alignment-Free_Video_Matching_for_Few-shot_Action_Recognition_CVPR_2025_paper.html) / [PDF](https://openaccess.thecvf.com/content/CVPR2025/papers/Lee_Temporal_Alignment-Free_Video_Matching_for_Few-shot_Action_Recognition_CVPR_2025_paper.pdf) / [代码](https://github.com/leesb7426/TEAM) |
| [29 Assembly101](../../papers/29-Assembly101/README.md) | CVPR 2022 | 认出正在拧东西，为什么还不知道在装哪一个零件？ | [发表页](https://openaccess.thecvf.com/content/CVPR2022/html/Sener_Assembly101_A_Large-Scale_Multi-View_Video_Dataset_for_Understanding_Procedural_Activities_CVPR_2022_paper.html) / [PDF](https://assembly-101.github.io/assets/Assembly101.pdf) / [代码](https://github.com/assembly-101/assembly101-action-recognition) |

## Transformer

| 论文 | 会议 | 读它时想想 | 资源 |
| --- | --- | --- | --- |
| [07 TimeSformer](../../papers/07-TimeSformer/README.md) | ICML 2021 | 注意力先看同一位置的过去，还是先看整张图？ | [发表页](https://proceedings.mlr.press/v139/bertasius21a.html) / [PDF](https://arxiv.org/pdf/2102.05095) / [代码](https://github.com/facebookresearch/TimeSformer) |
| [08 Video Swin](../../papers/08-Video-Swin/README.md) | CVPR 2022 | 只在小窗口里计算注意力，窗口外的手怎么办？ | [发表页](https://openaccess.thecvf.com/content/CVPR2022/html/Liu_Video_Swin_Transformer_CVPR_2022_paper.html) / [PDF](https://arxiv.org/pdf/2106.13230) / [代码](https://github.com/SwinTransformer/Video-Swin-Transformer) |
| [09 VideoMAE](../../papers/09-VideoMAE/README.md) | NeurIPS 2022 | 遮掉九成视频，网络还能学到动作吗？ | [发表页](https://proceedings.neurips.cc/paper_files/paper/2022/hash/416f9cb3276121c42eebb86352a4354a-Abstract.html) / [PDF](https://arxiv.org/pdf/2203.12602) / [代码](https://github.com/MCG-NJU/VideoMAE) |
| [10 VideoMAE V2](../../papers/10-VideoMAE-V2/README.md) | CVPR 2023 | 编码器已经很省了，为什么解码器还要再遮一次？ | [发表页](https://openaccess.thecvf.com/content/CVPR2023/html/Wang_VideoMAE_V2_Scaling_Video_Masked_Autoencoders_With_Dual_Masking_CVPR_2023_paper.html) / [PDF](https://arxiv.org/pdf/2303.16727) / [代码](https://github.com/OpenGVLab/VideoMAEv2) |
| [11 InternVideo2](../../papers/11-InternVideo2/README.md) | ECCV 2024 | 一个视频模型怎样兼顾动作分类、检索和对话？ | [发表页](https://www.ecva.net/papers/eccv_2024/papers_ECCV/papers/11491.pdf) / [PDF](https://arxiv.org/pdf/2403.15377) / [代码](https://github.com/OpenGVLab/InternVideo/tree/main/InternVideo2) |
| [19 P4Transformer](../../papers/19-P4Transformer/README.md) | CVPR 2021 | 点云里没有固定关节编号，怎么跟踪运动？ | [发表页](https://openaccess.thecvf.com/content/CVPR2021/html/Fan_Point_4D_Transformer_Networks_for_Spatio-Temporal_Modeling_in_Point_Cloud_CVPR_2021_paper.html) / [PDF](https://openaccess.thecvf.com/content/CVPR2021/papers/Fan_Point_4D_Transformer_Networks_for_Spatio-Temporal_Modeling_in_Point_Cloud_CVPR_2021_paper.pdf) / [代码](https://github.com/hehefan/P4Transformer) |
| [20 TemPr](../../papers/20-TemPr/README.md) | CVPR 2023 | 视频只播了十分之一，能认出已经开始的动作吗？ | [发表页](https://openaccess.thecvf.com/content/CVPR2023/html/Stergiou_The_Wisdom_of_Crowds_Temporal_Progressive_Attention_for_Early_Action_CVPR_2023_paper.html) / [PDF](https://arxiv.org/pdf/2204.13340) / [代码](https://github.com/alexandrosstergiou/progressive-action-prediction) |
| [21 GroupFormer](../../papers/21-GroupFormer/README.md) | ICCV 2021 | 同一场排球赛里，谁的动作最能说明全队在做什么？ | [发表页](https://openaccess.thecvf.com/content/ICCV2021/html/Li_GroupFormer_Group_Activity_Recognition_With_Clustered_Spatial-Temporal_Transformer_ICCV_2021_paper.html) / [PDF](https://arxiv.org/pdf/2108.12630) / [代码](https://github.com/xueyee/GroupFormer) |
| [24 TRX](../../papers/24-TRX/README.md) | CVPR 2021 | 每类只有五条示范，应该拿哪几帧来比？ | [发表页](https://openaccess.thecvf.com/content/CVPR2021/html/Perrett_Temporal-Relational_CrossTransformers_for_Few-Shot_Action_Recognition_CVPR_2021_paper.html) / [PDF](https://arxiv.org/pdf/2101.06184) / [代码](https://github.com/tobyperrett/trx) |
| [25 TEAM](../../papers/25-TEAM/README.md) | CVPR 2025 | 两个人动作快慢不同，匹配时必须逐帧对齐吗？ | [发表页](https://openaccess.thecvf.com/content/CVPR2025/html/Lee_Temporal_Alignment-Free_Video_Matching_for_Few-shot_Action_Recognition_CVPR_2025_paper.html) / [PDF](https://openaccess.thecvf.com/content/CVPR2025/papers/Lee_Temporal_Alignment-Free_Video_Matching_for_Few-shot_Action_Recognition_CVPR_2025_paper.pdf) / [代码](https://github.com/leesb7426/TEAM) |
| [26 ViFi-CLIP](../../papers/26-ViFi-CLIP/README.md) | CVPR 2023 | 把图文模型拿来认视频，先做普通微调能走多远？ | [发表页](https://openaccess.thecvf.com/content/CVPR2023/html/Rasheed_Fine-Tuned_CLIP_Models_Are_Efficient_Video_Learners_CVPR_2023_paper.html) / [PDF](https://arxiv.org/pdf/2212.03640) / [代码](https://github.com/muzairkhattak/ViFi-CLIP) |
| [27 FROSTER](../../papers/27-FROSTER/README.md) | ICLR 2024 | 学会当前动作后，怎样少忘记没训练过的类别？ | [发表页](https://proceedings.iclr.cc/paper_files/paper/2024/hash/382e8f8ad004bee5780350f032f6af48-Abstract-Conference.html) / [PDF](https://arxiv.org/pdf/2402.03241) / [代码](https://github.com/Visual-AI/FROSTER) |

## 掩码建模

| 论文 | 会议 | 读它时想想 | 资源 |
| --- | --- | --- | --- |
| [09 VideoMAE](../../papers/09-VideoMAE/README.md) | NeurIPS 2022 | 遮掉九成视频，网络还能学到动作吗？ | [发表页](https://proceedings.neurips.cc/paper_files/paper/2022/hash/416f9cb3276121c42eebb86352a4354a-Abstract.html) / [PDF](https://arxiv.org/pdf/2203.12602) / [代码](https://github.com/MCG-NJU/VideoMAE) |
| [10 VideoMAE V2](../../papers/10-VideoMAE-V2/README.md) | CVPR 2023 | 编码器已经很省了，为什么解码器还要再遮一次？ | [发表页](https://openaccess.thecvf.com/content/CVPR2023/html/Wang_VideoMAE_V2_Scaling_Video_Masked_Autoencoders_With_Dual_Masking_CVPR_2023_paper.html) / [PDF](https://arxiv.org/pdf/2303.16727) / [代码](https://github.com/OpenGVLab/VideoMAEv2) |
| [11 InternVideo2](../../papers/11-InternVideo2/README.md) | ECCV 2024 | 一个视频模型怎样兼顾动作分类、检索和对话？ | [发表页](https://www.ecva.net/papers/eccv_2024/papers_ECCV/papers/11491.pdf) / [PDF](https://arxiv.org/pdf/2403.15377) / [代码](https://github.com/OpenGVLab/InternVideo/tree/main/InternVideo2) |

## 视觉语言模型

| 论文 | 会议 | 读它时想想 | 资源 |
| --- | --- | --- | --- |
| [11 InternVideo2](../../papers/11-InternVideo2/README.md) | ECCV 2024 | 一个视频模型怎样兼顾动作分类、检索和对话？ | [发表页](https://www.ecva.net/papers/eccv_2024/papers_ECCV/papers/11491.pdf) / [PDF](https://arxiv.org/pdf/2403.15377) / [代码](https://github.com/OpenGVLab/InternVideo/tree/main/InternVideo2) |
| [26 ViFi-CLIP](../../papers/26-ViFi-CLIP/README.md) | CVPR 2023 | 把图文模型拿来认视频，先做普通微调能走多远？ | [发表页](https://openaccess.thecvf.com/content/CVPR2023/html/Rasheed_Fine-Tuned_CLIP_Models_Are_Efficient_Video_Learners_CVPR_2023_paper.html) / [PDF](https://arxiv.org/pdf/2212.03640) / [代码](https://github.com/muzairkhattak/ViFi-CLIP) |
| [27 FROSTER](../../papers/27-FROSTER/README.md) | ICLR 2024 | 学会当前动作后，怎样少忘记没训练过的类别？ | [发表页](https://proceedings.iclr.cc/paper_files/paper/2024/hash/382e8f8ad004bee5780350f032f6af48-Abstract-Conference.html) / [PDF](https://arxiv.org/pdf/2402.03241) / [代码](https://github.com/Visual-AI/FROSTER) |
| [28 SkeletonContext](../../papers/28-SkeletonContext/README.md) | CVPR 2026 | 骨架看不见杯子，类别文字能给动作补多少线索？ | [发表页](https://openaccess.thecvf.com/content/CVPR2026/html/Wang_SkeletonContext_Skeleton-side_Context_Prompt_Learning_for_Zero-Shot_Skeleton-based_Action_Recognition_CVPR_2026_paper.html) / [PDF](https://openaccess.thecvf.com/content/CVPR2026/papers/Wang_SkeletonContext_Skeleton-side_Context_Prompt_Learning_for_Zero-Shot_Skeleton-based_Action_Recognition_CVPR_2026_paper.pdf) / [代码](https://github.com/NingWang2049/skeletoncontext) |

## GCN

| 论文 | 会议 | 读它时想想 | 资源 |
| --- | --- | --- | --- |
| [12 ST-GCN](../../papers/12-ST-GCN/README.md) | AAAI 2018 | 只看一个会动的火柴人，能认出他在鼓掌吗？ | [发表页](https://aaai.org/papers/12328-spatial-temporal-graph-convolutional-networks-for-skeleton-based-action-recognition/) / [PDF](https://arxiv.org/pdf/1801.07455) / [代码](https://github.com/yysijie/st-gcn) |
| [13 2s-AGCN](../../papers/13-2s-AGCN/README.md) | CVPR 2019 | 两只手没有直接相连，模型能自己给它们连一条边吗？ | [发表页](https://openaccess.thecvf.com/content_CVPR_2019/html/Shi_Two-Stream_Adaptive_Graph_Convolutional_Networks_for_Skeleton-Based_Action_Recognition_CVPR_2019_paper.html) / [PDF](https://arxiv.org/pdf/1805.07694) / [代码](https://github.com/lshiwjx/2s-AGCN) |
| [14 MS-G3D](../../papers/14-MS-G3D/README.md) | CVPR 2020 | 隔着几帧、相距很远的关节，能不能直接交换信息？ | [发表页](https://openaccess.thecvf.com/content_CVPR_2020/html/Liu_Disentangling_and_Unifying_Graph_Convolutions_for_Skeleton-Based_Action_Recognition_CVPR_2020_paper.html) / [PDF](https://arxiv.org/pdf/2003.14111) / [代码](https://github.com/kenziyuliu/MS-G3D) |
| [15 CTR-GCN](../../papers/15-CTR-GCN/README.md) | ICCV 2021 | 看速度和看姿势，应该用同一张关节关系图吗？ | [发表页](https://openaccess.thecvf.com/content/ICCV2021/html/Chen_Channel-Wise_Topology_Refinement_Graph_Convolution_for_Skeleton-Based_Action_Recognition_ICCV_2021_paper.html) / [PDF](https://arxiv.org/pdf/2107.12213) / [代码](https://github.com/Uason-Chen/CTR-GCN) |
| [17 InfoGCN](../../papers/17-InfoGCN/README.md) | CVPR 2022 | 怎样让模型少记动作以外的细节？ | [发表页](https://openaccess.thecvf.com/content/CVPR2022/html/Chi_InfoGCN_Representation_Learning_for_Human_Skeleton-Based_Action_Recognition_CVPR_2022_paper.html) / [PDF](https://openaccess.thecvf.com/content/CVPR2022/papers/Chi_InfoGCN_Representation_Learning_for_Human_Skeleton-Based_Action_Recognition_CVPR_2022_paper.pdf) / [代码](https://github.com/stnoah1/infogcn) |
| [18 ProtoGCN](../../papers/18-ProtoGCN/README.md) | CVPR 2025 | 两个动作几乎一样，模型怎么抓住那一点区别？ | [发表页](https://openaccess.thecvf.com/content/CVPR2025/html/Liu_Revealing_Key_Details_to_See_Differences_A_Novel_Prototypical_Perspective_CVPR_2025_paper.html) / [PDF](https://arxiv.org/pdf/2411.18941) / [代码](https://github.com/firework8/ProtoGCN) |
| [28 SkeletonContext](../../papers/28-SkeletonContext/README.md) | CVPR 2026 | 骨架看不见杯子，类别文字能给动作补多少线索？ | [发表页](https://openaccess.thecvf.com/content/CVPR2026/html/Wang_SkeletonContext_Skeleton-side_Context_Prompt_Learning_for_Zero-Shot_Skeleton-based_Action_Recognition_CVPR_2026_paper.html) / [PDF](https://openaccess.thecvf.com/content/CVPR2026/papers/Wang_SkeletonContext_Skeleton-side_Context_Prompt_Learning_for_Zero-Shot_Skeleton-based_Action_Recognition_CVPR_2026_paper.pdf) / [代码](https://github.com/NingWang2049/skeletoncontext) |
| [29 Assembly101](../../papers/29-Assembly101/README.md) | CVPR 2022 | 认出正在拧东西，为什么还不知道在装哪一个零件？ | [发表页](https://openaccess.thecvf.com/content/CVPR2022/html/Sener_Assembly101_A_Large-Scale_Multi-View_Video_Dataset_for_Understanding_Procedural_Activities_CVPR_2022_paper.html) / [PDF](https://assembly-101.github.io/assets/Assembly101.pdf) / [代码](https://github.com/assembly-101/assembly101-action-recognition) |
| [30 CPR-Coach](../../papers/30-CPR-Coach/README.md) | CVPR 2024 | 只见过一次犯一个错的示范，能找出同时出现的两种错误吗？ | [发表页](https://openaccess.thecvf.com/content/CVPR2024/html/Wang_CPR-Coach_Recognizing_Composite_Error_Actions_based_on_Single-class_Training_CVPR_2024_paper.html) / [PDF](https://openaccess.thecvf.com/content/CVPR2024/papers/Wang_CPR-Coach_Recognizing_Composite_Error_Actions_based_on_Single-class_Training_CVPR_2024_paper.pdf) / [代码](https://github.com/Shunli-Wang/CPR-Coach/tree/main/code) |

## 原型学习

| 论文 | 会议 | 读它时想想 | 资源 |
| --- | --- | --- | --- |
| [18 ProtoGCN](../../papers/18-ProtoGCN/README.md) | CVPR 2025 | 两个动作几乎一样，模型怎么抓住那一点区别？ | [发表页](https://openaccess.thecvf.com/content/CVPR2025/html/Liu_Revealing_Key_Details_to_See_Differences_A_Novel_Prototypical_Perspective_CVPR_2025_paper.html) / [PDF](https://arxiv.org/pdf/2411.18941) / [代码](https://github.com/firework8/ProtoGCN) |
| [24 TRX](../../papers/24-TRX/README.md) | CVPR 2021 | 每类只有五条示范，应该拿哪几帧来比？ | [发表页](https://openaccess.thecvf.com/content/CVPR2021/html/Perrett_Temporal-Relational_CrossTransformers_for_Few-Shot_Action_Recognition_CVPR_2021_paper.html) / [PDF](https://arxiv.org/pdf/2101.06184) / [代码](https://github.com/tobyperrett/trx) |
| [25 TEAM](../../papers/25-TEAM/README.md) | CVPR 2025 | 两个人动作快慢不同，匹配时必须逐帧对齐吗？ | [发表页](https://openaccess.thecvf.com/content/CVPR2025/html/Lee_Temporal_Alignment-Free_Video_Matching_for_Few-shot_Action_Recognition_CVPR_2025_paper.html) / [PDF](https://openaccess.thecvf.com/content/CVPR2025/papers/Lee_Temporal_Alignment-Free_Video_Matching_for_Few-shot_Action_Recognition_CVPR_2025_paper.pdf) / [代码](https://github.com/leesb7426/TEAM) |

## 点云网络

| 论文 | 会议 | 读它时想想 | 资源 |
| --- | --- | --- | --- |
| [19 P4Transformer](../../papers/19-P4Transformer/README.md) | CVPR 2021 | 点云里没有固定关节编号，怎么跟踪运动？ | [发表页](https://openaccess.thecvf.com/content/CVPR2021/html/Fan_Point_4D_Transformer_Networks_for_Spatio-Temporal_Modeling_in_Point_Cloud_CVPR_2021_paper.html) / [PDF](https://openaccess.thecvf.com/content/CVPR2021/papers/Fan_Point_4D_Transformer_Networks_for_Spatio-Temporal_Modeling_in_Point_Cloud_CVPR_2021_paper.pdf) / [代码](https://github.com/hehefan/P4Transformer) |

## 对比学习

| 论文 | 会议 | 读它时想想 | 资源 |
| --- | --- | --- | --- |
| [23 SimMMDG](../../papers/23-SimMMDG/README.md) | NeurIPS 2023 | 换到陌生厨房，视频和声音还能互相帮忙吗？ | [发表页](https://proceedings.neurips.cc/paper_files/paper/2023/hash/f88bec15cc4cb56b432ee040bb63f94f-Abstract-Conference.html) / [PDF](https://arxiv.org/pdf/2310.19795) / [代码](https://github.com/donghao51/SimMMDG) |

## 提示学习

| 论文 | 会议 | 读它时想想 | 资源 |
| --- | --- | --- | --- |
| [28 SkeletonContext](../../papers/28-SkeletonContext/README.md) | CVPR 2026 | 骨架看不见杯子，类别文字能给动作补多少线索？ | [发表页](https://openaccess.thecvf.com/content/CVPR2026/html/Wang_SkeletonContext_Skeleton-side_Context_Prompt_Learning_for_Zero-Shot_Skeleton-based_Action_Recognition_CVPR_2026_paper.html) / [PDF](https://openaccess.thecvf.com/content/CVPR2026/papers/Wang_SkeletonContext_Skeleton-side_Context_Prompt_Learning_for_Zero-Shot_Skeleton-based_Action_Recognition_CVPR_2026_paper.pdf) / [代码](https://github.com/NingWang2049/skeletoncontext) |

## 特征融合

| 论文 | 会议 | 读它时想想 | 资源 |
| --- | --- | --- | --- |
| [30 CPR-Coach](../../papers/30-CPR-Coach/README.md) | CVPR 2024 | 只见过一次犯一个错的示范，能找出同时出现的两种错误吗？ | [发表页](https://openaccess.thecvf.com/content/CVPR2024/html/Wang_CPR-Coach_Recognizing_Composite_Error_Actions_based_on_Single-class_Training_CVPR_2024_paper.html) / [PDF](https://openaccess.thecvf.com/content/CVPR2024/papers/Wang_CPR-Coach_Recognizing_Composite_Error_Actions_based_on_Single-class_Training_CVPR_2024_paper.pdf) / [代码](https://github.com/Shunli-Wang/CPR-Coach/tree/main/code) |
