# 视频动作识别的 30 篇代表性论文

拿起杯子和放下杯子，可能只差几张画面的先后顺序。模型看了哪些帧，又怎样把它们连成一个动作？这里从这个问题出发，整理了 2015 至 2026 年正式发表的 30 篇论文。

**按问题找论文**　点下表的维度，或直接在[论文总表](#论文总表)中找模型名。每篇有原文、作者代码、数据划分、架构图解、实验对照、后续进展和一段口头讲法。

| 分类入口 | 先想一个问题 | 举例 |
| --- | --- | --- |
| [研究任务](01-研究任务/README.md) | 模型要回答什么问题？ | 早期动作识别、群体动作识别、细粒度识别 |
| [输入模态](02-输入模态/README.md) | 模型从视频里读取什么信息？ | RGB、光流、骨架、深度与点云、音频 |
| [学习范式](03-学习范式/README.md) | 训练时可以看到哪些标签和示范？ | 监督、自监督、少样本、零样本、域泛化 |
| [技术路线](04-技术路线/README.md) | 网络怎样处理随时间变化的信息？ | 卷积、图网络、Transformer、视觉语言模型 |
| [应用场景](05-应用场景/README.md) | 论文实际在哪些视频场景里评估？ | 第一视角、体育运动、装配操作、医学技能训练 |

例如 [EPIC-Fusion](papers/22-EPIC-Fusion/README.md) 同时出现在组合动作识别、音频、监督学习、多流网络和第一视角等索引中。点进去是同一份笔记。一篇只计一次，目录编号不代表重要性。

## 研究方向分类树

```text
视频理解
└── 视频动作识别
    ├── 研究任务
    │   └── 单标签识别、细粒度识别、多标签识别、在线识别、开放词汇识别、早期动作识别、群体动作识别、个体动作识别、组合动作识别、跨域识别
    ├── 输入模态
    │   └── RGB、光流、多模态、音频、文本、骨架、深度与点云
    ├── 学习范式
    │   └── 监督学习、迁移学习、自监督学习、视觉语言预训练、域泛化、少样本学习、零样本学习、知识蒸馏、广义零样本学习、组合泛化
    ├── 技术路线
    │   └── 3D CNN、2D CNN、双流与多流、时序关系建模、Transformer、掩码建模、视觉语言模型、GCN、原型学习、点云网络、对比学习、提示学习、特征融合
    └── 应用场景
        └── 通用视频、体育运动、人手与物体、日常活动、第一视角、室内人体动作、群体互动、厨房操作、跨环境、装配操作、医学技能训练
```

## 论文关系图

箭头上的文字说明两篇可以怎样对照。图中同时有方法延续和问题比较，不能把所有箭头都读成代码继承。

以下五张小图覆盖全部 30 篇，点击感兴趣的问题展开。

<details>
<summary>视频的时间信息从哪里来？</summary>

```mermaid
flowchart TD
  C["C3D"] -->|图像权重扩展到视频| I["I3D"]
  I -->|双流分别读取什么| SF["SlowFast"]
  S["TSN"] -->|保留顺序| TR["TRN"]
  S -->|交换邻帧特征| T["TSM"]
  T -->|在线输入和前缀有何区别| P["TemPr"]
  SF -->|不同时间尺度| P
```

</details>

<details>
<summary>视频模型怎样学习表示？</summary>

```mermaid
flowchart TD
  T["TimeSformer"] -->|注意力放在哪里| W["Video Swin"]
  T -->|从监督分类到重建| M["VideoMAE"]
  M -->|减少解码开销| V["VideoMAE V2"]
  V -->|比较不同训练目标| A["InternVideo2"]
  W -->|局部窗口与大规模预训练| A
```

</details>

<details>
<summary>骨架、姿态和点云怎样表示运动？</summary>

```mermaid
flowchart TD
  S["ST-GCN"] -->|调整连接| A["2s-AGCN"]
  S -->|直接跨帧连边| M["MS-G3D"]
  A -->|每个通道分别调整| C["CTR-GCN"]
  C -->|约束隐变量| I["InfoGCN"]
  C -->|重建关系模式| R["ProtoGCN"]
  S -->|坐标变成热图| P["PoseC3D"]
  S -->|对照无固定关节编号的输入| D["P4Transformer"]
```

</details>

<details>
<summary>测试类别没见过或示范很少怎么办？</summary>

```mermaid
flowchart TD
  R["TRN"] -->|比较有序帧组| X["TRX"]
  X -->|固定数量的模式| M["TEAM"]
  V["ViFi-CLIP"] -->|保留教师知识| F["FROSTER"]
  V -->|对照骨架与文字| S["SkeletonContext"]
```

</details>

<details>
<summary>换到实际场景以后怎样设计实验？</summary>

```mermaid
flowchart TD
  T["TSN"] -->|声音与画面| E["EPIC-Fusion"]
  E -->|换厨房再测| D["SimMMDG"]
  E -->|对照动词和物体| A["Assembly101"]
  X["TSM"] -->|视频识别基线| A
  X -->|从单标签到多标签| C["CPR-Coach"]
  S["ST-GCN"] -->|单错特征| C
  S -->|从人体内部到多人交互| G["GroupFormer"]
```

</details>

## 论文总表

收录来自 CVPR、ICCV、ECCV、AAAI、ICML、NeurIPS 和 ICLR 的正式论文。PDF 有些是作者公开版本，发表记录另列。数字按笔记标出的版本、表格和设置引用。

### 视频里的运动和时间

| 笔记 | 会议 | 研究问题 | 论文与实现 |
| --- | --- | --- | --- |
| [01 C3D](papers/01-C3D/README.md) | ICCV 2015 | 连续看 16 帧，能学到单张照片里没有的东西吗？ | [发表页](https://openaccess.thecvf.com/content_iccv_2015/html/Tran_Learning_Spatiotemporal_Features_ICCV_2015_paper.html) / [PDF](https://arxiv.org/pdf/1412.0767) / [代码](https://github.com/facebookarchive/C3D) |
| [02 TSN](papers/02-TSN/README.md) | ECCV 2016 | 一段长视频只抽三小段，怎样训练才不浪费标签？ | [发表页](https://mlanthology.org/eccv/2016/wang2016eccv-temporal/) / [PDF](https://arxiv.org/pdf/1608.00859) / [代码](https://github.com/yjxiong/temporal-segment-networks) |
| [03 I3D](papers/03-I3D/README.md) | CVPR 2017 | 能把训练好的图像卷积核直接用到视频上吗？ | [发表页](https://openaccess.thecvf.com/content_cvpr_2017/html/Carreira_Quo_Vadis_Action_CVPR_2017_paper.html) / [PDF](https://arxiv.org/pdf/1705.07750) / [代码](https://github.com/google-deepmind/kinetics-i3d) |
| [04 TRN](papers/04-TRN/README.md) | ECCV 2018 | 同样几张图，倒过来播放为什么就换了动作？ | [发表页](https://openaccess.thecvf.com/content_ECCV_2018/html/Bolei_Zhou_Temporal_Relational_Reasoning_ECCV_2018_paper.html) / [PDF](https://arxiv.org/pdf/1711.08496) / [代码](https://github.com/zhoubolei/TRN-pytorch) |
| [05 SlowFast](papers/05-SlowFast/README.md) | ICCV 2019 | 为什么一条网络慢慢看，另一条要快快看？ | [发表页](https://openaccess.thecvf.com/content_ICCV_2019/html/Feichtenhofer_SlowFast_Networks_for_Video_Recognition_ICCV_2019_paper.html) / [PDF](https://arxiv.org/pdf/1812.03982) / [代码](https://github.com/facebookresearch/SlowFast) |
| [06 TSM](papers/06-TSM/README.md) | ICCV 2019 | 只搬动一部分特征，就能让二维网络看懂运动吗？ | [发表页](https://openaccess.thecvf.com/content_ICCV_2019/html/Lin_TSM_Temporal_Shift_Module_for_Efficient_Video_Understanding_ICCV_2019_paper.html) / [PDF](https://arxiv.org/pdf/1811.08383) / [代码](https://github.com/mit-han-lab/temporal-shift-module) |

### 时空注意力与视频预训练

| 笔记 | 会议 | 研究问题 | 论文与实现 |
| --- | --- | --- | --- |
| [07 TimeSformer](papers/07-TimeSformer/README.md) | ICML 2021 | 注意力先看同一位置的过去，还是先看整张图？ | [发表页](https://proceedings.mlr.press/v139/bertasius21a.html) / [PDF](https://arxiv.org/pdf/2102.05095) / [代码](https://github.com/facebookresearch/TimeSformer) |
| [08 Video Swin](papers/08-Video-Swin/README.md) | CVPR 2022 | 只在小窗口里计算注意力，窗口外的手怎么办？ | [发表页](https://openaccess.thecvf.com/content/CVPR2022/html/Liu_Video_Swin_Transformer_CVPR_2022_paper.html) / [PDF](https://arxiv.org/pdf/2106.13230) / [代码](https://github.com/SwinTransformer/Video-Swin-Transformer) |
| [09 VideoMAE](papers/09-VideoMAE/README.md) | NeurIPS 2022 | 遮掉九成视频，网络还能学到动作吗？ | [发表页](https://proceedings.neurips.cc/paper_files/paper/2022/hash/416f9cb3276121c42eebb86352a4354a-Abstract.html) / [PDF](https://arxiv.org/pdf/2203.12602) / [代码](https://github.com/MCG-NJU/VideoMAE) |
| [10 VideoMAE V2](papers/10-VideoMAE-V2/README.md) | CVPR 2023 | 编码器已经很省了，为什么解码器还要再遮一次？ | [发表页](https://openaccess.thecvf.com/content/CVPR2023/html/Wang_VideoMAE_V2_Scaling_Video_Masked_Autoencoders_With_Dual_Masking_CVPR_2023_paper.html) / [PDF](https://arxiv.org/pdf/2303.16727) / [代码](https://github.com/OpenGVLab/VideoMAEv2) |
| [11 InternVideo2](papers/11-InternVideo2/README.md) | ECCV 2024 | 一个视频模型怎样兼顾动作分类、检索和对话？ | [发表页](https://www.ecva.net/papers/eccv_2024/papers_ECCV/papers/11491.pdf) / [PDF](https://arxiv.org/pdf/2403.15377) / [代码](https://github.com/OpenGVLab/InternVideo/tree/main/InternVideo2) |

### 从连续姿态和深度序列识别动作

| 笔记 | 会议 | 研究问题 | 论文与实现 |
| --- | --- | --- | --- |
| [12 ST-GCN](papers/12-ST-GCN/README.md) | AAAI 2018 | 只看一个会动的火柴人，能认出他在鼓掌吗？ | [发表页](https://aaai.org/papers/12328-spatial-temporal-graph-convolutional-networks-for-skeleton-based-action-recognition/) / [PDF](https://arxiv.org/pdf/1801.07455) / [代码](https://github.com/yysijie/st-gcn) |
| [13 2s-AGCN](papers/13-2s-AGCN/README.md) | CVPR 2019 | 两只手没有直接相连，模型能自己给它们连一条边吗？ | [发表页](https://openaccess.thecvf.com/content_CVPR_2019/html/Shi_Two-Stream_Adaptive_Graph_Convolutional_Networks_for_Skeleton-Based_Action_Recognition_CVPR_2019_paper.html) / [PDF](https://arxiv.org/pdf/1805.07694) / [代码](https://github.com/lshiwjx/2s-AGCN) |
| [14 MS-G3D](papers/14-MS-G3D/README.md) | CVPR 2020 | 隔着几帧、相距很远的关节，能不能直接交换信息？ | [发表页](https://openaccess.thecvf.com/content_CVPR_2020/html/Liu_Disentangling_and_Unifying_Graph_Convolutions_for_Skeleton-Based_Action_Recognition_CVPR_2020_paper.html) / [PDF](https://arxiv.org/pdf/2003.14111) / [代码](https://github.com/kenziyuliu/MS-G3D) |
| [15 CTR-GCN](papers/15-CTR-GCN/README.md) | ICCV 2021 | 看速度和看姿势，应该用同一张关节关系图吗？ | [发表页](https://openaccess.thecvf.com/content/ICCV2021/html/Chen_Channel-Wise_Topology_Refinement_Graph_Convolution_for_Skeleton-Based_Action_Recognition_ICCV_2021_paper.html) / [PDF](https://arxiv.org/pdf/2107.12213) / [代码](https://github.com/Uason-Chen/CTR-GCN) |
| [16 PoseC3D](papers/16-PoseC3D/README.md) | CVPR 2022 | 把关节画成一团团小光斑，能容忍定位误差吗？ | [发表页](https://openaccess.thecvf.com/content/CVPR2022/html/Duan_Revisiting_Skeleton-Based_Action_Recognition_CVPR_2022_paper.html) / [PDF](https://arxiv.org/pdf/2104.13586) / [代码](https://github.com/kennymckormick/pyskl) |
| [17 InfoGCN](papers/17-InfoGCN/README.md) | CVPR 2022 | 怎样让模型少记动作以外的细节？ | [发表页](https://openaccess.thecvf.com/content/CVPR2022/html/Chi_InfoGCN_Representation_Learning_for_Human_Skeleton-Based_Action_Recognition_CVPR_2022_paper.html) / [PDF](https://openaccess.thecvf.com/content/CVPR2022/papers/Chi_InfoGCN_Representation_Learning_for_Human_Skeleton-Based_Action_Recognition_CVPR_2022_paper.pdf) / [代码](https://github.com/stnoah1/infogcn) |
| [18 ProtoGCN](papers/18-ProtoGCN/README.md) | CVPR 2025 | 两个动作几乎一样，模型怎么抓住那一点区别？ | [发表页](https://openaccess.thecvf.com/content/CVPR2025/html/Liu_Revealing_Key_Details_to_See_Differences_A_Novel_Prototypical_Perspective_CVPR_2025_paper.html) / [PDF](https://arxiv.org/pdf/2411.18941) / [代码](https://github.com/firework8/ProtoGCN) |
| [19 P4Transformer](papers/19-P4Transformer/README.md) | CVPR 2021 | 点云里没有固定关节编号，怎么跟踪运动？ | [发表页](https://openaccess.thecvf.com/content/CVPR2021/html/Fan_Point_4D_Transformer_Networks_for_Spatio-Temporal_Modeling_in_Point_Cloud_CVPR_2021_paper.html) / [PDF](https://openaccess.thecvf.com/content/CVPR2021/papers/Fan_Point_4D_Transformer_Networks_for_Spatio-Temporal_Modeling_in_Point_Cloud_CVPR_2021_paper.pdf) / [代码](https://github.com/hehefan/P4Transformer) |

### 早期、群体与跨场景动作识别

| 笔记 | 会议 | 研究问题 | 论文与实现 |
| --- | --- | --- | --- |
| [20 TemPr](papers/20-TemPr/README.md) | CVPR 2023 | 视频只播了十分之一，能认出已经开始的动作吗？ | [发表页](https://openaccess.thecvf.com/content/CVPR2023/html/Stergiou_The_Wisdom_of_Crowds_Temporal_Progressive_Attention_for_Early_Action_CVPR_2023_paper.html) / [PDF](https://arxiv.org/pdf/2204.13340) / [代码](https://github.com/alexandrosstergiou/progressive-action-prediction) |
| [21 GroupFormer](papers/21-GroupFormer/README.md) | ICCV 2021 | 同一场排球赛里，谁的动作最能说明全队在做什么？ | [发表页](https://openaccess.thecvf.com/content/ICCV2021/html/Li_GroupFormer_Group_Activity_Recognition_With_Clustered_Spatial-Temporal_Transformer_ICCV_2021_paper.html) / [PDF](https://arxiv.org/pdf/2108.12630) / [代码](https://github.com/xueyee/GroupFormer) |
| [22 EPIC-Fusion](papers/22-EPIC-Fusion/README.md) | ICCV 2019 | 手被水槽挡住了，流水声能不能帮你认出动作？ | [发表页](https://openaccess.thecvf.com/content_ICCV_2019/html/Kazakos_EPIC-Fusion_Audio-Visual_Temporal_Binding_for_Egocentric_Action_Recognition_ICCV_2019_paper.html) / [PDF](https://arxiv.org/pdf/1908.08498) / [代码](https://github.com/ekazakos/temporal-binding-network) |
| [23 SimMMDG](papers/23-SimMMDG/README.md) | NeurIPS 2023 | 换到陌生厨房，视频和声音还能互相帮忙吗？ | [发表页](https://proceedings.neurips.cc/paper_files/paper/2023/hash/f88bec15cc4cb56b432ee040bb63f94f-Abstract-Conference.html) / [PDF](https://arxiv.org/pdf/2310.19795) / [代码](https://github.com/donghao51/SimMMDG) |

### 少样本与开放词汇

| 笔记 | 会议 | 研究问题 | 论文与实现 |
| --- | --- | --- | --- |
| [24 TRX](papers/24-TRX/README.md) | CVPR 2021 | 每类只有五条示范，应该拿哪几帧来比？ | [发表页](https://openaccess.thecvf.com/content/CVPR2021/html/Perrett_Temporal-Relational_CrossTransformers_for_Few-Shot_Action_Recognition_CVPR_2021_paper.html) / [PDF](https://arxiv.org/pdf/2101.06184) / [代码](https://github.com/tobyperrett/trx) |
| [25 TEAM](papers/25-TEAM/README.md) | CVPR 2025 | 两个人动作快慢不同，匹配时必须逐帧对齐吗？ | [发表页](https://openaccess.thecvf.com/content/CVPR2025/html/Lee_Temporal_Alignment-Free_Video_Matching_for_Few-shot_Action_Recognition_CVPR_2025_paper.html) / [PDF](https://openaccess.thecvf.com/content/CVPR2025/papers/Lee_Temporal_Alignment-Free_Video_Matching_for_Few-shot_Action_Recognition_CVPR_2025_paper.pdf) / [代码](https://github.com/leesb7426/TEAM) |
| [26 ViFi-CLIP](papers/26-ViFi-CLIP/README.md) | CVPR 2023 | 把图文模型拿来认视频，先做普通微调能走多远？ | [发表页](https://openaccess.thecvf.com/content/CVPR2023/html/Rasheed_Fine-Tuned_CLIP_Models_Are_Efficient_Video_Learners_CVPR_2023_paper.html) / [PDF](https://arxiv.org/pdf/2212.03640) / [代码](https://github.com/muzairkhattak/ViFi-CLIP) |
| [27 FROSTER](papers/27-FROSTER/README.md) | ICLR 2024 | 学会当前动作后，怎样少忘记没训练过的类别？ | [发表页](https://proceedings.iclr.cc/paper_files/paper/2024/hash/382e8f8ad004bee5780350f032f6af48-Abstract-Conference.html) / [PDF](https://arxiv.org/pdf/2402.03241) / [代码](https://github.com/Visual-AI/FROSTER) |
| [28 SkeletonContext](papers/28-SkeletonContext/README.md) | CVPR 2026 | 骨架看不见杯子，类别文字能给动作补多少线索？ | [发表页](https://openaccess.thecvf.com/content/CVPR2026/html/Wang_SkeletonContext_Skeleton-side_Context_Prompt_Learning_for_Zero-Shot_Skeleton-based_Action_Recognition_CVPR_2026_paper.html) / [PDF](https://openaccess.thecvf.com/content/CVPR2026/papers/Wang_SkeletonContext_Skeleton-side_Context_Prompt_Learning_for_Zero-Shot_Skeleton-based_Action_Recognition_CVPR_2026_paper.pdf) / [代码](https://github.com/NingWang2049/skeletoncontext) |

### 装配与技能训练视频

| 笔记 | 会议 | 研究问题 | 论文与实现 |
| --- | --- | --- | --- |
| [29 Assembly101](papers/29-Assembly101/README.md) | CVPR 2022 | 认出正在拧东西，为什么还不知道在装哪一个零件？ | [发表页](https://openaccess.thecvf.com/content/CVPR2022/html/Sener_Assembly101_A_Large-Scale_Multi-View_Video_Dataset_for_Understanding_Procedural_Activities_CVPR_2022_paper.html) / [PDF](https://assembly-101.github.io/assets/Assembly101.pdf) / [代码](https://github.com/assembly-101/assembly101-action-recognition) |
| [30 CPR-Coach](papers/30-CPR-Coach/README.md) | CVPR 2024 | 只见过一次犯一个错的示范，能找出同时出现的两种错误吗？ | [发表页](https://openaccess.thecvf.com/content/CVPR2024/html/Wang_CPR-Coach_Recognizing_Composite_Error_Actions_based_on_Single-class_Training_CVPR_2024_paper.html) / [PDF](https://openaccess.thecvf.com/content/CVPR2024/papers/Wang_CPR-Coach_Recognizing_Composite_Error_Actions_based_on_Single-class_Training_CVPR_2024_paper.pdf) / [代码](https://github.com/Shunli-Wang/CPR-Coach/tree/main/code) |

## 怎样比较成绩

先读一篇论文自己的消融表，再跨论文比较。每篇的第 10 节给出截至 2026 年 12 月这次核实到的代表性结果。没有找到同协议后续数字时会说明，不把换数据、换输入、解冻主干或多模型集成后的增益算给单个模块。所有模型分数均来自论文，本项目没有重训。

```mermaid
flowchart LR
  A["选择一个问题"] --> B["核对输入与输出"]
  B --> C["固定数据划分和指标"]
  C --> D["先看同文消融"]
  D --> E["对读后续论文"]
  E --> F["写下待验证的问题"]
```

## 离线阅读

[papers.csv](papers.csv) 含五维标签、正式发表网址、PDF 地址、代码网址及文件校验值。许可明确的 9 份 PDF 直接随库提供。其他 21 份可点原文阅读，也可在克隆后用 Python 3.9 以上一次补齐。已有文件只校验，不覆盖。无需额外安装依赖。

```bash
python download_pdfs.py
python download_pdfs.py --check
```

单篇可用 `python download_pdfs.py --id 12`。文件名统一为各篇目录里的 `paper.pdf`。若上游更新版本造成校验值不符，脚本会提示核对，避免一份笔记指向另一版的表号。

## 项目目录

```text
Action-Recognition-30/
├── README.md                  总表、分类树、关系图和阅读流程
├── 01-研究任务/README.md      模型要回答什么问题？
├── 02-输入模态/README.md      模型从视频里读取什么信息？
├── 03-学习范式/README.md      训练时可以看到哪些标签和示范？
├── 04-技术路线/README.md      网络怎样处理随时间变化的信息？
├── 05-应用场景/README.md      论文实际在哪些视频场景里评估？
├── papers/                    30 个编号目录，每篇只维护一份
│   └── 12-ST-GCN/             目录示例
│       ├── README.md          论文笔记和原始证据
│       └── paper.pdf          下载后的本地原文
├── papers.csv                 可筛选、可检索的论文清单
├── download_pdfs.py           补齐原文和检查文件
├── .gitignore                 避免误传本地副本
└── LICENSE                    本仓库原创内容使用的 MIT 许可
```

## 许可与引用

原创笔记、索引和下载脚本使用 [MIT 许可](LICENSE)。论文及第三方代码分别保留其原有权利。附带 PDF 未做修改，作者、来源和各篇许可在对应笔记末尾与 [CSV](papers.csv) 中列出。引用科研结果请回到相应论文。
