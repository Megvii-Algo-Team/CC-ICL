#!/bin/bash
set -ex

# Ground-truth paths (Industrial Inspection)
gt_A_path="/data/CC-Bench/test/industrial_inspection/gt_A.json"
gt_B_path="/data/CC-Bench/test/industrial_inspection/gt_B.json"

# Prediction paths (should match infer_lora.sh result paths)
pred_A_path="result/Qwen2.5-VL-7B-Instruct-Industrial-testA.jsonl"
pred_B_path="result/Qwen2.5-VL-7B-Instruct-Industrial-testB.jsonl"

python ./scripts/CC-ICL/eval_list.py \
  --pred $pred_A_path $pred_B_path \
  --gt $gt_A_path $gt_B_path
