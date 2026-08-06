<div align="center">

<h2>[ICML 2026] Criterion-Conditional In-Context Learning: Evaluating Criterion-Shift Adaptation in Vision-Language Models</a></h2>

Kaiyun Yang\*, Ruilin Yang\*, Zhimin Yao, Jikai Wang†, and Wei Ge†

<br>

<p align="center">
  <a href="https://arxiv.org/abs/2607.02575">
    <img src="https://img.shields.io/badge/Paper-arXiv-b31b1b.svg" alt="Paper">
  </a>
  <a href="https://huggingface.co/datasets/Megvii-Algo-Team/CC-Bench">
    <img src="https://img.shields.io/badge/Data-Huggingface-yellow.svg" alt="Data">
  </a>
  <a href="LICENSE">
    <img src="https://img.shields.io/badge/License-Apache%202.0-blue.svg" alt="License">
  </a>
  <a href="README.md">
    <img src="https://img.shields.io/badge/Language-English-blue.svg" alt="English">
  </a>
</p>

</div>

## 研究动机
<p align="center">
  <img src="figures/fig1.png" alt="Overview" width="1000"/>
</p>

视觉语言模型（Vision-Language Models, VLMs）已展现出强大的上下文学习（In-Context Learning, ICL）能力，无需更新参数即可解决未见过的任务。现有 ICL 基准主要评估 **任务归纳(task induction)**：演示样本指定的是*要执行什么任务*。然而，许多实际应用需要的是另一种 **准则适应（criterion adaptation）** 能力：**任务语义保持不变，而决策准则发生变化**。

针对这一被忽视的问题，本文主要有三项贡献：

- 提出面向多模态上下文学习、聚焦准则适应的 **Criterion-Conditional In-Context Learning (CC-ICL)**

- 提出 **CC-Bench**：首个用于评估视觉语言模型准则自适应能力的多领域基准，并配套两项互补指标，以区分适应性与鲁棒性

- 揭示先进 VLMs 中普遍存在的刚性边界偏差（rigid boundary bias），并表明简单的多准则训练（Multi-Criterion Training, MCT）策略可在 7B 规模模型上显著提升准则适应性，同时对鲁棒性损失很小


## CC-Bench

CC-Bench 是首个用于评估视觉语言模型（VLMs）准则适应能力的多领域基准。它衡量模型能否在保持相同任务语义的前提下，根据不同准则调整决策。

### 基准构建

<p align="center">
  <img src="figures/fig2.png" alt="Category Split" width="300"/>
</p>

CC-Bench 覆盖三个领域，包括工业检测（Industrial Inspection）、医学诊断（Medical Diagnosis）与视频监控（Video Surveillance）。采用层次化数据结构：类别用于定义任务语义，细粒度子类别用于构建依赖于准则的标签。


<p align="center">
  <img src="figures/fig3.png" alt="Criterion-Conditional Labeling" width="300"/>
</p>

通过在不同准则下重新映射细粒度状态，CC-Bench 在同一任务内构造准则偏移。样本分为准则敏感样本（criterion-sensitive，标签随准则变化）与准则不变样本（criterion-invariant，标签保持不变）。


### 评价指标

CC-Bench 引入两项互补指标：
- **Criterion Sensitivity (CS)：** 衡量模型能否根据当前激活的准则调整预测。

$$
\text{CS} = \frac{1}{|\mathcal{X}_{\text{sen}}|} \sum_{x \in \mathcal{X}_{\text{sen}}} \prod_{M \in \mathcal{M}} \mathbb{I}\big[\arg\max_{y}p_{\theta}(y|x,S_M) = y^M\big]
$$

- **Criterion Invariance (CI)：** 衡量当准则变化不影响真实标签时，模型能否保持一致预测。

$$
\text{CI} = \frac{1}{|\mathcal{X}_{\mathrm{inv}}|} \sum_{x \in \mathcal{X}_{\mathrm{inv}}} \prod_{M \in \mathcal{M}} \mathbb{I}\big[\arg\max_{y}p_{\theta}(y|x,S_M) = y^M\big]
$$

一个能力良好的模型应同时取得较高的 CS（适应性）与较高的 CI（鲁棒性）。

## 实验结果

<div align="center">

<table>
  <thead>
    <tr>
      <th rowspan="2">Model</th>
      <th colspan="3">Industrial Inspection</th>
      <th colspan="3">Medical Diagnosis</th>
      <th colspan="3">Video Surveillance</th>
    </tr>
    <tr>
      <th>CS</th>
      <th>CI</th>
      <th>Ov.</th>
      <th>CS</th>
      <th>CI</th>
      <th>Ov.</th>
      <th>CS</th>
      <th>CI</th>
      <th>Ov.</th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td colspan="10" align="center"><em>Qwen2.5-VL-7B-Instruct</em></td>
    </tr>
    <tr>
      <td>Base</td>
      <td>13.79</td>
      <td>39.74</td>
      <td>27.70</td>
      <td>8.54</td>
      <td>31.35</td>
      <td>20.09</td>
      <td>0.00</td>
      <td>28.57</td>
      <td>14.29</td>
    </tr>
    <tr>
      <td>MCT</td>
      <td>68.32</td>
      <td>74.63</td>
      <td>71.70</td>
      <td>83.11</td>
      <td>50.09</td>
      <td>66.39</td>
      <td>45.71</td>
      <td>81.90</td>
      <td>63.81</td>
    </tr>
    <tr>
      <td>Δ</td>
      <td>+54.53</td>
      <td>+34.89</td>
      <td>+44.00</td>
      <td>+74.57</td>
      <td>+18.74</td>
      <td>+46.30</td>
      <td>+45.71</td>
      <td>+53.33</td>
      <td>+49.52</td>
    </tr>
    <tr>
      <td colspan="10" align="center"><em>Qwen3-VL-8B-Instruct</em></td>
    </tr>
    <tr>
      <td>Base</td>
      <td>11.21</td>
      <td>83.02</td>
      <td>49.70</td>
      <td>13.23</td>
      <td>53.47</td>
      <td>33.61</td>
      <td>3.81</td>
      <td>90.95</td>
      <td>47.38</td>
    </tr>
    <tr>
      <td>MCT</td>
      <td>69.40</td>
      <td>69.22</td>
      <td>69.30</td>
      <td>72.51</td>
      <td>61.88</td>
      <td>67.13</td>
      <td>32.38</td>
      <td>80.95</td>
      <td>56.67</td>
    </tr>
    <tr>
      <td>Δ</td>
      <td>+58.19</td>
      <td>-13.80</td>
      <td>+19.60</td>
      <td>+59.28</td>
      <td>+8.41</td>
      <td>+33.52</td>
      <td>+28.57</td>
      <td>-10.00</td>
      <td>+9.29</td>
    </tr>
    <tr>
      <td colspan="10" align="center"><em>InternVL-3.5-8B</em></td>
    </tr>
    <tr>
      <td>Base</td>
      <td>16.81</td>
      <td>70.15</td>
      <td>45.40</td>
      <td>9.85</td>
      <td>41.04</td>
      <td>25.65</td>
      <td>14.76</td>
      <td>38.10</td>
      <td>26.43</td>
    </tr>
    <tr>
      <td>MCT</td>
      <td>36.64</td>
      <td>72.57</td>
      <td>55.90</td>
      <td>67.45</td>
      <td>62.07</td>
      <td>64.72</td>
      <td>36.19</td>
      <td>75.24</td>
      <td>55.71</td>
    </tr>
    <tr>
      <td>Δ</td>
      <td>+19.83</td>
      <td>+2.42</td>
      <td>+10.50</td>
      <td>+57.60</td>
      <td>+21.03</td>
      <td>+39.07</td>
      <td>+21.43</td>
      <td>+37.14</td>
      <td>+29.28</td>
    </tr>
    <tr>
      <td colspan="10" align="center"><em>LLaVA-OneVision-1.5-8B-Instruct</em></td>
    </tr>
    <tr>
      <td>Base</td>
      <td>15.95</td>
      <td>38.81</td>
      <td>28.20</td>
      <td>7.50</td>
      <td>29.43</td>
      <td>18.61</td>
      <td>17.14</td>
      <td>50.95</td>
      <td>34.05</td>
    </tr>
    <tr>
      <td>MCT</td>
      <td>56.25</td>
      <td>71.93</td>
      <td>64.60</td>
      <td>80.58</td>
      <td>48.99</td>
      <td>64.58</td>
      <td>29.05</td>
      <td>87.62</td>
      <td>58.33</td>
    </tr>
    <tr>
      <td>Δ</td>
      <td>+40.30</td>
      <td>+33.12</td>
      <td>+36.40</td>
      <td>+73.08</td>
      <td>+19.56</td>
      <td>+45.97</td>
      <td>+11.91</td>
      <td>+36.67</td>
      <td>+24.28</td>
    </tr>
    <tr>
      <td>avg(Δ)</td>
      <td>+43.21</td>
      <td>+14.16</td>
      <td>+27.63</td>
      <td>+66.13</td>
      <td>+16.94</td>
      <td>+41.22</td>
      <td>+26.91</td>
      <td>+29.29</td>
      <td>+28.10</td>
    </tr>
  </tbody>
</table>

</div>

MCT 有效性评估。$\Delta$ 表示 MCT 调优后相对基线模型的性能差异。最后，avg($\Delta$) 汇总所有评测模型上的平均提升幅度。



# 快速开始

## 环境配置

### 方式一：从当前仓库安装

- 从本仓库安装 ms-swift：
```
pip install -e .
```
- 安装 deepspeed 与 qwen-vl-utils：
```
pip install deepspeed==0.17.5 qwen-vl-utils
```

### 方式二：将脚本添加到官方 ms-swift 仓库

- 下载并安装官方 ms-swift 仓库
```shell
# pip install git+https://github.com/modelscope/ms-swift.git

git clone https://github.com/modelscope/ms-swift.git
cd ms-swift
# main 分支对应 swift 4.x。若需安装 swift 3.x，请执行：
# git checkout release/3.12
pip install -e .

# 使用 uv
uv pip install -e . --torch-backend=auto
```
- 将本仓库 `./scripts/CC-ICL` 中的文件复制到 ms-swift 仓库的相同路径（`./scripts/CC-ICL`）
- 参照 `./CC-ICL/swift/llm/dataset/dataset/mllm.py`，在 ms-swift 仓库中完成数据集注册

## 数据集注册

训练与评测所用数据集已在 ms-swift 的数据集注册表中完成注册。请从 [Hugging Face](https://huggingface.co/datasets/Megvii-Algo-Team/CC-Bench) 下载数据集，并放置于 `/data/CC-Bench` 目录下。


数据集注册遵循 MS-Swift 的数据集格式。若希望使用新数据集进行训练或评测，请先在 `./swift/llm/dataset/dataset/mllm.py` 中添加数据集注册信息。

具体而言，需要定义数据集名称、数据路径以及对应的预处理配置。注册完成后，可在训练时通过 `--dataset`、在推理时通过 `--val_dataset` 直接使用该数据集。

例如：

```shell
--dataset <your_dataset_name> 
```

## 推理
```
bash ./scripts/CC-ICL/infer_lora.sh
```

```shell
#!/bin/bash
set -ex

model_name="Qwen2.5-VL-7B-Instruct"
model_path="Qwen/Qwen2.5-VL-7B-Instruct"

# Path to the LoRA checkpoint
adapter_path="<path_to_lora_checkpoint>"

datasetA="<dataset_name_A>"
datasetB="<dataset_name_B>"
result_pathA="result/${model_name}-${datasetA}.jsonl"
result_pathB="result/${model_name}-${datasetB}.jsonl"

# Batch inference settings for the PT backend
max_batch_size=8  # Batch size for the PT backend; adjust based on GPU memory (recommended: 2-8)
max_new_tokens=1024

# infer test A
CUDA_VISIBLE_DEVICES=0,1 \
swift infer \
  --model $model_path \
  --adapters $adapter_path \
  --model_type qwen2_5_vl \
  --val_dataset $datasetA \
  --infer_backend pt \
  --max_batch_size $max_batch_size \
  --result_path $result_pathA \
  --max_new_tokens $max_new_tokens \

# infer test B
CUDA_VISIBLE_DEVICES=0,1 \
swift infer \
  --model $model_path \
  --adapters $adapter_path \
  --model_type qwen2_5_vl \
  --val_dataset $datasetB \
  --infer_backend pt \
  --max_batch_size $max_batch_size \
  --result_path $result_pathB \
  --max_new_tokens $max_new_tokens \
```

参数说明
- `<path_to_lora_checkpoint>`：已训练 LoRA adapter checkpoint 的路径。若不使用 LoRA 进行推理，请移除 `--adapters`。
- `<dataset_name_A>` 与 `<dataset_name_B>`：应替换为在 `./swift/llm/dataset/dataset/mllm.py` 中已注册的数据集名称。

- `<model_type>`：

<div align="center">

| model_name | model_type |
|------------|------------|
| Qwen2.5-VL-7B-Instruct | qwen2_5_vl |
| Qwen2.5-VL-32B-Instruct | qwen2_5_vl |
| Qwen3-VL-Instruct-8B | qwen3_vl |
| InternVL-3.5-8B | internvl3_5 |
| LLaVA-OneVision-1.5-8B-Instruct | llava_onevision1_5 |

</div>

- `<adapters>`：`adapter_path` 指定 LoRA checkpoint。若不使用 LoRA，请移除：
```
--adapters $adapter_path
```

## 评测

```
bash ./scripts/CC-ICL/eval_list.sh
```

```shell
#!/bin/bash
set -ex

# Ground-truth paths
gt_A_path="<path_to_gt_A>"
gt_B_path="<path_to_gt_B>"

# Prediction paths
pred_A_path="<path_to_prediction_A>"
pred_B_path="<path_to_prediction_B>"

python ./scripts/CC-ICL/eval_list.py \
  --pred $pred_A_path $pred_B_path \
  --gt $gt_A_path $gt_B_path
```
参数说明
- `<path_to_gt_A>` 与 `<path_to_gt_B>`：不同准则下真实标注文件的路径。
- `<path_to_prediction_A>` 与 `<path_to_prediction_B>`：推理阶段生成的模型预测文件路径。


## MCT 训练
```
bash ./scripts/CC-ICL/lora.sh
```

```shell
model_name="Qwen2.5-VL-7B-Instruct"

model_path="Qwen/Qwen2.5-VL-7B-Instruct"

swift sft \
    --model $model_path \
    --train_type lora \
    --dataset <your_dataset_name> \
    --torch_dtype bfloat16 \
    --num_train_epochs 2 \
    --per_device_train_batch_size 2 \
    --per_device_eval_batch_size 1 \
    --learning_rate 1e-4 \
    --lora_rank 4 \
    --lora_alpha 32 \
    --target_regex '.*language_model\.layers\.(\d+)\.(self_attn)\.(k_proj|q_proj)$' \
    --gradient_accumulation_steps 2 \
    --eval_steps 50 \
    --save_steps 50 \
    --save_total_limit 2 \
    --logging_steps 1 \
    --output_dir <your_output_dir> \
    --system 'You are a helpful assistant.' \
    --warmup_ratio 0.05 \
    --dataloader_num_workers 1 \
    --model_author swift \
    --model_name swift-robot
```
参数说明
- `<your_dataset_name>`：应替换为在 `./swift/llm/dataset/dataset/mllm.py` 中已注册的数据集名称。
- `<your_output_dir>`：指定保存训练 checkpoint 的目录，请按实验需求自行设置。
- `<target_regex>`：LoRA 层选择。示例配置：
  - 对全部 transformer 层应用 LoRA

    ```bash
    --target_regex '.*language_model\.layers\.(\d+)\.(self_attn)\.(k_proj|q_proj)$'
    ```

  - 仅对第 0–5 层应用 LoRA

    ```bash
    --target_regex '.*language_model\.layers\.([0-5])\.(self_attn)\.(k_proj|q_proj)$'
    ```

# 许可证
本仓库采用 [Apache License (Version 2.0)](LICENSE) 许可。关于模型与数据集，请参阅原始资源页面并遵循相应许可证。

# 致谢
感谢以下开源项目：
- [ms-swift](https://github.com/modelscope/ms-swift)
- [Qwen3-VL Series](https://huggingface.co/collections/Qwen/qwen3-vl) 与 [Qwen2.5-VL Series](https://huggingface.co/collections/Qwen/qwen25-vl)
- [InternVL3.5 Series](https://huggingface.co/collections/OpenGVLab/internvl35)
- [LLaVA-OneVision-1.5 Series](https://huggingface.co/collections/mvp-lab/llava-onevision-15)
