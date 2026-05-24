import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

# 1. 指定模型ID与设备
# 注意：请将 model_id 替换为你实际下载的模型路径或 Hugging Face 上的模型名称
model_id = r"D:\a_example\QwenQwen1.5-0.5B-Chat\qwen_model"
# 优先使用GPU (CUDA)，如果没有则自动使用CPU
device = "cuda" if torch.cuda.is_available() else "cpu"
print(f"正在使用设备: {device}")

# 2. 加载分词器与模型
# 首次运行会自动从 Hugging Face 下载模型文件，请耐心等待
print("正在加载模型和分词器...")
tokenizer = AutoTokenizer.from_pretrained(model_id)
model = AutoModelForCausalLM.from_pretrained(model_id).to(device)
print("模型和分词器加载完成！\n")

# 3. 准备对话输入
messages = [
    {"role": "system", "content": "You are a helpful assistant."},
    {"role": "user", "content": "你好，请介绍你自己。"}
]

# 使用分词器的模板格式化输入
text = tokenizer.apply_chat_template(
    messages,
    tokenize=False,
    add_generation_prompt=True
)

# 编码输入文本并移动到指定设备
model_inputs = tokenizer([text], return_tensors="pt").to(device)

# 4. 模型生成回答
print("模型正在思考中...\n")
with torch.no_grad(): # 推理阶段不需要计算梯度，节省内存
    generated_ids = model.generate(
        model_inputs.input_ids,
        attention_mask=model_inputs.attention_mask,
        max_new_tokens=512
    )

# 5. 解码并打印结果
# 截取掉输入部分的 Token ID，只保留模型新生成的回答
generated_ids = [
    output_ids[len(input_ids):] for input_ids, output_ids in zip(model_inputs.input_ids, generated_ids)
]

# 将数字 ID 翻译回人类可读的文本
response = tokenizer.batch_decode(generated_ids, skip_special_tokens=True)[0]

print("模型的回答:")
print(response)