[研究问题](../../02-研究问题/README.md)　/　[上一篇 Frame2Freq](../38-Frame2Freq/README.md)　/　[下一篇 LMFT](../40-LMFT/README.md)

# 39　TIM（CVPR 2024）

**看见杯子放下，过了一会儿才听到响声。这两个信号该怎么对上？**

## 1. 论文与分类

可从这些问题找到这篇笔记　[02 长时动作变化](../../02-研究问题/02-长时动作变化/README.md) / [09 多模态融合](../../02-研究问题/09-多模态融合/README.md)

**TIM: A Time Interval Machine for Audio-Visual Action Recognition**

Jacob Chalk、Jaesung Huh、Evangelos Kazakos、Andrew Zisserman、Dima Damen

[正式发表记录](https://openaccess.thecvf.com/content/CVPR2024/html/Chalk_TIM_A_Time_Interval_Machine_for_Audio-Visual_Action_Recognition_CVPR_2024_paper.html) / [论文 PDF](https://openaccess.thecvf.com/content/CVPR2024/papers/Chalk_TIM_A_Time_Interval_Machine_for_Audio-Visual_Action_Recognition_CVPR_2024_paper.pdf) / [作者代码](https://github.com/JacobChalk/TIM)

| 研究任务 | 输入模态 | 学习范式 | 技术路线 | 应用场景 |
| --- | --- | --- | --- | --- |
| 组合动作识别、区间动作识别 | RGB、音频、多模态 | 监督学习 | Transformer、特征融合 | 第一视角、厨房操作 |

## 2. 作者想解决什么问题？

杯子接触桌面的声音很短，手从拿杯到放稳的动作却持续更久。两种信号的起止时间可以不同。作者希望模型知道要识别哪段动作，同时还能参考附近的画面和声音。这里专看已给定时间区间的动作识别实验。

## 3. 输入和输出长什么样？

**输入**　较长视频中的视觉与音频特征，以及要识别的起止时间和模态。

**输出**　目标时间段的动词、名词和动作组合得分。本文还研究声音事件与检测，这里的结果只取视觉动作识别。

> 两秒内先开抽屉再拿勺子。输入可以相同，换一个待识别区间，正确答案也要跟着换。

## 4. 数据从哪来，训练和评测怎样分？

### [EPIC-KITCHENS-100](https://epic-kitchens.github.io/2020-100)

参与者佩戴相机记录厨房操作。700 条第一视角长视频切分出 89,977 个动作区间，标注开始、结束、动词、名词和动作。

| 训练集 | 验证集 | 测试或评测集 |
| --- | --- | --- |
| 67,217 个动作区间 | 9,668 个动作区间 | 13,092 个动作区间 |

[官方清单](https://github.com/epic-kitchens/epic-kitchens-100-annotations) 按区间计数。TIM 另用 EPIC-SOUNDS 声音区间监督音频侧。表 1 取视觉动作验证集。

## 5. 方法是怎样一步步做出来的？

1. 视觉端拼接 Omnivore 与 VideoMAE-L 的特征，声音端采用 Auditory SlowFast。把两路信息投到共同维度，每个片段保留自己的起止时间。

2. 给目标区间创建一个查询标记。用多层感知机编码开始与结束时刻，再加入模态信息，让网络区分这次要回答的是声音事件还是可见动作。

3. Transformer 允许查询参考前后文，分类头读取查询对应的输出。训练时另用区间之间的时间距离作为辅助监督，多个动作可以在一个窗口里一起处理。

## 6. 把数据走过的路径画出来

```text
声画分别抽特征
   ↓
给特征附上时间区间和模态
   ↓
加入待识别区间的查询
   ↓
Transformer 读取周围上下文
   ↓
动词、名词和动作分类
```

**读代码**　从[作者仓库](https://github.com/JacobChalk/TIM)的 `recognition/` 看起。先用识别目录下的说明核对区间标注，再去 feature_extractors 看声画两路特征怎样抽取。

**计算开销与实验设置**　第 4 节使用 4 层、每层 8 个注意力头的编码器。批大小为 64，训练 100 轮。每 0.2 秒取一次长 1 秒的特征。

复查门槛较高。作者提供特征抽取工具、处理后的标注说明和模型入口。仅计融合器耗时会漏掉两路特征抽取。

## 7. 和前人相比，改了哪里？

[EPIC-Fusion](../22-EPIC-Fusion/README.md) 研究同一段第一视角视频里声音、画面和运动信息怎样互补。TIM 把要回答的时间段显式交给网络，并允许声音和画面各有自己的区间。两篇使用不同版本的 EPIC 数据。

## 8. 评价指标怎么算？

**动词、名词与动作 Top-1**　分别检查最高分的动词、名词和完整动作是否正确。TIM 在训练和验证出现的 3,806 个有效动作组合中直接分类。

> 算例　真值是打开抽屉，预测是打开冰箱。动词对，名词和动作都错。动词与名词两列相乘也算不出动作准确率。

## 9. 实验能说明什么？

[表 1，EPIC-KITCHENS-100 验证集，比较同一方法有无音频](https://openaccess.thecvf.com/content/CVPR2024/papers/Chalk_TIM_A_Time_Interval_Machine_for_Audio-Visual_Action_Recognition_CVPR_2024_paper.pdf#page=6)

| 比较项 | 论文结果 | 读表条件 |
| --- | --- | --- |
| 仅视觉 | 76.2% / 66.4% / 56.4% | 动词 / 名词 / 动作 |
| 视觉加音频 | 77.1% / 67.2% / 57.5% | 同样的三项 |
| M&M，声画 | 72.0% / 66.3% / 53.6% | 原表列出的外部方法 |

比较 TIM 自己的两行，完整动作准确率高了 1.1 个百分点。声画模型训练还利用了 EPIC-SOUNDS 的事件标注，这个差值包含整套声画设置的变化。

## 10. 目前做到了什么程度？

[表 7](https://openaccess.thecvf.com/content/CVPR2024/papers/Chalk_TIM_A_Time_Interval_Machine_for_Audio-Visual_Action_Recognition_CVPR_2024_paper.pdf#page=8) 把区间仅编码为中心位置时动作准确率是 55.6%，拼接完整区间表示时达到 57.5%。和 [SimMMDG](../23-SimMMDG/README.md) 的跨厨房泛化实验相比，任务、标签和测试域都不相同。

## 11. 还有什么局限，后来怎么改？

**第一点**　识别实验假设已知要问哪一段。[图 7](https://openaccess.thecvf.com/content/CVPR2024/papers/Chalk_TIM_A_Time_Interval_Machine_for_Audio-Visual_Action_Recognition_CVPR_2024_paper.pdf#page=8) 把区间前后移，短动作尤其容易受影响。同一篇的检测扩展还需要回归边界，应另看检测指标。

**第二点**　声音可能来自画外，或者厨房里有另一件东西同时发声。[SimMMDG](../23-SimMMDG/README.md) 考察了换环境时怎样保留各模态独有信息，能给出另一种检查途径。暂未确认有后续同协议实验彻底排除声源干扰。

## 12. 如果自己检查一次

> 待验证的思路　分开做两种扰动。第一种只动音轨，第二种只改查询的起止时间。前者检查声画同步，后者检查模型是否依赖准确边界。

## 13. 汇报时可以这样讲

这篇有个很好懂的设计。给模型一段长视频，再告诉它这次问的是哪两秒。声音不必和动作同时开始，也能帮忙判断发生了什么。

---

数字来自论文或标明的公开清单，未在本地重训。这里给出有出处的对照，不宣称是实时最高分。

本地副本位置为 `paper.pdf`，公开版请点页首 PDF。需要离线阅读时可用[首页的下载脚本](../../README.md#离线阅读)。
