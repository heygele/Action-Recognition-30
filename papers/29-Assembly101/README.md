[返回目录](../../README.md)　/　[上一篇 SkeletonContext](../28-SkeletonContext/README.md)　/　[下一篇 CPR-Coach](../30-CPR-Coach/README.md)

# 29　Assembly101（CVPR 2022）

**认出正在拧东西，为什么还不知道在装哪一个零件？**

## 1. 论文与分类

**Assembly101: A Large-Scale Multi-View Video Dataset for Understanding Procedural Activities**

Fadime Sener、Dibyadip Chatterjee、Daniel Shelepov、Kun He、Dipika Singhania、Robert Wang、Angela Yao

[正式发表记录](https://openaccess.thecvf.com/content/CVPR2022/html/Sener_Assembly101_A_Large-Scale_Multi-View_Video_Dataset_for_Understanding_Procedural_Activities_CVPR_2022_paper.html) / [论文 PDF](https://assembly-101.github.io/assets/Assembly101.pdf) / [作者代码](https://github.com/assembly-101/assembly101-action-recognition)

| [研究任务](../../01-五维分类/01-研究任务/README.md) | [输入模态](../../01-五维分类/02-输入模态/README.md) | [学习范式](../../01-五维分类/03-学习范式/README.md) | [技术路线](../../01-五维分类/04-技术路线/README.md) | [应用场景](../../01-五维分类/05-应用场景/README.md) |
| --- | --- | --- | --- | --- |
| 组合动作识别、细粒度识别 | RGB、骨架 | 监督学习 | 2D CNN、GCN、时序关系建模 | 第一视角、装配操作、人手与物体 |

## 2. 作者想解决什么问题？

同样是拧紧，拧车轮和拧车身零件是两个动作。把摄像机戴在头上能看到手边细节，也可能被手挡住。作者同步记录多台相机下的装拆过程，让我们能追问视角、零件和动作频率怎样影响识别。

## 3. 输入和输出长什么样？

**输入**　这里只看给出动作边界后的片段分类。固定相机、头戴相机提供不同画面，另有手部三维姿态。标注从整套装配过程细分到短操作，视频分支使用 TSM，骨架基线使用 MS-G3D。

**输出**　分别预测动作动词、操作对象和二者组成的细粒度动作。整篇论文还评测预判、分割和错误识别，下面只摘 Recognition 行。

> 假设一段装配包含拿起轮子、按入轮轴、拧动轮子三个区间。给定第二段的起止时间后，模型要回答做了什么、作用在哪个对象上。预测下一步不在本表内。

## 4. 数据从哪来，训练和评测怎样分？

### [Assembly101](https://assembly-101.github.io/)

101 种可反复装拆的玩具，共 4,321 条装配或拆解序列。8 个固定视角、4 个第一视角，另有手部骨架。粗步骤里还包含短动作，每个短动作标注动词和物体。

| 训练集 | 验证集 | 测试或评测集 |
| --- | --- | --- |
| 约 60% 视频 | 约 15% | 约 25%，测试真值保留给在线评测 |

25 种玩具跨三个集合共享。其余玩具可用于评价未见对象上的泛化。多个相机看到的同一操作必须一起考虑，不能打散后当作独立证据。

## 5. 方法是怎样一步步做出来的？

1. 对同一个物理过程同步录制多路视频，使同一动作在不同相机下可以对应起来。这比临时找两组不同场地的视频更适合研究视角影响。

2. 通过动作边界和组合标签分离动作过程与物体身份。可直接检查到底是动词容易错，还是认不出零件。

3. 除总成绩外，还按常见与少见动作、训练见过与没见过的玩具拆开。作者另用单个摄像机组合建立视角迁移矩阵。

## 6. 把数据走过的路径画出来

```text
同步多机位和时间标注
   ↓
裁出短动作
   ↓
视觉或手部骨架基线
   ↓
动词和物体
   ↓
动作评分
```

**读代码**　从[作者仓库](https://github.com/assembly-101/assembly101-action-recognition)的 `TSM-action-recognition 与 MS-G3D-action-recognition` 看起。分别看视频和手部骨架基线。先固定相机和动作标签层级，再比较模型。

**计算开销与实验设置**　固定视角和第一视角分别有 8 和 4 个机位。表 6 除了分组均值还列逐机位成绩。

优先选择一个机位、一个标签层级核对样本数，避免将同步视角重复计成独立的装配过程。基线代码也按输入表示分开。

## 7. 和前人相比，改了哪里？

[EPIC-Fusion](../22-EPIC-Fusion/README.md) 展示了第一视角下的动词与名词识别。Assembly101 的贡献在于多视角同步记录、粗细两级标签和未见玩具评测。新意主要落在数据与评估设计，不必替它虚构一个新网络。

## 8. 评价指标怎么算？

**动词、对象和完整动作 Top-1**　动词列只比较动作词，对象列只比较操作物，完整动作要求最高分组合与真值配对一致。组合排名取决于作者如何生成联合分数。

> 算例　10 段中动词对 8 段、对象对 7 段，并不知道两列各自错的是哪几段。即使按两列第一名配对，完整动作也可能只对 5～7 段。

## 9. 实验能说明什么？

[表 5，细粒度识别，动词 / 物体 / 完整动作 Top-1](https://assembly-101.github.io/assets/Assembly101.pdf#page=6)

| 比较项 | 论文结果 | 读表条件 |
| --- | --- | --- |
| 固定视角 | 64.0 / 50.4 / 39.2 | 单位 % |
| 第一视角 | 47.0 / 34.3 / 23.0 | 头戴相机 |
| 全部视角汇总 | 58.5 / 45.2 / 34.0 | Fixed & Ego. 行 |

固定视角下，常见动作 Top-1 为 51.1%，少见动作只有 9.3%。总分 39.2% 无法代表长尾。第三行是不同视角上的汇总表现，不能直接讲成多相机融合后比单相机退步。

## 10. 目前做到了什么程度？

[原文表 5](https://assembly-101.github.io/assets/Assembly101.pdf#page=6) 中固定视角的动作 Top-1 是 **39.2%**，其中少见动作只有 9.3%。工业应用可另查 [OpenMarcie（CVPR 2026）表 3](https://openaccess.thecvf.com/content/CVPR2026/papers/Bello_OpenMarcie_Dataset_for_Multimodal_Action_Recognition_in_Industrial_Environments_CVPR_2026_paper.pdf#page=7)，只用视觉、排除空闲类时，自行车和 3D 打印机装配的宏平均 F1 分别为 0.757 和 0.705。宏 F1 先算每类精确率和召回率的调和平均，再给类别相同权重，与 Top-1 不同。

## 11. 还有什么局限，后来怎么改？

**第一点**　手挡住零件时，第一视角的局部特写也可能失去关键证据。表 6 中只在固定视角训练，到第一视角组只剩 2.2%，这是跨视角条件，和表 5 的 23.0% 有区别。

**第二点**　玩具装配与真实生产线存在环境和物件差异。[OpenMarcie（CVPR 2026）](https://openaccess.thecvf.com/content/CVPR2026/papers/Bello_OpenMarcie_Dataset_for_Multimodal_Action_Recognition_in_Industrial_Environments_CVPR_2026_paper.pdf) 进一步覆盖自行车和 3D 打印机装配。两者标注和指标不同，后者提供场景补充。

## 12. 如果自己检查一次

> 待验证的思路　对同一个动作区间配对固定和头戴画面，统计两边分别改对的动词与物体。再按是否见过玩具分组，检查视角优势来自识别动作还是看清零件。

## 13. 汇报时可以这样讲

我选它是因为可以在同一次操作上换机位看结果。把玩具装配当成受控研究场景比较合适，不能据此宣称生产线已经可用。

---

数字来自论文或标明的公开清单，未在本地重训。这里给出有出处的对照，不宣称是实时最高分。

本地副本位置为 `paper.pdf`，公开版请点页首 PDF。需要离线阅读时可用[首页的下载脚本](../../README.md#离线阅读)。
