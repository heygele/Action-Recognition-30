[返回目录](../../README.md)　/　[上一篇 ProtoGCN](../18-ProtoGCN/README.md)　/　[下一篇 TemPr](../20-TemPr/README.md)

# 19　P4Transformer（CVPR 2021）

**点云里没有固定关节编号，怎么跟踪运动？**

## 1. 论文与分类

**Point 4D Transformer Networks for Spatio-Temporal Modeling in Point Cloud Videos**

Hehe Fan、Yi Yang、Mohan Kankanhalli

[正式发表记录](https://openaccess.thecvf.com/content/CVPR2021/html/Fan_Point_4D_Transformer_Networks_for_Spatio-Temporal_Modeling_in_Point_Cloud_CVPR_2021_paper.html) / [论文 PDF](https://openaccess.thecvf.com/content/CVPR2021/papers/Fan_Point_4D_Transformer_Networks_for_Spatio-Temporal_Modeling_in_Point_Cloud_CVPR_2021_paper.pdf) / [作者代码](https://github.com/hehefan/P4Transformer)

| [研究任务](../../01-五维分类/01-研究任务/README.md) | [输入模态](../../01-五维分类/02-输入模态/README.md) | [学习范式](../../01-五维分类/03-学习范式/README.md) | [技术路线](../../01-五维分类/04-技术路线/README.md) | [应用场景](../../01-五维分类/05-应用场景/README.md) |
| --- | --- | --- | --- | --- |
| 单标签识别 | 深度与点云 | 监督学习 | 点云网络、Transformer | 室内人体动作 |

## 2. 作者想解决什么问题？

给两帧深度图，每帧采样一批三维点。第一帧排在第 17 位的点可能来自手腕，第二帧第 17 位却来自桌角。没有稳定编号，还能像骨架那样沿时间跟踪动作吗？

## 3. 输入和输出长什么样？

**输入**　从每帧深度信息得到无序点集。坐标包含空间三维位置，帧序号给出时间。MSR-Action3D 还提供 Kinect v1 采集的 20 类动作，论文报告 567 段视频。

**输出**　这里取视频级分类分支。点特征经局部聚合、全局注意力和最大池化压成视频表示，再输出动作分数。原文的点级分割另有标注与指标。

> 设连续 8 帧每帧 1,024 个点，原始坐标可存为 8×1,024×3。把每帧点的顺序重新洗牌，几何形状并不会改变。这个数值只用来说明数组结构。

## 4. 数据从哪来，训练和评测怎样分？

### [NTU RGB+D 60](https://github.com/shahroudy/NTURGB-D)

40 名参与者，三台 Kinect v2 同步采集 60 类动作，共 56,880 个原始样本。文件名按设置、相机、人物、重复次数、动作编号排列。每人每帧 25 个三维关节，另有 RGB、深度和红外数据。

| 训练集 | 验证集 | 测试或评测集 |
| --- | --- | --- |
| 跨人 X-Sub 用 20 人共 40,320 段。跨视角 X-View 用相机 2、3 共 37,920 段 | 两套标准协议均未单设验证集 | 跨人留另外 20 人共 16,560 段。跨视角留相机 1 共 18,960 段 |

表中是清洗前的官方数。官方另列出 302 个骨架缺失或不完整的样本。若从 RGB 重新估计姿态或使用深度图，要核实该论文实际过滤了哪些文件。

### [NTU RGB+D 120](https://github.com/shahroudy/NTURGB-D)

NTU 扩展版，114,480 个原始样本、120 类、106 位参与者和 32 种拍摄设置。一个动作可有多视角记录。举例说，S002 表示第 2 套布置，C002 才是第 2 台相机。

| 训练集 | 验证集 | 测试或评测集 |
| --- | --- | --- |
| 跨人按官方 53 位训练者名单。跨设置 X-Set 用偶数编号的布置 | 官方协议不额外给出统一验证集 | 跨人用其余参与者，跨设置用奇数编号的布置 |

这里考的跨设置比单独换相机包含更多环境改变。官方列出 535 个缺失或不完整的骨架样本，复现时要记录过滤和插值策略。

## 5. 方法是怎样一步步做出来的？

1. 在邻近时间和空间里收集点，借助相对位置和局部特征形成一组时空表示。这样不必给所有表面点建立持久身份。

2. 为局部表示加入时空位置信息，用自注意力关联相隔较远的区域。局部模块减少后续需要比较的点数。

3. 为了得到视频标签，把各位置学习到的特征汇总后交给分类器。分割任务反而要保留每个点的分辨率，不能照搬这个输出头。

## 6. 把数据走过的路径画出来

```text
深度序列
   ↓
点集
   ↓
局部四维卷积
   ↓
加时空位置的特征
   ↓
Transformer
   ↓
最大池化
```

**读代码**　从[作者仓库](https://github.com/hehefan/P4Transformer)的 `train-ntu60.py 与 models` 看起。从深度转换后的点云开始读，查每帧采样点数、时间窗口与局部半径。自定义算子有对应的 PyTorch 版本。

**计算开销与实验设置**　表 3 给出 NTU60 每条视频 CPU 约 11 毫秒、GPU 约 854 毫秒，合计 865 毫秒，设备为 RTX 2080 Ti。

点云采样与邻域搜索也属于实际工作量。看复现日志时需要保留每帧点数、采样帧数和 CUDA 算子版本。

## 7. 和前人相比，改了哪里？

[ST-GCN](../12-ST-GCN/README.md) 依赖稳定的关节身份。P4Transformer 直接处理三维表面点，利用局部几何聚合降低点对应的要求，还让远距离位置有机会互相参照。

## 8. 评价指标怎么算？

**视频级 Top-1**　对每个样本取分数最高的动作。准确率 = 最高分等于真值的视频数 ÷ 评测视频总数。两个数据集或两种划分各算各的。

> 算例　有 100 条视频时，常见类 90 条全对，稀有类 10 条全错。按样本算有 90%，先算两类再平均只有 50%。比较两行前先核对分母。

## 9. 实验能说明什么？

[表 2，深度转点云后的 NTU 分类，按两种划分分别报告](https://openaccess.thecvf.com/content/CVPR2021/papers/Fan_Point_4D_Transformer_Networks_for_Spatio-Temporal_Modeling_in_Point_Cloud_CVPR_2021_paper.pdf#page=6)

| 比较项 | 论文结果 | 读表条件 |
| --- | --- | --- |
| NTU60 | 90.2% / 96.4% | 跨人 / 跨视角 |
| NTU120 | 86.4% / 93.5% | 跨人 / 跨设置 |
| MSR-Action3D | 90.94% | 表 1，24 帧，独立基准 |

最后一行换了数据集。看时间长度时，[表 1](https://openaccess.thecvf.com/content/CVPR2021/papers/Fan_Point_4D_Transformer_Networks_for_Spatio-Temporal_Modeling_in_Point_Cloud_CVPR_2021_paper.pdf#page=5) 同一个 MSR-Action3D 上从 4 帧 80.13% 到 24 帧 90.94%，这个比较更合适。作者沿用前作训练测试划分并重复评测，未另列固定验证数。

## 10. 目前做到了什么程度？

[Mamba4D（CVPR 2025）表 1](https://openaccess.thecvf.com/content/CVPR2025/papers/Liu_Mamba4D_Efficient_4D_Point_Cloud_Video_Understanding_with_Disentangled_Spatial-Temporal_CVPR_2025_paper.pdf#page=6) 在 MSR-Action3D 中列出 36 帧的 P4Transformer 为 82.81%，加入其方法后为 **93.23%**。这是后文在较长输入上的对照。原文表 1 的 24 帧为 90.94%，两张表不能当成同一次消融。

## 11. 还有什么局限，后来怎么改？

**第一点**　点数和帧数上升后，全局注意力的比较数量增长很快。[Mamba4D（CVPR 2025）](https://openaccess.thecvf.com/content/CVPR2025/papers/Liu_Mamba4D_Efficient_4D_Point_Cloud_Video_Understanding_with_Disentangled_Spatial-Temporal_CVPR_2025_paper.pdf) 研究了空间与时间分离的状态空间建模，尤其关注长序列代价。

**第二点**　局部几何可能被背景点、遮挡和深度缺测破坏。直接与 [PoseC3D](../16-PoseC3D/README.md) 比高低还会混入姿态提取器和输入模态的差异，不能说明某个主干更好。

## 12. 如果自己检查一次

> 待验证的思路　先打乱每帧内部的点顺序，再单独打乱帧序。固定采样和随机种子，两项扰动分别检验无序集合建模和时间建模。

## 13. 汇报时可以这样讲

骨架告诉模型哪个点叫手腕，点云只给表面坐标。P4Transformer 先问周围哪些点一起变化，再把它们组织成动作。

---

数字来自论文或标明的公开清单，未在本地重训。这里给出有出处的对照，不宣称是实时最高分。

本地副本位置为 `paper.pdf`，公开版请点页首 PDF。需要离线阅读时可用[首页的下载脚本](../../README.md#离线阅读)。
