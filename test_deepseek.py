#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
DeepSeek-R1 模型测试脚本
测试修复后的API调用是否正常工作
"""

from siliconflow_chat import SiliconFlowChat

def test_deepseek_r1():
    """测试DeepSeek-R1模型"""
    # 使用API密钥
    api_key = "sk-qcxlwgdycvwptcaipxbiomxxfdsalmtiwvktcravdcnfauit"
    
    # 创建聊天实例
    chat = SiliconFlowChat(api_key)
    
    print("🧪 DeepSeek-R1 模型测试")
    print("=" * 50)
    
    # 切换到DeepSeek-R1模型
    print("\n1. 切换到DeepSeek-R1模型...")
    success = chat.switch_model("1")
    
    if not success:
        print("❌ 模型切换失败")
        return
    
    # 测试简单问题
    print("\n2. 测试简单问题...")
    test_question = "你是谁？"
    print(f"问题: {test_question}")
    
    try:
        response = chat.chat(test_question)
        print(f"回答: {response}")
        
        if "请求错误" in response or "400" in response:
            print("❌ API调用仍然失败")
            return False
        else:
            print("✅ API调用成功！")
            
    except Exception as e:
        print(f"❌ 异常: {e}")
        return False
    
    # 测试数学问题（DeepSeek-R1的强项）
    print("\n3. 测试数学推理问题...")
    math_question = "如果一个正方形的对角线长度是10√2，那么这个正方形的面积是多少？请详细说明计算过程。"
    print(f"问题: {math_question}")
    
    try:
        response = chat.chat(math_question)
        print(f"回答: {response[:300]}..." if len(response) > 300 else f"回答: {response}")
        print("✅ 数学推理测试完成！")
        
    except Exception as e:
        print(f"❌ 数学推理测试异常: {e}")
    
    print("\n" + "=" * 50)
    print("🎉 DeepSeek-R1 测试完成！")
    return True

if __name__ == "__main__":
    test_deepseek_r1()