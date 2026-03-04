# 🤖 Agentic AI 实战项目

Andrew Ng《Agentic AI》课程的动手实践项目，从零开始构建智能 Agent 系统。

## 📚 课程核心

Agentic AI = 让 AI 从"回答问题"变成"完成任务"

四大核心支柱：
1. **工作流 (Workflows)** - 拆解任务成步骤
2. **工具使用 (Tool Use)** - 调用外部 API 和工具
3. **反思机制 (Reflection)** - 自我检查和改进
4. **多智能体 (Multi-Agent)** - 多个 Agent 协作

## 🚀 项目列表

| 项目 | 文件 | 核心技能 | 状态 |
|------|------|----------|------|
| 项目一：智能研究助手 | `project1_simple.py` | 工作流 | ✅ |
| 项目二：工具调用 Agent | `project2_tool_use.py` | 工具调用 | 🔄 |
| 项目三：反思机制 | `project3_reflection.py` | 自我改进 | ⏳ |
| 项目四：多 Agent 工厂 | `project4_multi_agent.py` | 协作系统 | ⏳ |

## 🛠️ 快速开始

### 1. 环境要求
- Python 3.6+
- API Key（DeepSeek / OpenAI / Moonshot）

### 2. 获取 API Key

**推荐 DeepSeek**（便宜，新用户有额度）：
1. 访问 https://platform.deepseek.com/
2. 注册账号
3. 创建 API Key
4. 充值（最少 10 元）

### 3. 运行项目一

```bash
# 设置 API Key
export OPENAI_API_KEY='sk-your-api-key'

# 运行
python3 project1_simple.py
```

### 4. 输入研究主题

```
📝 请输入研究主题：人工智能
🔍 开始研究...

Step 1/3: 生成搜索关键词...
Step 2/3: 搜集整理信息...
Step 3/3: 生成研究报告...

✅ 完成！
```

## 📁 文件说明

```
agentic_ai_practice/
├── README.md                 # 本说明文档
├── project1_simple.py        # 项目一：真实 API 版 ⭐推荐
├── project1_demo.py          # 项目一：演示版（无需 API）
├── project1_mock.py          # 项目一：模拟交互版
└── project1_research_agent.py # 项目一：完整版（需 openai 库）
```

## 💡 学习路线

```
Week 1: 工作流 (Workflows)
  └─ 项目一：智能研究助手 ✅

Week 2: 工具调用 (Tool Use)
  └─ 项目二：让 Agent 调用搜索/计算等工具

Week 3: 反思机制 (Reflection)
  └─ 项目三：自我检查和改进输出

Week 4: 多智能体 (Multi-Agent)
  └─ 项目四：多个 Agent 协作完成任务
```

## 🔑 API 配置

支持以下 API 提供商：

| 提供商 | API URL | 价格 | 推荐度 |
|--------|---------|------|--------|
| DeepSeek | https://api.deepseek.com | 便宜 | ⭐⭐⭐⭐⭐ |
| Moonshot | https://api.moonshot.cn | 中等 | ⭐⭐⭐⭐ |
| OpenAI | https://api.openai.com | 较贵 | ⭐⭐⭐ |
| 通义千问 | https://dashscope.aliyuncs.com | 便宜 | ⭐⭐⭐⭐ |

修改代码中的 `API_URL` 即可切换提供商。

## 📝 示例输出

```
📊 研究报告：人工智能

### 背景
人工智能（AI）是模拟人类智能的技术科学...

### 核心要点
- 机器学习：从数据中学习规律
- 深度学习：神经网络处理复杂任务
- 大语言模型：GPT 系列...

### 应用场景
- 医疗诊断、药物研发
- 金融风控、量化交易
- 个性化教育...

### 挑战
- 数据隐私和安全
- 算法偏见
- 就业市场冲击

### 结论
AI 正在重塑世界...
```

## 🎯 下一步

1. **运行项目一** - 熟悉工作流概念
2. **修改代码** - 添加你的功能
3. **继续项目二** - 学习工具调用
4. **部署上线** - 做成 Web 应用

## 📖 参考资源

- [DeepLearning.AI Agentic AI 课程](https://learn.deeplearning.ai/courses/agentic-ai)
- [DeepSeek API 文档](https://platform.deepseek.com/docs)
- [LangChain 文档](https://python.langchain.com/)

## 💬 问题反馈

遇到问题？欢迎提 Issue 或讨论！

---

**Happy Coding! 🚀**
