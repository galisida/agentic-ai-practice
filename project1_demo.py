#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
项目一：智能研究助手（演示版 - 直接运行看效果）
"""

import time
import random

def mock_llm_response(topic: str, step: int) -> str:
    """模拟 LLM 回复"""
    
    if step == 1:  # 关键词
        all_keywords = {
            "人工智能": "机器学习，深度学习，大语言模型，神经网络，自然语言处理",
            "区块链": "分布式账本，加密货币，智能合约，DeFi, Web3",
            "量子计算": "量子比特，量子纠缠，量子优越性，量子算法",
            "气候变化": "碳中和，温室气体，可再生能源，碳达峰",
            "大模型": "Transformer, GPT, 预训练，微调，提示工程"
        }
        return all_keywords.get(topic, "相关技术，核心概念，行业应用，发展趋势，挑战")
    
    else:  # 报告
        reports = {
            "人工智能": """
## 📊 研究摘要：人工智能

### 背景
人工智能（AI）是模拟人类智能的技术科学，2023 年后因大语言模型爆发式发展。

### 核心要点
- **机器学习**：从数据中学习规律
- **深度学习**：神经网络处理复杂任务
- **大语言模型**：GPT 系列，理解生成自然语言
- **关键公司**：OpenAI, Google, Anthropic, Meta

### 应用场景
- 🏥 医疗诊断、药物研发
- 💰 金融风控、量化交易
- 📚 个性化教育、智能辅导
- 🎨 内容创作、图像生成

### 挑战
- ⚠️ 数据隐私和安全
- ⚠️ 算法偏见
- ⚠️ 就业市场冲击
- ⚠️ AGI 风险

### 结论
AI 正在重塑世界，建议拥抱技术同时重视伦理治理。
""",
            "区块链": """
## 📊 研究摘要：区块链

### 背景
区块链是分布式账本技术，2008 年比特币白皮书发布，2015 年以太坊引入智能合约。

### 核心要点
- **去中心化**：无单一控制点
- **不可篡改**：密码学保证
- **智能合约**：自动执行程序
- **共识机制**：PoW, PoS, DPoS

### 应用场景
- 💰 加密货币交易
- 📦 供应链溯源
- 🏛️ 数字身份
- 🗳️ 去中心化投票

### 挑战
- ⚠️ 能源消耗
- ⚠️ 监管不确定
- ⚠️ 可扩展性差
- ⚠️ 用户门槛高

### 结论
区块链有颠覆潜力，但需解决性能和监管问题。
"""
        }
        
        if topic in reports:
            return reports[topic]
        
        return f"""
## 📊 研究摘要：{topic}

### 背景
{topic}是当前重要的研究领域，涉及多个学科和行业。

### 核心要点
- 基本概念和定义
- 关键技术方法
- 主要参与者和机构
- 最新发展动态

### 应用场景
- 实际落地案例
- 商业价值
- 社会影响

### 挑战
- ⚠️ 技术难点
- ⚠️ 伦理/监管问题
- ⚠️ 资源限制

### 结论
该领域前景广阔，建议持续关注并评估应用可能。
"""

def research_topic(topic: str) -> str:
    """三步工作流"""
    
    print("📋 Step 1/3: 生成搜索关键词...")
    time.sleep(0.8)
    keywords = mock_llm_response(topic, 1)
    print(f"✅ {keywords}\n")
    
    print("📋 Step 2/3: 搜集整理信息...")
    time.sleep(0.8)
    print("✅ 完成\n")
    
    print("📋 Step 3/3: 生成研究报告...")
    time.sleep(1)
    report = mock_llm_response(topic, 2)
    print("✅ 完成\n")
    
    return report

# ============ 主程序 ============
print()
print("="*60)
print("🤖 智能研究助手 v1.0 - 工作流演示")
print("="*60)
print()

# 演示主题
topics = ["人工智能", "区块链", "大模型"]

for topic in topics:
    print(f"\n{'='*60}")
    print(f"📝 研究主题：{topic}")
    print("="*60)
    print()
    
    report = research_topic(topic)
    print(report)
    
    if topic != topics[-1]:
        print("\n按 Enter 继续下一个主题...")
        # input()  # 自动演示，跳过等待

print()
print("="*60)
print("✅ 演示完成！")
print("="*60)
print()
print("📚 你学到了什么？")
print("   1. 工作流 = 把任务拆分成多个步骤")
print("   2. 每一步可以调用 LLM API")
print("   3. 步骤之间可以传递信息")
print()
print("🚀 下一步：")
print("   1. 获取免费 API Key 运行真实版本")
print("   2. 修改代码添加你的功能")
print("   3. 继续做项目二（工具调用）")
print()
