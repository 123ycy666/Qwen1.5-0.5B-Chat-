# Qwen1.5-0.5B-Chat（本地副本）

简体中文说明：这个仓库包含一个用于加载并运行 Qwen1.5 聊天模型的最小示例脚本和模型文件副本。

**目录概览**
- **`ai.py`**: 仓库根目录的示例运行脚本，演示如何使用 `transformers` 加载模型并进行一次对话推理。见 [ai.py](ai.py#L1-L200).
- **`qwen_model/`**: 模型权重与相关配置文件的本地目录（包含 `model.safetensors`, `config.json`, `tokenizer.json` 等）。

**快速说明**
- 本示例使用 `transformers.AutoModelForCausalLM` 与 `AutoTokenizer` 加载模型，并调用 `tokenizer.apply_chat_template` 拼接对话上下文（实现见 `ai.py`）。
- 脚本会自动选择设备：若检测到 CUDA 则使用 GPU，否则回退到 CPU。

**运行要求**
- Python 3.8+（推荐 3.10/3.11）。
- 安装 PyTorch 与 Transformers：

```bash
pip install -U pip
pip install transformers>=4.37.0 torch
```

注：`qwen_model/README.md` 建议使用 `transformers>=4.37.0`，否则可能出现 `KeyError: 'qwen2'`。

**如何运行**
1. 确保模型文件位于 `qwen_model/`，磁盘空间与显存足够。
2. 在仓库根目录运行：

```bash
python ai.py
```

脚本会加载分词器与模型，然后执行一次示例对话并打印模型回答（见 [ai.py](ai.py#L1-L200)）。

**国内高速下载（ModelScope / 魔搭社区）**
在国内网络环境下，可以使用魔搭社区（ModelScope）来加速模型下载并直接将模型存储到本地目录 `qwen_model/`：

```bash
pip install modelscope
# 将模型下载到当前目录下的 ./qwen_model
modelscope download --model qwen/Qwen1.5-0.5B-Chat --local_dir ./qwen_model
```

使用 ModelScope 下载可以显著避开国际网络波动并获得更高的下载速度；下载完毕后即可运行 `python ai.py` 使用本地模型。

**推荐生成参数**
来自 `qwen_model/generation_config.json` 的推荐参数（示例）：

- `do_sample`: true
- `top_p`: 0.8
- `repetition_penalty`: 1.1
- `eos_token_id` / `bos_token_id` / `pad_token_id`：模型 tokenizer 特定值（见 [qwen_model/generation_config.json](qwen_model/generation_config.json#L1-L20)）

若需要调整生成策略，请以上述参数为基础进行实验。

**模型与许可**
- 模型权重文件：`qwen_model/model.safetensors`。
- 许可与更多信息参见模型目录中的 [qwen_model/README.md](qwen_model/README.md#L1-L120) 与 [qwen_model/LICENSE](qwen_model/LICENSE#L1-L1)。

**注意事项**
- 模型较大，加载与推理对显存与内存要求高；在资源受限环境下请考虑使用量化版本（GPTQ/AWQ/GGUF 等）。
- 如果使用 GPU, 请安装与 CUDA 版本匹配的 `torch` 包。

**下一步建议**
- 若需更好的推理性能：参考 Hugging Face 的 `device_map` 与 `torch_dtype="auto"` 配置，或使用量化模型。
- 如需把示例扩展为服务化接口，可创建一个小的 FastAPI/Flask 包装脚本并复用 `ai.py` 中的加载逻辑。

---

