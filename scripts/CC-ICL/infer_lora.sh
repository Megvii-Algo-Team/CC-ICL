#!/bin/bash
set -ex

model_name="Qwen2.5-VL-7B-Instruct"
model_path="Qwen/Qwen2.5-VL-7B-Instruct"

# Path to the LoRA checkpoint
adapter_path="<path_to_lora_checkpoint>"

datasetA="Industrial-testA"
datasetB="Industrial-testB"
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
