#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
SiliconFlow API 使用示例
"""

from siliconflow_chat import SiliconFlowChat

def main():
    # 使用你的API密钥
    api_key = "sk-qcxlwgdycvwptcaipxbiomxxfdsalmtiwvktcravdcnfauit"
    
    # 创建聊天实例
    chat = SiliconFlowChat(api_key)
    
    print("🚀 SiliconFlow 顶级大模型使用示例")
    print("=" * 60)
    
    # 示例1: 显示所有可用模型
    print("\n=== 示例1: 查看所有顶级模型 ===")
    chat.show_models()
    
    # 示例2: 使用默认模型对话
    print("\n=== 示例2: 使用默认模型 (QwQ-32B) ===")
    print(f"当前模型: {chat.get_current_model_info()}")
    question = "What opportunities and challenges will the Chinese large model industry face in 2025?"
    response = chat.chat(question)
    print(f"问题: {question}")
    print(f"回答: {response[:200]}..." if len(response) > 200 else f"回答: {response}")
    print()
    
    # 示例3: 切换到最强推理模型 DeepSeek-R1
    print("\n=== 示例3: 切换到最强推理模型 DeepSeek-R1 ===")
    chat.switch_model("1")  # DeepSeek-R1
    question_math = "请解决这个数学问题：如果一个正方形的对角线长度是10√2，那么这个正方形的面积是多少？"
    response_math = chat.chat(question_math)
    print(f"问题: {question_math}")
    print(f"回答: {response_math[:300]}..." if len(response_math) > 300 else f"回答: {response_math}")
    print()
    
    # 示例4: 切换到代码专家模型
    print("\n=== 示例4: 切换到代码专家模型 Qwen2.5-Coder ===")
    chat.switch_model("8")  # Qwen2.5-Coder-32B
    question_code = "请用Python写一个快速排序算法，并添加详细注释"
    response_code = chat.chat(question_code)
    print(f"问题: {question_code}")
    print(f"回答: {response_code[:400]}..." if len(response_code) > 400 else f"回答: {response_code}")
    print()
    
    # 示例5: 切换到综合能力最强的模型
    print("\n=== 示例5: 切换到综合能力最强模型 DeepSeek-V3 ===")
    chat.switch_model("2")  # DeepSeek-V3
    question_creative = "写一首关于人工智能未来的诗，要有科技感和哲学思考"
    response_creative = chat.chat(question_creative, temperature=0.8)
    print(f"问题: {question_creative}")
    print(f"回答: {response_creative}")
    print()
    
    # 示例6: 流式输出演示
    print("\n=== 示例6: 流式输出演示 ===")
    question_stream = "请详细解释什么是大语言模型，以及它们是如何工作的"
    print(f"问题: {question_stream}")
    print("流式回答: ", end="", flush=True)
    char_count = 0
    for chunk in chat.chat_stream(question_stream):
        print(chunk, end="", flush=True)
        char_count += len(chunk)
        if char_count > 300:  # 限制输出长度用于演示
            print("\n[为了演示效果，输出已截断...]")
            break
    print("\n")
    
    # 示例7: 模型性能对比
    print("\n=== 示例7: 不同模型性能对比 ===")
    test_question = "请用一句话总结人工智能的核心价值"
    
    models_to_test = ["3", "4", "6"]  # QwQ-32B, GLM-Z1-32B, Qwen3-14B
    for model_key in models_to_test:
        chat.switch_model(model_key)
        model_name = chat.current_model.split('/')[-1]
        response = chat.chat(test_question, temperature=0.3)
        print(f"\n{model_name}: {response}")
    
    print("\n" + "=" * 60)
    print("🎉 示例演示完成！")
    print("💡 提示: 运行 python siliconflow_chat.py 开始交互式对话")
    print("=" * 60)

if __name__ == "__main__":
    main()