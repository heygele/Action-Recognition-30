[返回目录](../../README.md)　/　[上一篇 GroupFormer](../21-GroupFormer/README.md)　/　[下一篇 SimMMDG](../23-SimMMDG/README.md)

# 22　EPIC-Fusion（ICCV 2019）

**手被水槽挡住了，流水声能不能帮你认出动作？**

## 1. 论文与分类

**EPIC-Fusion: Audio-Visual Temporal Binding for Egocentric Action Recognition**

Evangelos Kazakos、Arsha Nagrani、Andrew Zisserman、Dima Damen

[正式发表记录](https://openaccess.thecvf.com/content_ICCV_2019/html/Kazakos_EPIC-Fusion_Audio-Visual_Temporal_Binding_for_Egocentric_Action_Recognition_ICCV_2019_paper.html) / [论文 PDF](https://arxiv.org/pdf/1908.08498) / [作者代码](https://github.com/ekazakos/temporal-binding-network)

| [研究任务](../../01-研究任务/README.md) | [输入模态](../../02-输入模态/README.md) | [学习范式](../../03-学习范式/README.md) | [技术路线](../../04-技术路线/README.md) | [应用场景](../../05-应用场景/README.md) |
| --- | --- | --- | --- | --- |
| 组合动作识别、细粒度识别 | RGB、光流、音频、多模态 | 监督学习 | 2D CNN、双流与多流 | 第一视角、厨房操作 |

对应清单为 [训练动作](https://raw.githubusercontent.com/epic-kitchens/epic-kitchens-55-annotations/master/EPIC_train_action_labels.csv)、[S1 时间戳](https://raw.githubusercontent.com/epic-kitchens/epic-kitchens-55-annotations/master/EPIC_test_s1_timestamps.csv) 和 [S2 时间戳](https://raw.githubusercontent.com/epic-kitchens/epic-kitchens-55-annotations/master/EPIC_test_s2_timestamps.csv)。统计排除了各表的标题行。

## 2. 作者想解决什么问题？

第一视角里手正被碗挡住，画面上只看见水槽。这时传来的流水声可能告诉你水龙头开了。作者关心的还有另一层，声音在什么时候加入画面，才能和一次具体操作对应起来？

## 3. 输入和输出长什么样？

**输入**　依据已给定的动作边界切出短片，同一局部时间窗里取 RGB 图像、光流和音频频谱。原文使用 125 个动词类、331 个名词类。

**输出**　模型产生动词和名词分数，据组合规则给动作对打分。动词答对而名词错误，完整动作仍然是错的。

> 假如真值是打开抽屉，输出打开冰箱，动词列会记一次正确。名词列和动作列都记错。分开看三列，才会知道究竟哪个环节变难了。

## 4. 数据从哪来，训练和评测怎样分？

### [EPIC-KITCHENS-55](https://github.com/epic-kitchens/epic-kitchens-55-annotations)

参与者在自家厨房佩戴摄像机记录操作。长视频按起止帧切分，动作有动词和名词两层标签。第一版约 55 小时。EPIC-Fusion 论文称 39,596 段。下表按当前官方 CSV 的数据行统计，共 39,448 条，版本差异未核清。

| 训练集 | 验证集 | 测试或评测集 |
| --- | --- | --- |
| 官方训练部分 28,472 段 | 需要调参时从训练部分另划，要说明划分办法 | 已见厨房 S1 为 8,047 段，未见厨房 S2 为 2,929 段 |

同一个动词能搭配不同名词。动词预测正确、名词错误，完整动作仍然算错。不能把后来 EPIC-100 的验证成绩塞进这张表。

## 5. 方法是怎样一步步做出来的？

1. 先把视频分段，再围绕每个采样时间点提取不同模态。声音是一个时间窗里的信号，需要和图像帧使用统一的时间坐标。

2. Temporal Binding Network 在局部阶段让不同模态相遇。一个敲击声可以和附近手部运动结合，避免只在最终类别分数上做平均。

3. 把多段局部证据合到视频级别，分别监督动词与名词。作者还研究了音画偏移和无关背景声音的影响。

## 6. 把数据走过的路径画出来

```text
动作区间
   ↓
同步采样三种线索
   ↓
各分支提特征
   ↓
局部融合
   ↓
跨段汇总
   ↓
动词及名词
```

**读代码**　从[作者仓库](https://github.com/ekazakos/temporal-binding-network)的 `preprocessing_epic、video_records 与 train_val` 看起。对齐动作起止时间、声音窗口和采帧索引。fuse_results_epic.py 负责结果融合，要与网络内部的融合区分开。

**计算开销与实验设置**　论文从未裁剪录像里取 1.28 秒音频，短动作可能听到边界外的声音。输入使用 256×256 的对数频谱。训练批量 128，80 轮。

把音频严格裁在标注区间内重算一组，是一种检验边界外上下文影响的办法。实验中要记录短音频如何补齐。

## 7. 和前人相比，改了哪里？

[TSN](../02-TSN/README.md) 提供分段采样和整段监督。这里把每段扩展成有声音、外观、运动的时间窗口，让分支在较早阶段就有机会学习相互配合。

## 8. 评价指标怎么算？

**动词、对象和完整动作 Top-1**　动词列只比较动作词，对象列只比较操作物，完整动作要求最高分组合与真值配对一致。组合排名取决于作者如何生成联合分数。

> 算例　10 段中动词对 8 段、对象对 7 段，并不知道两列各自错的是哪几段。即使按两列第一名配对，完整动作也可能只对 5～7 段。

## 9. 实验能说明什么？

[表 1，EPIC-55 的完整动作 Top-1，已见厨房 S1 与未见厨房 S2](https://arxiv.org/pdf/1908.08498#page=6)

| 比较项 | 论文结果 | 读表条件 |
| --- | --- | --- |
| 仅声音 | 14.21% / 6.45% | S1 / S2 |
| RGB 加光流 | 30.31% / 16.80% | 两种视觉线索 |
| 加入声音 | 34.80% / 19.06% | TBN 全模态 |

在 S1 和 S2 上加入声音分别增加 4.49 和 2.26 个百分点。S2 完整版动词有 52.69%，名词有 27.86%，动作只有 19.06%。把两个单项准确率直接相乘，隐含了两类错误独立的假设。

## 10. 目前做到了什么程度？

在 EPIC-55 原协议，[表 4](https://arxiv.org/pdf/1908.08498#page=8) 集成版的 S1 和 S2 动作 Top-1 为 **36.66% / 20.97%**。后来 [EPIC-KITCHENS-100 论文表 3](https://arxiv.org/pdf/2006.13256) 的 SlowFast 验证动作分为 38.54%，未见参与者为 29.67%。后一项改变了数据版本、标签和划分，只能单列。

## 11. 还有什么局限，后来怎么改？

**第一点**　同一厨房的设备声可能本身就能暴露环境身份。[SimMMDG](../23-SimMMDG/README.md) 专门将厨房作为域轮流留出，考察跨环境迁移。它使用的是八种动作，分数和这里的完整动作不可直接对照。

**第二点**　切片已经给出了动作发生时间。若长视频中两个动作重叠，同一声音归属于谁并不明确。[Assembly101](../29-Assembly101/README.md) 展示了多视角操作中的短动作划分，尚不能据此认定声音归属得到解决。

## 12. 如果自己检查一次

> 待验证的思路　保留视频画面，把声音向前或向后错开不同长度，再加一组来自同一厨房的随机音频。若随机音频仍然有帮助，要排查模型有没有借环境猜标签。

## 13. 汇报时可以这样讲

这篇让我看到音频的价值要按动作和厨房分别判断。声音单独认得一般，也可以在手被挡住时补充局部信息。

---

数字来自论文或标明的公开清单，未在本地重训。这里给出有出处的对照，不宣称是实时最高分。

本地副本位置为 `paper.pdf`，公开版请点页首 PDF。需要离线阅读时可用[首页的下载脚本](../../README.md#离线阅读)。
