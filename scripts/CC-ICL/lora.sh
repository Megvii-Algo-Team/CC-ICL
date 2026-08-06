model_name="Qwen2.5-VL-7B-Instruct"

model_path="Qwen/Qwen2.5-VL-7B-Instruct"

dataset_name="Industrial-train"

output_path="lora_output"

swift sft \
    --model $model_path \
    --train_type lora \
    --dataset $dataset_name \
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
    --save_steps 500 \
    --save_total_limit 2 \
    --logging_steps 1 \
    --output_dir $output_path \
    --system 'You are a helpful assistant.' \
    --warmup_ratio 0.05 \
    --dataloader_num_workers 1 \
    --model_author swift \
    --model_name swift-robot
