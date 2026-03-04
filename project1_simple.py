#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
项目一：智能研究助手（简化版 - 无需 openai 库）
核心技能：工作流 (Workflows)
适用：Python 3.6+
"""

import os
import json
import urllib.request
import urllib.error

# ============ 配置 ============
# 推荐使用 DeepSeek（便宜且兼容性好）
API_KEY = os.getenv("OPENAI_API_KEY", "")
API_URL = "https://api.deepseek.com/chat/completions"  # 或 https://api.openai.com/v1/chat/completions

if not API_KEY:
    print("⚠️  未设置 API Key！")
    print("\n获取方法（任选其一）：")
    print("  1. DeepSeek: https://platform.deepseek.com/ (推荐，便宜)")
    print("  2. OpenAI: https://platform.openai.com/api-keys")
    print("  3. Moonshot: https://platform.moonshot.cn/")
    print("\n设置方法：")
    print("  export OPENAI_API_KEY='sk-xxxxxxxx'")
    print("\n或者在代码第 19 行直接填写：API_KEY = 'sk-xxxxxxxx'")
    exit(1)

# ============ 调用 API 的函数 ============
def call_llm(prompt: str, model: str = "deepseek-chat") -> str:
    """调用 LLM API"""
    
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {API_KEY}"
    }
    
    data = {
        "model": model,
        "messages": [
            {"role": "system", "content": "你是一个有帮助的助手。"},
            {"role": "user", "content": prompt}
        ],
        "temperature": 0.7
    }
    
    try:
        req = urllib.request.Request(
            API_URL,
            data=json.dumps(data).encode("utf-8"),
            headers=headers,
            method="POST"
        )
        
        with urllib.request.urlopen(req, timeout=30) as response:
            result = json.loads(response.read().decode("utf-8"))
            return result["choices"][0]["message"]["content"]
    
    except urllib.error.HTTPError as e:
        error_body = e.read().decode("utf-8") if e.fp else ""
        return f"[API 错误 {e.code}]: {error_body}"
    except Exception as e:
        return f"[错误]: {str(e)}"

# ============ 工作流定义 ============
def research_topic(topic: str) -> str:
    """
    智能研究助手 - 三步工作流
    """
    
    print("📋 Step 1/3: 生成搜索关键词...")
    prompt1 = f"""
用户想研究：{topic}
请生成 3-5 个精准的搜索关键词，用逗号分隔。
只返回关键词，不要其他内容。
"""
    keywords = call_llm(prompt1)
    print(f"✅ 关键词：{keywords}\n")
    
    print("📋 Step 2/3: 整理信息框架...")
    # 构建信息框架
    search_results = f"""
关于"{topic}"的研究资料：

【背景】{topic}是当前重要的研究领域

【核心概念】
- 基本定义和原理
- 关键技术方法
- 主要参与者

【最新发展】
- 近期突破
- 行业趋势
- 未来方向

【应用场景】
- 实际案例
- 商业价值

【挑战】
- 技术难点
- 伦理/监管问题
"""
    print("✅ 信息框架完成\n")
    
    print("📋 Step 3/3: 生成研究报告...")
    prompt3 = f"""
基于以下框架，写一份关于"{topic}"的研究摘要。

关键词：{keywords}

框架：
{search_results}

要求：
1. 结构：背景、核心要点、应用、挑战、结论
2. 300-500 字
3. 使用 Markdown 格式
4. 语言简洁清晰

直接输出报告内容：
"""
    report = call_llm(prompt3)
    print("✅ 报告生成完成\n")
    
    return report

# ============ 主程序 ============
def main():
    print("="*60)
    print("🤖 智能研究助手 v1.0 (简化版)")
    print("   核心技能：工作流 (Workflows)")
    print("="*60)
    print()
    print("💡 使用说明：")
    print("   - 输入任何你想研究的主题")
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
