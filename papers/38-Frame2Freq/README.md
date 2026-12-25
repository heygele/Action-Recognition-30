[研究问题](../../02-研究问题/README.md)　/　[上一篇 EAST](../37-EAST/README.md)　/　[下一篇 TIM](../39-TIM/README.md)

# 38　Frame2Freq（CVPR 2026）

**拧紧和拧松是同一双手、同一个瓶盖。动作的节奏和方向藏在哪里？**

## 1. 论文与分类

可从这些问题找到这篇笔记　[08 细粒度动作识别](../../02-研究问题/08-细粒度动作识别/README.md)

**Frame2Freq: Spectral Adapters for Fine-Grained Video Understanding**

Thinesh Thiyakesan Ponbagavathi、Constantin Seibold、Alina Roitberg

[正式发表记录](https://openaccess.thecvf.com/content/CVPR2026/html/Ponbagavathi_Frame2Freq_Spectral_Adapters_for_Fine-Grained_Video_Understanding_CVPR_2026_paper.html) / [论文 PDF](https://openaccess.thecvf.com/content/CVPR2026/papers/Ponbagavathi_Frame2Freq_Spectral_Adapters_for_Fine-Grained_Video_Understanding_CVPR_2026_paper.pdf) / [作者代码](https://github.com/th-nesh/Frame2Freq)

| 研究任务 | 输入模态 | 学习范式 | 技术路线 | 应用场景 |
| --- | --- | --- | --- | --- |
| 单标签识别、细粒度识别 | RGB | 监督学习、迁移学习 | Transformer、频域建模、参数高效微调 | 人手与物体、体育运动、装配操作 |

## 2. 作者想解决什么问题？

同一个人拿着同一个瓶子，拧紧和拧松看上去很像。静态画面能告诉你物体是什么，连续画面里的细小变化才可能区分动作。作者考察图像模型转到视频后，能否保留不同速度的运动线索，尤其是容易被忽略的中等速度变化。

## 3. 输入和输出长什么样？

**输入**　RGB 视频的连续采样帧，图像主干抽出各空间位置随时间变化的特征。

**输出**　每段视频的动作类别分数。频率表示只在网络内部使用。

> 把某一位置的特征随时间画成曲线，缓慢移动和快速抖动的变化节奏不同。但只看波动强弱，也不一定能区分两个相反方向。

## 4. 数据从哪来，训练和评测怎样分？

### [Something-Something V2](https://github.com/MCG-NJU/VideoMAE/blob/main/DATASET.md)

众包拍摄的手物交互短片，共 174 类、220,847 段。标签保留动作关系，具体道具可换成占位符。模型要从运动方向、接触和结果判断类别。

| 训练集 | 验证集 | 测试或评测集 |
| --- | --- | --- |
| 168,913 段 | 24,777 段 | 27,157 段，官方测试标签单独管理 |

读表时先找 SSv2 或 Sth-Sth V2，再找 val 或 test。少样本子集、只看动作前缀和完整视频分类也要分开。

## 5. 方法是怎样一步步做出来的？

1. 冻结预训练视觉主干，在层间加入少量可训练的适配器。先把特征降维，使时间处理可以在较少通道上完成。

2. 多尺度版本把通道分给两条路径。一条沿时间做快速傅里叶变换，在几种窗口下学习如何筛选频率，再做逆变换。另一条用时间卷积保留附近帧的连续变化。

3. 拼接两路并映射回主干维度。短窗口适合观察局部变化，长窗口提供更长的上下文。表 5 还检验了窗口数量和插入位置。

## 6. 把数据走过的路径画出来

```text
预训练视觉主干
   ↓
适配器压缩通道
   ↓
多窗口时间傅里叶变换与局部时间卷积
   ↓
逆变换并合并两路
   ↓
动作分类
```

**读代码**　从[作者仓库](https://github.com/th-nesh/Frame2Freq)的 `models_adapter.py` 看起。沿时间轴查傅里叶变换和逆变换，再顺着 main.py 对照配置、输入帧数和测试视图。

**计算开销与实验设置**　表 3 中 MS 版的 ViT-B/16 使用 14M 可训练参数、629 GFLOPs。大主干版本的可训练参数为 19M。

复查门槛中等。可训练参数只统计参与更新的部分，冻结主干仍占显存、仍需前向计算。

## 7. 和前人相比，改了哪里？

与只在固定时长上做卷积的适配器相比，作者加入可学习的频率处理。和 [InternVideo-Next](../31-InternVideo-Next/README.md) 的大规模预训练相比，这篇更关注已有图像主干如何适配细粒度视频。要单独判断频率是否有用，优先看本文的分支消融。

## 8. 评价指标怎么算？

**视频级 Top-1**　对每个样本取分数最高的动作。准确率 = 最高分等于真值的视频数 ÷ 评测视频总数。两个数据集或两种划分各算各的。

> 算例　有 100 条视频时，常见类 90 条全对，稀有类 10 条全错。按样本算有 90%，先算两类再平均只有 50%。比较两行前先核对分母。

## 9. 实验能说明什么？

[表 5，SSv2 列，同一消融设置比较时间和频率分支](https://openaccess.thecvf.com/content/CVPR2026/papers/Ponbagavathi_Frame2Freq_Spectral_Adapters_for_Fine-Grained_Video_Understanding_CVPR_2026_paper.pdf#page=8)

| 比较项 | 论文结果 | 读表条件 |
| --- | --- | --- |
| 只用频率分支 | 67.5% | 表 5 的 SSv2 列 |
| 只用时间分支 | 69.1% | 相同列 |
| 两路结合 | 69.7% | 相同列 |
| 再把三个尺度扩成四个 | 69.4% | 同表窗口数量实验 |

只用频率分支还低于只做时间卷积。加上频率分支后较单独的时间分支高 0.6 个百分点。这个结果更支持两种信息互补，不能推出频域总是更好。

## 10. 目前做到了什么程度？

[表 3](https://openaccess.thecvf.com/content/CVPR2026/papers/Ponbagavathi_Frame2Freq_Spectral_Adapters_for_Fine-Grained_Video_Understanding_CVPR_2026_paper.pdf#page=7) 中，Frame2Freq-MS 的 ViT-B/16 用 32 帧得到 70.4% Top-1，ViT-L/14 用 16 帧得到 72.1%。两行主干和采样条件都不同。表 5 的 69.7% 来自消融设置。

## 11. 还有什么局限，后来怎么改？

**第一点**　采样帧率变了，同一个实际动作会落在不同频段。文中比较了窗口组合，还需要控制播放速度和采样间隔，才能判断跨速度稳定性。

**第二点**　SSv2 的平均准确率会把容易和困难的类别放在一起。[ProtoGCN](../18-ProtoGCN/README.md) 在骨架上从相似动作关系入手，可借鉴其对局部差异的分析思路。尚未核实更晚工作在相同配置下解决了方向混淆。

## 12. 如果自己检查一次

> 待验证的思路　固定拍摄对象，把推近和拉远组成一对，画两类互相错认的次数。分别改变播放速度和方向，观察频率分支在什么条件下有帮助。

## 13. 汇报时可以这样讲

这篇最值得讲的是一个小反例。只留频率分支反而更低，把它和时间分支一起用才有提升。所以我要问它补上了哪类细节。

---

数字来自论文或标明的公开清单，未在本地重训。这里给出有出处的对照，不宣称是实时最高分。

本地副本位置为 `paper.pdf`，公开版请点页首 PDF。需要离线阅读时可用[首页的下载脚本](../../README.md#离线阅读)。
