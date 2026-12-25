[研究问题](../../02-研究问题/README.md)　/　[下一篇 VideoMamba](../32-VideoMamba/README.md)

# 31　InternVideo-Next（CVPR 2026）

**同一个视频编码器，既要认出杯子，也要看懂杯子往哪儿动。**

## 1. 论文与分类

可从这些问题找到这篇笔记　[01 视频动作特征](../../02-研究问题/01-视频动作特征/README.md) / [02 长时动作变化](../../02-研究问题/02-长时动作变化/README.md) / [04 减少人工标注](../../02-研究问题/04-减少人工标注/README.md)

**InternVideo-Next: Towards World-Understanding Video Models**

Chenting Wang、Yuhan Zhu、Yicheng Xu、Jiange Yang、Ziang Yan、Yali Wang、Yi Wang、Limin Wang

[正式发表记录](https://openaccess.thecvf.com/content/CVPR2026/html/Wang_InternVideo-Next_Towards_World-Understanding_Video_Models_CVPR_2026_paper.html) / [论文 PDF](https://openaccess.thecvf.com/content/CVPR2026/papers/Wang_InternVideo-Next_Towards_World-Understanding_Video_Models_CVPR_2026_paper.pdf) / [作者代码](https://github.com/OpenGVLab/InternVideo/tree/main/InternVideo-Next)

| 研究任务 | 输入模态 | 学习范式 | 技术路线 | 应用场景 |
| --- | --- | --- | --- | --- |
| 单标签识别 | RGB | 自监督学习、知识蒸馏 | Transformer、掩码建模 | 通用视频、人手与物体、操作教学 |

## 2. 作者想解决什么问题？

你看见一个杯子，能说出它是杯子，未必能说清刚才是把它放下还是拿起。作者把这件事拆成两步。先让模型同时保住画面细节和物体语义，再让它从看得见的片段推断被挡掉的动作信息。这里看视频表征在动作分类上的表现。

## 3. 输入和输出长什么样？

**输入**　RGB 视频。表 5 每个片段取 16 帧，使用一个时间片段和三个空间裁剪。

**输出**　分类头输出各动作的分数。训练时预测的像素或特征只是学习信号。

> 想知道编码器本身学得怎样，可以暂时不更新它，只给几个编码器分别训练相同设计的分类头。这叫冻结主干评估。

## 4. 数据从哪来，训练和评测怎样分？

### [Kinetics-400](https://github.com/google-deepmind/kinetics-i3d)

人们上传的 YouTube 短片，覆盖 400 类，典型长度约 10 秒。标注用视频编号、时间区间和动作名定位样本。RGB 帧、光流和估计骨架可以由同一个区间产生。

| 训练集 | 验证集 | 测试或评测集 |
| --- | --- | --- |
| 原始规模约 24 万段 | 约 2 万段，常用来报告论文分数 | 另有官方测试划分，未明确写 test 的验证结果不并入该列 |

下载时部分源视频可能失效，论文版本之间实际样本数有出入。测试一个片段和测试同一视频的多个时间段、多个裁剪，再平均打分，成本差很多。

### [Something-Something V2](https://github.com/MCG-NJU/VideoMAE/blob/main/DATASET.md)

众包拍摄的手物交互短片，共 174 类、220,847 段。标签保留动作关系，具体道具可换成占位符。模型要从运动方向、接触和结果判断类别。

| 训练集 | 验证集 | 测试或评测集 |
| --- | --- | --- |
| 168,913 段 | 24,777 段 | 27,157 段，官方测试标签单独管理 |

读表时先找 SSv2 或 Sth-Sth V2，再找 val 或 test。少样本子集、只看动作前缀和完整视频分类也要分开。

### [COIN](https://openaccess.thecvf.com/content_CVPR_2019/papers/Tang_COIN_A_Large-Scale_Dataset_for_Comprehensive_Instructional_Video_Analysis_CVPR_2019_paper.pdf)

从 YouTube 收集的 11,827 条教学视频，跨 12 个领域，共 180 项任务。整条视频有任务名，里面的步骤还有时间区间和步骤标签。

| 训练集 | 验证集 | 测试或评测集 |
| --- | --- | --- |
| 9,030 条视频 | 原始划分没有另列统一验证集 | 2,797 条视频 |

这里用整条视频的任务标签算准确率。步骤定位另需起止时刻，不能和整段任务分类混算。

## 5. 方法是怎样一步步做出来的？

1. 第一阶段用 SigLIP 图像教师提供语义目标，配合有条件的扩散解码器重建像素。一个信号告诉网络画面里有什么，另一个约束局部细节。

2. 第二阶段固定第一阶段的教师，用成块遮挡藏住连续的时空区域。学生从可见信息预测教师在相应位置的表示，降低单凭旁边像素猜中的可能性。

3. 把训练好的视频编码器固定下来，由可学习的查询对视频特征做注意力汇聚。预训练用去重的 K-Mash，约 110 万条，含 Kinetics、SSv2 等来源。

## 6. 把数据走过的路径画出来

```text
视频切成时空块
   ↓
像素重建与图像语义对齐
   ↓
固定第一阶段教师，预测被遮挡区域的特征
   ↓
冻结视频编码器
   ↓
注意力分类头
```

**读代码**　从[作者仓库](https://github.com/OpenGVLab/InternVideo/tree/main/InternVideo-Next)的 `main_stage1.py` 看起。对照 main_stage2.py 看预测目标怎样从像素换成教师特征，再查 MODEL_ZOO.md 中的权重。

**计算开销与实验设置**　正式预训练使用 64 张 A100。表 5 把 Large 第一阶段和第二阶段的成本列为 3.6K 与 9.7K 等效 A100 卡时。

复查门槛较高。先找冻结特征的评测配置，重做全部预训练还涉及数据去重、教师权重和分布式训练。

## 7. 和前人相比，改了哪里？

[InternVideo2](../11-InternVideo2/README.md) 已经尝试从不同教师处获取多种信息。这里先学出一个兼顾细节与语义的表示，再把它固定为第二阶段的目标。[表 2 和表 3](https://openaccess.thecvf.com/content/CVPR2026/papers/Wang_InternVideo-Next_Towards_World-Understanding_Video_Models_CVPR_2026_paper.pdf#page=5) 分开检验两个阶段的设计。

## 8. 评价指标怎么算？

**视频级 Top-1**　对每个样本取分数最高的动作。准确率 = 最高分等于真值的视频数 ÷ 评测视频总数。两个数据集或两种划分各算各的。

> 算例　有 100 条视频时，常见类 90 条全对，稀有类 10 条全错。按样本算有 90%，先算两类再平均只有 50%。比较两行前先核对分母。

## 9. 实验能说明什么？

[表 5，固定编码器，只训练一个注意力分类头](https://openaccess.thecvf.com/content/CVPR2026/papers/Wang_InternVideo-Next_Towards_World-Understanding_Video_Models_CVPR_2026_paper.pdf#page=6)

| 比较项 | 论文结果 | 读表条件 |
| --- | --- | --- |
| InternVideo2 第二阶段，1B | 87.9% / 67.3% | K400 / SSv2 |
| Next 第一阶段，Large | 87.1% / 65.5% | 同一评测方式 |
| Next 第二阶段，Large | 88.4% / 73.0% | 同一评测方式 |

对照 Large 的两个阶段，SSv2 增加 7.5 个百分点，K400 增加 1.3 个百分点。两组都继续训练了，不能把全部差值归给单一损失项。

## 10. 目前做到了什么程度？

[表 5](https://openaccess.thecvf.com/content/CVPR2026/papers/Wang_InternVideo-Next_Towards_World-Understanding_Video_Models_CVPR_2026_paper.pdf#page=6) 的 COIN 一列中，Large 从 92.0% 到 93.6%。这说明整段任务类别可以从特征里读出。若要了解采样长短的影响，再看 [VideoMamba](../32-VideoMamba/README.md) 的 32 帧与 64 帧实验。

## 11. 还有什么局限，后来怎么改？

**第一点**　冻结测试时，[InternVideo2](../11-InternVideo2/README.md) 的 6B 第二阶段在 K400 仍有 88.8%。换成 SSv2 才是 Next Large 更高。论文没有给出所有主干、数据量和训练预算完全一致的比较。

**第二点**　对整段视频分类正确，可能只凭道具就够了。[Frame2Freq](../38-Frame2Freq/README.md) 给出了针对不同时间频段的干预实验，能补充另一种观察角度。两篇同年发表，没有证据表明后者直接改进前者。

## 12. 如果自己检查一次

> 待验证的思路　给同一段视频制作正序、倒序和打乱三版，只对方向会改变标签的类别检查预测。不该把倒放后依然成立的动作也判作模型失误。

## 13. 汇报时可以这样讲

我会先看冻结主干的结果。第二阶段在手物交互数据上的增幅更大，说明多学一轮时间信息值得查，不过还要排除训练变长带来的收益。

---

数字来自论文或标明的公开清单，未在本地重训。这里给出有出处的对照，不宣称是实时最高分。

本地副本位置为 `paper.pdf`，公开版请点页首 PDF。需要离线阅读时可用[首页的下载脚本](../../README.md#离线阅读)。
