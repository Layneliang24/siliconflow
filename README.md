# SiliconFlow API 对话脚本

这是一个用于与 SiliconFlow API 进行对话的 Python 脚本。

## 功能特性

- 🤖 **完整的API封装**: 支持SiliconFlow的聊天完成API
- 🎯 **顶级模型支持**: 内置8个最强大的AI模型，包括DeepSeek-R1、DeepSeek-V3、QwQ-32B等
- 🔄 **智能模型切换**: 一键切换不同专业领域的顶级模型
- 💬 **交互式聊天界面**: 命令行交互式对话体验，支持模型选择
- 🌊 **流式输出**: 支持实时流式响应
- ⚙️ **参数调节**: 可调节temperature、max_tokens等参数
- 🧠 **推理模式**: DeepSeek-R1支持思维链推理模式
- 🛡️ **错误处理**: 完善的异常处理和错误提示
- 📝 **使用示例**: 提供详细的编程示例和模型对比演示

## 安装依赖

```bash
pip install -r requirements.txt
```

## 🎯 支持的顶级模型

本脚本内置了SiliconFlow平台上最强大的8个AI模型：

| 序号 | 模型名称 | 专业领域 | 特色能力 |
|------|----------|----------|----------|
| 1 | **DeepSeek-R1** | 🧠 推理专家 | 最强推理能力，支持思维链，数学/逻辑问题专家 |
| 2 | **DeepSeek-V3** | 🌟 综合旗舰 | 671B参数，综合能力最强，多语言支持 |
| 3 | **QwQ-32B** | 🤔 思维专家 | 32K上下文，擅长复杂推理和问题分析 |
| 4 | **GLM-Z1-32B** | ⚡ 效率之王 | 高效推理，平衡性能与速度 |
| 5 | **GLM-4-32B** | 📚 知识专家 | 丰富知识库，适合问答和内容生成 |
| 6 | **Qwen3-14B** | 🚀 新一代 | 最新架构，优秀的中英文能力 |
| 7 | **GLM-4.5V** | 👁️ 多模态 | 支持图像理解，视觉+文本双重能力 |
| 8 | **Qwen2.5-Coder** | 💻 代码专家 | 专业编程助手，代码生成和调试专家 |

## 使用方法

### 🎮 交互式使用

```bash
python siliconflow_chat.py
```

启动后，你可以使用以下命令：

- **基础对话**：直接输入问题进行对话
- **模型管理**：
  - `models` - 查看所有可用模型
  - `model` - 显示当前使用的模型
  - `model [数字]` - 切换到指定模型（如：`model 1` 切换到DeepSeek-R1）
- **输出模式**：
  - `stream` - 切换到流式输出模式
  - `normal` - 切换回普通模式
- **退出程序**：`quit` 或 `exit`

### 💻 编程使用

```python
from siliconflow_chat import SiliconFlowChat

# 创建聊天实例
chat = SiliconFlowChat("your-api-key")

# 查看所有模型
chat.show_models()

# 切换到最强推理模型
chat.switch_model("1")  # DeepSeek-R1

# 普通对话
response = chat.chat("解决这个数学问题：2x + 5 = 15")
print(response)

# 切换到代码专家模型
chat.switch_model("8")  # Qwen2.5-Coder

# 流式对话
for chunk in chat.chat_stream("用Python写一个快速排序"):
    print(chunk, end="", flush=True)
```

### 📋 运行示例

```bash
python example.py
```

## 🔧 API参数说明

### 基础参数
- `message`: 用户输入的消息内容
- `model`: 使用的模型名称（默认: "Qwen/QwQ-32B-Preview"）
- `temperature`: 控制输出随机性，0-2之间（默认: 0.7）
- `max_tokens`: 最大输出token数（默认: 1024）
- `stream`: 是否使用流式输出（默认: False）

### DeepSeek-R1 特殊参数
- `enable_thinking`: 启用思维链推理（默认: True）
- `thinking_budget`: 思维预算，控制推理深度（默认: 30000）

## 🎯 模型选择建议

### 根据任务类型选择模型：

**🧠 数学/逻辑推理** → **DeepSeek-R1**
- 复杂数学问题
- 逻辑推理
- 科学计算
- 需要步骤分析的问题

**💻 编程开发** → **Qwen2.5-Coder-32B**
- 代码生成
- 代码调试
- 算法实现
- 技术文档

**🌟 综合任务** → **DeepSeek-V3**
- 长文本处理
- 多语言翻译
- 创意写作
- 综合分析

**🤔 复杂分析** → **QwQ-32B**
- 问题分析
- 方案设计
- 思维导图
- 决策支持

**📚 知识问答** → **GLM-4-32B**
- 百科知识
- 学术问题
- 历史文化
- 常识问答

**👁️ 图像理解** → **GLM-4.5V**
- 图片描述
- 视觉问答
- 图表分析
- 多模态任务

## 配置说明

脚本中已经包含了提供的 API 密钥。如需使用其他密钥，请修改相应文件中的 `api_key` 变量。

## 注意事项

1. 确保网络连接正常
2. API 密钥需要有效
3. 注意 API 调用频率限制
4. 流式模式可能需要 API 支持

## 文件说明

- `siliconflow_chat.py`: 主要的聊天脚本和类定义
- `example.py`: 使用示例
- `requirements.txt`: 依赖包列表
- `README.md`: 说明文档