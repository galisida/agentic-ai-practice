#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
项目一：智能研究助手
核心技能：工作流 (Workflows)
"""

import os

# 检查是否有 OpenAI 库
try:
    from openai import OpenAI
except ImportError:
    print("❌ 缺少 openai 库，请先安装：pip install openai")
    exit(1)

# ============ 配置 ============
# 方法 1: 直接在这里填写 API Key
# API_KEY = "sk-xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"

# 方法 2: 从环境变量读取（推荐）
API_KEY = os.getenv("OPENAI_API_KEY", "")

if not API_KEY:
    print("⚠️  未设置 API Key，请使用以下方法之一：")
    print("   方法 1: 在代码中直接填写 API_KEY = '你的 key'")
    print("   方法 2: 运行 export OPENAI_API_KEY='你的 key'")
    print("\n支持的 API 提供商：")
    print("   - OpenAI: https://platform.openai.com/api-keys")
    print("   - DeepSeek: https://platform.deepseek.com/")
    print("   - Moonshot (Kimi): https://platform.moonshot.cn/")
    print("   - 通义千问：https://dashscope.console.aliyun.com/")
    exit(1)

# 初始化客户端（以 OpenAI 为例，其他提供商改 base_url）
client = OpenAI(api_key=API_KEY)
# 如果用其他提供商，取消下面这行的注释并修改：
# client = OpenAI(api_key=API_KEY, base_url="https://api.deepseek.com")

# ============ 工作流定义 ============
def research_topic(topic: str) -> str:
    """
    智能研究助手 - 三步工作流
    
    流程：
    1. 生成搜索关键词
    2. 模拟搜索结果（可替换为真实 API）
    3. 生成研究报告
    """
    
    print("📋 Step 1/3: 生成搜索关键词...")
    prompt1 = f"""
用户想研究：{topic}
请生成 3-5 个精准的搜索关键词，用逗号分隔。
只返回关键词，不要其他内容。
"""
    try:
        response1 = client.chat.completions.create(
            model="gpt-3.5-turbo",  # 或 gpt-4o-mini / deepseek-chat 等
            messages=[{"role": "user", "content": prompt1}],
            temperature=0.7
        )
        keywords = response1.choices[0].message.content.strip()
        print(f"✅ 关键词：{keywords}\n")
    except Exception as e:
        print(f"⚠️  Step 1 失败：{e}\n")
        keywords = "通用搜索"
    
    print("📋 Step 2/3: 搜集信息...")
    # 这里是模拟搜索结果
    # 实际项目中可以调用：Tavily API / Serper API / 百度搜索 API 等
    search_results = f"""
关于"{topic}"的研究资料汇总：

【背景介绍】
{topic}是一个重要的研究领域，涉及多个学科和行业。

【核心概念】
- 基本概念和定义
- 关键技术和方法
- 主要参与者/公司/机构

【最新发展】
- 近期突破性进展
- 行业趋势和动态
- 未来发展方向

【应用场景】
- 实际落地案例
- 商业价值
- 社会影响

【挑战与争议】
- 技术难点
- 伦理问题
- 监管政策
"""
    print("✅ 信息搜集完成\n")
    
    print("📋 Step 3/3: 生成研究报告...")
    prompt3 = f"""
基于以下研究资料，写一份简洁清晰的研究摘要。

研究主题：{topic}
搜索关键词：{keywords}

研究资料：
{search_results}

要求：
1. 结构清晰，包含：背景、核心要点、应用、挑战、结论
2. 语言简洁，300-500 字
3. 使用 Markdown 格式，适当使用粗体和列表
4. 标注关键信息

输出格式：
## 📊 研究摘要：{topic}

### 背景
...

### 核心要点
- ...

### 应用场景
- ...

### 挑战
- ...

### 结论
...
"""
    try:
        response3 = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": prompt3}],
            temperature=0.7
        )
        report = response3.choices[0].message.content.strip()
        print("✅ 报告生成完成\n")
    except Exception as e:
        report = f"⚠️  报告生成失败：{e}"
    
    return report

# ============ 主程序 ============
def main():
    print("="*60)
    print("🤖 智能研究助手 v1.0")
    print("   核心技能：工作流 (Workflows)")
    print("="*60)
    print()
    print("💡 使用说明：")
    print("   - 输入任何你想研究的主题")
    print("   - Agent 会自动生成研究报告")
    print("   - 输入 'quit' 退出")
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
            
        except KeyboardInterrupt:
            print("\n\n👋 程序中断，再见！")
            break
        except Exception as e:
            print(f"\n❌ 发生错误：{e}\n")

if __name__ == "__main__":
    main()
