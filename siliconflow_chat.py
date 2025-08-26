#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
SiliconFlow API 对话脚本
使用SiliconFlow API进行AI对话
"""

import requests
import json
import sys

class SiliconFlowChat:
    def __init__(self, api_key):
        self.api_key = api_key
        self.base_url = "https://api.siliconflow.cn/v1/chat/completions"
        self.headers = {
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json"
        }
        
        # 顶级模型列表 - 按性能排序
        self.top_models = {
            "1": {
                "name": "deepseek-ai/DeepSeek-R1",
                "description": "🥇 DeepSeek-R1 - 最强推理模型，671B参数，可媲美GPT-4o和Claude-3.5",
                "features": ["超强推理能力", "数学编程专家", "支持思维链", "164K上下文"]
            },
            "2": {
                "name": "deepseek-ai/DeepSeek-V3",
                "description": "🥈 DeepSeek-V3 - 综合能力最强，671B参数MoE架构",
                "features": ["全能型模型", "高效推理", "代码生成", "128K上下文"]
            },
            "3": {
                "name": "Qwen/QwQ-32B",
                "description": "🥉 QwQ-32B - 阿里推理模型，32B参数高性价比",
                "features": ["推理专家", "数学能力强", "成本效益高", "32K上下文"]
            },
            "4": {
                "name": "THUDM/GLM-Z1-32B-0414",
                "description": "🏅 GLM-Z1-32B - 清华推理模型，32B参数媲美671B性能",
                "features": ["深度思考", "数学逻辑", "代码能力", "高效推理"]
            },
            "5": {
                "name": "THUDM/GLM-4-32B-0414",
                "description": "🏅 GLM-4-32B - 清华全能模型，32B参数媲美GPT-4o",
                "features": ["工程代码", "函数调用", "搜索问答", "报告生成"]
            },
            "6": {
                "name": "Qwen/Qwen3-14B",
                "description": "⭐ Qwen3-14B - 最新14B模型，支持思维模式切换",
                "features": ["思维切换", "创意写作", "角色扮演", "多轮对话"]
            },
            "7": {
                "name": "zai-org/GLM-4.5V",
                "description": "🎨 GLM-4.5V - 多模态视觉模型，106B参数支持图像视频",
                "features": ["视觉理解", "图像分析", "视频处理", "3D空间感知"]
            },
            "8": {
                "name": "Qwen/Qwen2.5-Coder-32B-Instruct",
                "description": "💻 Qwen2.5-Coder-32B - 专业代码模型",
                "features": ["代码生成", "代码补全", "编程助手", "多语言支持"]
            }
        }
        
        # 当前使用的模型
        self.current_model = "Qwen/QwQ-32B"  # 默认模型
    
    def show_models(self):
        """
        显示所有可用的顶级模型
        """
        print("\n🚀 SiliconFlow 顶级大模型列表：")
        print("=" * 60)
        for key, model_info in self.top_models.items():
            current_mark = " ← 当前使用" if model_info["name"] == self.current_model else ""
            print(f"[{key}] {model_info['description']}{current_mark}")
            print(f"    特性: {' | '.join(model_info['features'])}")
            print()
        print("💡 输入数字选择模型，如：model 1")
        print("💡 输入 'model' 查看当前模型")
        print("=" * 60)
    
    def switch_model(self, model_key):
        """
        切换模型
        
        Args:
            model_key (str): 模型编号
        
        Returns:
            bool: 切换是否成功
        """
        if model_key in self.top_models:
            old_model = self.current_model
            self.current_model = self.top_models[model_key]["name"]
            print(f"\n✅ 模型已切换：")
            print(f"   从: {old_model}")
            print(f"   到: {self.current_model}")
            print(f"   {self.top_models[model_key]['description']}")
            return True
        else:
            print(f"\n❌ 无效的模型编号: {model_key}")
            print("请输入 'models' 查看可用模型")
            return False
    
    def get_current_model_info(self):
        """
        获取当前模型信息
        """
        for key, model_info in self.top_models.items():
            if model_info["name"] == self.current_model:
                return f"当前模型: [{key}] {model_info['description']}"
        return f"当前模型: {self.current_model}"
    
    def chat(self, message, model=None, temperature=0.7, max_tokens=None):
        """
        发送消息到SiliconFlow API
        
        Args:
            message (str): 用户消息
            model (str): 使用的模型，如果为None则使用当前选择的模型
            temperature (float): 温度参数，控制回复的随机性
            max_tokens (int): 最大token数量
        
        Returns:
            str: AI的回复
        """
        # 如果没有指定模型，使用当前选择的模型
        if model is None:
            model = self.current_model
            
        data = {
            "model": model,
            "messages": [
                {
                    "role": "user",
                    "content": message
                }
            ],
            "temperature": temperature
        }
        
        # DeepSeek-R1模型使用标准参数（特殊参数可能不被API支持）
        # if "DeepSeek-R1" in model:
        #     data["enable_thinking"] = True
        #     data["thinking_budget"] = 30000
        
        if max_tokens:
            data["max_tokens"] = max_tokens
        
        try:
            response = requests.post(self.base_url, headers=self.headers, json=data)
            response.raise_for_status()
            
            result = response.json()
            return result["choices"][0]["message"]["content"]
            
        except requests.exceptions.RequestException as e:
            return f"请求错误: {e}"
        except KeyError as e:
            return f"响应格式错误: {e}"
        except Exception as e:
            return f"未知错误: {e}"
    
    def chat_stream(self, message, model=None, temperature=0.7):
        """
        流式对话（如果API支持）
        
        Args:
            message (str): 用户消息
            model (str): 使用的模型，如果为None则使用当前选择的模型
            temperature (float): 温度参数
        
        Yields:
            str: 流式返回的文本片段
        """
        # 如果没有指定模型，使用当前选择的模型
        if model is None:
            model = self.current_model
            
        data = {
            "model": model,
            "messages": [
                {
                    "role": "user",
                    "content": message
                }
            ],
            "temperature": temperature,
            "stream": True
        }
        
        # DeepSeek-R1模型使用标准参数（特殊参数可能不被API支持）
        # if "DeepSeek-R1" in model:
        #     data["enable_thinking"] = True
        #     data["thinking_budget"] = 30000
        
        try:
            response = requests.post(self.base_url, headers=self.headers, json=data, stream=True)
            response.raise_for_status()
            
            for line in response.iter_lines():
                if line:
                    line = line.decode('utf-8')
                    if line.startswith('data: '):
                        data_str = line[6:]
                        if data_str.strip() == '[DONE]':
                            break
                        try:
                            data_json = json.loads(data_str)
                            if 'choices' in data_json and len(data_json['choices']) > 0:
                                delta = data_json['choices'][0].get('delta', {})
                                content = delta.get('content', '')
                                if content:
                                    yield content
                        except json.JSONDecodeError:
                            continue
                            
        except Exception as e:
            yield f"流式请求错误: {e}"

def main():
    # 使用提供的API密钥
    api_key = "sk-qcxlwgdycvwptcaipxbiomxxfdsalmtiwvktcravdcnfauit"
    
    # 创建聊天实例
    chat = SiliconFlowChat(api_key)
    
    print("🚀 SiliconFlow AI 对话助手 - 顶级大模型版")
    print("=" * 60)
    print(chat.get_current_model_info())
    print("\n💡 可用命令:")
    print("  • 'models' - 查看所有顶级模型")
    print("  • 'model [数字]' - 切换模型 (如: model 1)")
    print("  • 'model' - 查看当前模型")
    print("  • 'stream' - 切换流式/普通模式")
    print("  • 'quit' 或 'exit' - 退出程序")
    print("=" * 60)
    
    stream_mode = False
    
    while True:
        try:
            user_input = input("\n你: ").strip()
            
            if user_input.lower() in ['quit', 'exit', '退出']:
                print("\n👋 再见！感谢使用 SiliconFlow AI 助手")
                break
            
            # 模型相关命令
            if user_input.lower() == 'models':
                chat.show_models()
                continue
            
            if user_input.lower().startswith('model'):
                parts = user_input.split()
                if len(parts) == 1:
                    # 只输入 'model'，显示当前模型
                    print(f"\n{chat.get_current_model_info()}")
                elif len(parts) == 2:
                    # 输入 'model [数字]'，切换模型
                    model_key = parts[1]
                    chat.switch_model(model_key)
                else:
                    print("\n❌ 命令格式错误，请使用: model [数字]")
                continue
            
            if user_input.lower() == 'stream':
                stream_mode = not stream_mode
                mode_text = "流式" if stream_mode else "普通"
                print(f"\n🔄 已切换到{mode_text}模式")
                continue
            
            if not user_input:
                continue
            
            # 显示当前使用的模型（简化版）
            model_name = chat.current_model.split('/')[-1] if '/' in chat.current_model else chat.current_model
            print(f"\n🤖 {model_name}: ", end="", flush=True)
            
            if stream_mode:
                # 流式输出
                for chunk in chat.chat_stream(user_input):
                    print(chunk, end="", flush=True)
                print()  # 换行
            else:
                # 普通输出
                response = chat.chat(user_input)
                print(response)
                
        except KeyboardInterrupt:
            print("\n\n⚠️ 程序被用户中断")
            break
        except Exception as e:
            print(f"\n❌ 发生错误: {e}")
            print("💡 提示: 检查网络连接或API密钥是否有效")

if __name__ == "__main__":
    main()