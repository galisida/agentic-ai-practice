#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
项目一：智能研究助手（模拟模式 - 无需 API Key）
核心技能：工作流 (Workflows)
适用：任何人，直接运行！
"""

import time
import random

# ============ 模拟 LLM 回复 ============
def mock_llm_response(prompt: str) -> str:
    """
    模拟 LLM API 返回
    实际项目中会替换成真实的 API 调用
    """
    
    # 根据提示词内容返回预设的模拟回复
    if "关键词" in prompt or "搜索" in prompt:
        responses = [
            "人工智能，机器学习，深度学习，神经网络，自然语言处理",
            "大语言模型，GPT, Transformer, 生成式 AI, AGI",
            "区块链，比特币，加密货币，DeFi, Web3",
            "量子计算，量子比特，量子纠缠，量子优越性",
            "气候变化，碳中和，可再生能源，太阳能，风能"
        ]
        return random.choice(responses)
    
    elif "研究" in prompt or "报告" in prompt or "摘要" in prompt:
        # 提取主题
        if "人工智能" in prompt or "AI" in prompt:
            return """
## 📊 研究摘要：人工智能

### 背景
人工智能（AI）是模拟人类智能的技术科学，近年来因深度学习和大语言模型的突破而快速发展。

### 核心要点
- **机器学习**：让计算机从数据中学习规律
- **深度学习**：使用神经网络处理复杂任务
- **大语言模型**：如 GPT 系列，能理解和生成自然语言
- **应用场景**：医疗、金融、教育、娱乐等

### 应用场景
- 🏥 医疗诊断辅助
- 💰 金融风控和量化交易
- 📚 个性化教育
- 🎮 游戏 NPC 和内容生成

### 挑战
- ⚠️ 数据隐私和安全
- ⚠️ 算法偏见和公平性
- ⚠️ 就业市场影响
- ⚠️ 伦理和监管框架缺失

### 结论
AI 正在重塑各行各业，建议在拥抱技术的同时，重视伦理治理和人才培养。
"""
        elif "区块链" in prompt:
            return """
## 📊 研究摘要：区块链

### 背景
区块链是分布式账本技术，以去中心化、不可篡改著称，是加密货币的底层技术。

### 核心要点
- **分布式账本**：数据存储在多个节点
- **共识机制**：PoW、PoS 等确保一致性
- **智能合约**：自动执行的程序化合约
- **DeFi**：去中心化金融服务

### 应用场景
- 💰 加密货币交易
- 📦 供应链溯源
- 🏛️ 数字身份认证
- 🗳️ 投票系统

### 挑战
- ⚠️ 能源消耗（PoW）
- ⚠️ 监管不确定性
- ⚠️ 技术门槛高
- ⚠️ 可扩展性问题

### 结论
区块链有颠覆性潜力，但需解决性能和监管问题才能大规模应用。
"""
        else:
            return f"""
## 📊 研究摘要

### 背景
这是一个重要的研究领域，涉及多个学科和行业应用。

### 核心要点
- 基本概念和原理
- 关键技术方法
- 主要参与者/机构
- 最新发展动态

### 应用场景
- 实际落地案例 1
- 实际落地案例 2
- 商业价值和社会影响

### 挑战
- ⚠️ 技术难点待突破
- ⚠️ 伦理和监管问题
- ⚠️ 成本和资源限制

### 结论
该领域有广阔前景，建议持续关注最新进展并评估应用可能性。
"""
    
    return "好的，我明白了。"

# ============ 工作流定义 ============
def research_topic(topic: str) -> str:
    """
    智能研究助手 - 三步工作流（模拟版）
    """
    
    print("📋 Step 1/3: 生成搜索关键词...")
    time.sleep(1)  # 模拟 API 延迟
    prompt1 = f"用户想研究：{topic}，请生成搜索关键词"
    keywords = mock_llm_response(prompt1)
    print(f"✅ 关键词：{keywords}\n")
    
    print("📋 Step 2/3: 搜集信息...")
    time.sleep(1)
    print("✅ 信息搜集完成\n")
    
    print("📋 Step 3/3: 生成研究报告...")
    time.sleep(1.5)
    prompt3 = f"研究主题：{topic}"
    report = mock_llm_response(prompt3)
    print("✅ 报告生成完成\n")
    
    return report

# ============ 主程序 ============
def main():
    print()
    print("="*60)
    print("🤖 智能研究助手 v1.0 (模拟模式)")
    print("   核心技能：工作流 (Workflows)")
    print("="*60)
    print()
    print("💡 说明：")
    print("   - 这是模拟版本，无需 API Key")
    print("   - 用于理解工作流概念和代码结构")
    print("   - 输入任何主题，Agent 会生成研究报告")
    print("   - 输入 'quit' 退出")
    print()
    print("🎯 试试这些主题：")
    print("   - 人工智能")
    print("   - 区块链")
    print("   - 量子计算")
    print("   - 气候变化")
    print()
    
    while True:
        try:
            topic = input("📝 请输入研究主题：").strip()
            
            if topic.lower() in ["quit", "exit", "q"]:
                print("\n👋 再见！")
                break
            
            if not topic:
                print("⚠️  主题不能为空\n")
                continue
            
            print("\n🔍 开始研究...\n")
            print("-"*60)
            
            report = research_topic(topic)
            
            print("-"*60)
            print("\n" + report)
            print("\n" + "="*60)
            print("✅ 完成！\n")
            
            print("💡 下一步：")
            print("   1. 理解代码中的工作流设计")
            print("   2. 获取 API Key 运行真实版本")
            print("   3. 修改代码添加你的功能")
            print()
            
        except KeyboardInterrupt:
            print("\n\n👋 程序中断，再见！")
            break
        except Exception as e:
            print(f"\n❌ 发生错误：{e}\n")

if __name__ == "__main__":
    main()
