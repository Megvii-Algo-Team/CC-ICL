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
  <a href="README_CN.md">
    <img src="https://img.shields.io/badge/%E8%AF%AD%E8%A8%80-%E7%AE%80%E4%BD%93%E4%B8%AD%E6%96%87-red.svg" alt="Chinese">
  </a>
</p>

</div>

## Motivation
<p align="center">
  <img src="figures/fig1.png" alt="Overview" width="1000"/>
</p>

Vision-language models (VLMs) have demonstrated remarkable in-context learning (ICL) capabilities by solving unseen tasks without parameter updates. Existing ICL benchmarks primarily evaluate **task induction**, where demonstrations specify *what* task to perform. However, many real-world applications require a different **criterion adaptation** capability: the **task semantics remain unchanged while the decision criterion changes**. 

To address this overlooked problem, we make three main contributions:

- We introduce **Criterion-Conditional In-Context Learning (CC-ICL)** for multimodal in-context learning that focuses on criterion adaptation

- We present **CC-Bench**, the first multi-domain benchmark for evaluating criterion adaptation in vision-language models, together with two complementary metrics to disentangle adaptability from robustness.

- We reveal a prevalent rigid boundary bias in state-of-the-art VLMs, and show that a simple multi-criterion training (MCT) strategy substantially improves criterion adaptability in 7B-scale models with minimal loss of robustness


## CC-Bench

CC-Bench is the first multi-domain benchmark designed to evaluate criterion adaptation ability of vision-language models (VLMs). It measures whether models can adjust their decisions under different criteria while keeping the same task semantics.

### Benchmark Construction

<p align="center">
  <img src="figures/fig2.png" alt="Category Split" width="300"/>
</p>

CC-Bench covers three domains, including Industrial Inspection, Medical Diagnosis, and Video Surveillance. A hierarchical data structure is adopted, where categories define the task semantics and fine-grained sub-categories are used to construct criterion-dependent labels.


<p align="center">
  <img src="figures/fig3.png" alt="Criterion-Conditional Labeling" width="300"/>
</p>

By remapping fine-grained states under different criteria, CC-Bench creates criterion shifts within the same task. Samples are divided into criterion-sensitive samples, whose labels change with criteria, and criterion-invariant samples, whose labels remain unchanged.


### Evaluation Metrics

CC-Bench introduces two complementary metrics:
- **Criterion Sensitivity (CS):** measures whether models can adapt predictions according to the active criterion.

$$
\text{CS} = \frac{1}{|\mathcal{X}_{\text{sen}}|} \sum_{x \in \mathcal{X}_{\text{sen}}} \prod_{M \in \mathcal{M}} \mathbb{I}\big[\arg\max_{y}p_{\theta}(y|x,S_M) = y^M\big]
$$

- **Criterion Invariance (CI):** measures whether models maintain consistent predictions when criterion shifts do not affect the ground-truth label.

$$
\text{CI} = \frac{1}{|\mathcal{X}_{\mathrm{inv}}|} \sum_{x \in \mathcal{X}_{\mathrm{inv}}} \prod_{M \in \mathcal{M}} \mathbb{I}\big[\arg\max_{y}p_{\theta}(y|x,S_M) = y^M\big]
$$

A capable model should achieve both high CS (adaptability) and high CI (robustness).

## Performance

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

Evaluation of MCT's effectiveness. $\Delta$ represents the performance difference after MCT tuning compared to the base model. Finally, avg($\Delta$) summarizes the average improvement across all evaluated models.



# Quick Start

## Setup

### Option 1: Install From Current Repo

- install ms-swift from repo:
```
pip install -e .
```
- install deepspeed and qwen-vl-utils:
```
pip install deepspeed==0.17.5 qwen-vl-utils
```

### Option 2: Add Scripts into Official ms-swift Repo

- download and install offical ms-swift repo
```shell
# pip install git+https://github.com/modelscope/ms-swift.git

git clone https://github.com/modelscope/ms-swift.git
cd ms-swift
# The main branch is for swift 4.x. To install swift 3.x, please run the following command:
# git checkout release/3.12
pip install -e .

# Using uv
uv pip install -e . --torch-backend=auto
```
- copy the files in `./scripts/CC-ICL` to the same path in the ms-swift repo (`./scripts/CC-ICL`)
- register datasets into ms-swift repo as `./swift/llm/dataset/dataset/mllm.py`

## Dataset Registration

The datasets used for training and evaluation have been registered in the ms-swift dataset registry. Please download the dataset from [Hugging Face](https://huggingface.co/datasets/Megvii-Algo-Team/CC-Bench) and place it under `/data/CC-Bench`.


The dataset registration follows the MS-Swift dataset format. If you want to use a new dataset for training or evaluation, please first add the dataset registration information in `./swift/llm/dataset/dataset/mllm.py`.

Specifically, you need to define the dataset name, data path, and corresponding preprocessing configuration. After registration, the dataset can be directly used through the `--dataset` argument in training or the `--val_dataset` argument in inference.

For example:

```shell
--dataset <your_dataset_name> 
```

## Infer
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

Parameter Configuration
- `<path_to_lora_checkpoint>`: the path to the trained LoRA adapter checkpoint. Remove `--adapters` if inference is performed without LoRA.
- `<dataset_name_A>` and `<dataset_name_B>`: should be replaced with the registered dataset name in `./swift/llm/dataset/dataset/mllm.py`.

- `<model_type>`:

<div align="center">

| model_name | model_type |
|------------|------------|
| Qwen2.5-VL-7B-Instruct | qwen2_5_vl |
| Qwen2.5-VL-32B-Instruct | qwen2_5_vl |
| Qwen3-VL-Instruct-8B | qwen3_vl |
| InternVL-3.5-8B | internvl3_5 |
| LLaVA-OneVision-1.5-8B-Instruct | llava_onevision1_5 |

</div>

- `<adapters>`: adapter_path specifies the LoRA checkpoint. If not using LoRA, remove:
```
--adapters $adapter_path
```

## Evaluation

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
Parameter Configuration
- `<path_to_gt_A>` and `<path_to_gt_B>`: paths to the ground-truth annotation files under different criteria.
- `<path_to_prediction_A>` and `<path_to_prediction_B>`: paths to the model prediction files generated by the inference stage.


## MCT Training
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
Parameter Configuration
- `<your_dataset_name>` should be replaced with the registered dataset name in `./swift/llm/dataset/dataset/mllm.py`.
- `<your_output_dir>` specifies the directory to save the training checkpoints and should be customized according to your experiment.
- `<target_regex>` LoRA Layer Selection. Example configurations:
  - Apply LoRA to ALL transformer layers

    ```bash
    --target_regex '.*language_model\.layers\.(\d+)\.(self_attn)\.(k_proj|q_proj)$'
    ```

  - Apply LoRA only to layers 0–5

    ```bash
    --target_regex '.*language_model\.layers\.([0-5])\.(self_attn)\.(k_proj|q_proj)$'
    ```

# License
This repo is licensed under the [Apache License (Version 2.0)](LICENSE). For models and datasets, please refer to the original resource page and follow the corresponding License.

# Acknowledgement
Thanks to the open source of the following projects:
- [ms-swift](https://github.com/modelscope/ms-swift)
- [Qwen3-VL Series](https://huggingface.co/collections/Qwen/qwen3-vl) and [Qwen3.5-VL Series](https://huggingface.co/collections/Qwen/qwen25-vl)
- [InternVL3.5 Series](https://huggingface.co/collections/OpenGVLab/internvl35)
- [LLaVA-OneVision-1.5 Series](https://huggingface.co/collections/mvp-lab/llava-onevision-15)