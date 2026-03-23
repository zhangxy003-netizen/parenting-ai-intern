# 亲子教育 AI 实时对话系统

> 垂北能化（北京）咨询有限公司 · AI技术开发实习  
> 实习生：张鑫岩 | 岗位：AI技术开发 | 实习周期：2026.03.19 – 2026.06.30

---

## 项目简介

基于火山引擎 RTC + Function Calling 架构，在现有口语陪练系统基础上扩展亲子教育实时对话场景。分**家长端**和**孩子端**两套对话逻辑，提供有温度的 AI 陪伴式亲子教育体验。

- 家长端：情绪引导技巧、场景化沟通训练、行为反馈分析
- 孩子端：趣味故事互动、成就感驱动、安全感建立

---

## 仓库结构

```
parenting-ai-intern/
├── README.md
├── docs/
│   ├── 需求分析.md
│   ├── system_design.md
│   ├── prompt_drafts.md
│   └── ui_wireframe.md
├── data/
│   └── scenes.json
└── src/
    ├── parenting_session_state.py
    └── parenting_function_calling.py
```

---

## 进度周报

### 第一周（3月21日 - 3月23日）｜累计 8 小时

| 日期 | 工作内容 | 输出物 | 状态 |
|------|---------|--------|------|
| 3/21 | 阅读现有口语陪练代码架构，梳理 FC 工具链与 VoiceSessionState 状态流转；亲子教育需求调研与双端差异拆解 | docs/需求分析.md | ✅ |
| 3/22 | 设计双端 Function Calling 工具 schema（4个新工具）；撰写家长端/孩子端 System Prompt 草稿；输出 UI 低保真草图说明 | docs/ 三份文档 | ✅ |
| 3/23 | 新建 ParentingSessionState dataclass；搭建 parenting_function_calling.py 骨架；整理5个场景录入 JSON 场景库 | src/*.py, data/scenes.json | ✅ |

---

## 技术栈

- 语言：Python 3.10+
- AI 接入：火山引擎方舟 / RTC S2S
- 架构参考：oral_function_calling.py + volc_rtc_ai.py
