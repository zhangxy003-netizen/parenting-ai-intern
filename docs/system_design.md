# 系统设计文档 · Function Calling 工具 Schema

> 作者：张鑫岩 | 日期：2026-03-22

---

## 设计原则

参照现有 ORAL_TOOLS 定义规范，保持与 ORAL_FUNCTION_MAP 路由方式完全兼容。
新增 PARENTING_TOOLS 列表，注册到同级的 PARENTING_FUNCTION_MAP 路由字典。

---

## 家长端工具

### 1. get_parenting_scenario
检索亲子冲突场景化对话脚本。

```json
{
  "type": "function",
  "function": {
    "name": "get_parenting_scenario",
    "description": "根据当前对话中识别到的亲子冲突场景，检索对应的引导脚本。返回误区话术、推荐替换语和引导问题。",
    "parameters": {
      "type": "object",
      "properties": {
        "scenario_type": {
          "type": "string",
          "description": "场景类型，可选值：homework_delay（作业拖延）、emotion_breakdown（情绪崩溃）、phone_conflict（手机争夺）、bedtime_resistance（睡前抗拒）、sibling_conflict（兄弟姐妹矛盾）"
        },
        "child_age": {
          "type": "integer",
          "description": "孩子年龄，用于匹配合适的语言风格脚本"
        }
      },
      "required": ["scenario_type"]
    }
  }
}
```

### 2. record_child_emotion
记录孩子情绪状态，触发家长端引导语。

```json
{
  "type": "function",
  "function": {
    "name": "record_child_emotion",
    "description": "记录孩子的情绪状态到会话日志，并返回针对该情绪的家长引导建议。",
    "parameters": {
      "type": "object",
      "properties": {
        "emotion": {
          "type": "string",
          "description": "情绪类型：angry（愤怒）、sad（悲伤）、anxious（焦虑）、excited（兴奋）、resistant（抗拒）"
        },
        "intensity": {
          "type": "integer",
          "description": "情绪强度 1-5，5为最强烈"
        }
      },
      "required": ["emotion"]
    }
  }
}
```

---

## 孩子端工具

### 3. start_story_session
开启亲子故事互动会话，类比 get_new_words 逻辑。

```json
{
  "type": "function",
  "function": {
    "name": "start_story_session",
    "description": "开始一个亲子互动故事会话。根据孩子年龄和兴趣选择故事，返回第一个互动节点。",
    "parameters": {
      "type": "object",
      "properties": {
        "child_age": {
          "type": "integer",
          "description": "孩子年龄，影响故事复杂度和语言风格"
        },
        "topic": {
          "type": "string",
          "description": "故事主题（可选）：friendship（友谊）、courage（勇气）、sharing（分享）、emotion（情绪管理）"
        }
      },
      "required": ["child_age"]
    }
  }
}
```

### 4. next_story_step
推进故事到下一个互动节点，类比 next_word 逻辑。

```json
{
  "type": "function",
  "function": {
    "name": "next_story_step",
    "description": "【必须调用】当孩子完成当前故事互动节点后，推进到下一步。不调用则故事无法推进。",
    "parameters": {
      "type": "object",
      "properties": {
        "choice": {
          "type": "string",
          "description": "孩子的选择或回答内容（用于分支故事）"
        }
      },
      "required": []
    }
  }
}
```

---

## ParentingSessionState 扩展字段设计

在 VoiceSessionState 基础上，新增以下字段：

```python
# 亲子教育模式新增字段
child_age: int = 0                          # 孩子年龄（影响语气和内容）
current_scenario_id: str = ""               # 当前教育场景ID
emotion_log: List[Dict] = field(default_factory=list)  # 孩子情绪记录列表
story_steps: List[Dict] = field(default_factory=list)  # 故事节点列表
current_step_index: int = 0                 # 故事推进进度（类比 current_word_index）
story_mode: str = ""                        # 故事模式：interactive / listening
```
