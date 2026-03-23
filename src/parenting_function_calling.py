"""
亲子教育 AI 实时对话系统 - Function Calling 工具集
参照现有 oral_function_calling.py 结构实现

作者：张鑫岩
日期：2026-03-23
"""

from __future__ import annotations

import json
import os
from typing import Any, Dict, List, Optional

# 场景库路径
SCENES_PATH = os.path.join(os.path.dirname(__file__), "../data/scenes.json")


# ─────────────────────────────────────────────
# 工具函数实现
# ─────────────────────────────────────────────

async def get_parenting_scenario(
    scenario_type: str,
    child_age: int = 8,
    task_id: str = "",
    user_id: str = ""
) -> Dict[str, Any]:
    """
    检索亲子冲突场景化对话脚本

    Args:
        scenario_type: 场景类型（homework_delay / emotion_breakdown 等）
        child_age:     孩子年龄，用于匹配语言风格
        task_id:       会话 task_id（Context Injection 注入）
        user_id:       用户 ID（Context Injection 注入）

    Returns:
        包含误区话术、推荐替换语、引导追问的脚本字典
    """
    try:
        with open(SCENES_PATH, "r", encoding="utf-8") as f:
            data = json.load(f)
    except FileNotFoundError:
        return {"error": "场景库文件不存在，请检查 data/scenes.json"}

    scenes = data.get("scenes", [])
    scene = next((s for s in scenes if s["id"] == scenario_type), None)

    if not scene:
        available = [s["id"] for s in scenes]
        return {
            "error": f"未找到场景：{scenario_type}",
            "available_scenarios": available
        }

    # 根据年龄适配提示（TODO：后续可根据年龄返回不同版本脚本）
    age_tip = ""
    if child_age <= 6:
        age_tip = "孩子较小，语言要更简单，避免长句"
    elif child_age <= 10:
        age_tip = "可以适当讲道理，但要有趣味性"
    else:
        age_tip = "可以像朋友一样平等沟通"

    return {
        "scenario_id": scene["id"],
        "scenario_name": scene["name"],
        "description": scene["description"],
        "scripts": scene["scripts"],
        "age_tip": age_tip,
        "message": f"找到【{scene['name']}】场景脚本，共 {len(scene['scripts'])} 条引导话术"
    }


async def record_child_emotion(
    emotion: str,
    intensity: int = 3,
    task_id: str = "",
    user_id: str = ""
) -> Dict[str, Any]:
    """
    记录孩子情绪状态，返回家长引导建议

    Args:
        emotion:   情绪类型（angry / sad / anxious / excited / resistant）
        intensity: 情绪强度 1-5
        task_id:   会话 task_id
        user_id:   用户 ID

    Returns:
        情绪记录确认 + 家长引导建议
    """
    from src.parenting_session_state import _parenting_sessions

    # 记录到会话状态
    session = _parenting_sessions.get(task_id)
    if session:
        session.add_emotion(emotion, intensity)

    # 情绪对应的家长引导建议
    guidance_map = {
        "angry": {
            "label": "愤怒",
            "tip": "先不要讲道理，等情绪稳定后再沟通。可以说：'我看到你现在很生气，等你准备好了我们再聊。'",
            "avoid": "避免在孩子愤怒时反复追问原因"
        },
        "sad": {
            "label": "悲伤",
            "tip": "陪伴胜过解决问题。可以说：'你难过没关系，我在这里陪你。'",
            "avoid": "避免说'这有什么好哭的'或急于转移注意力"
        },
        "anxious": {
            "label": "焦虑",
            "tip": "帮孩子把担忧具体化。可以问：'你在担心哪一件事？我们一起想想最坏会怎样。'",
            "avoid": "避免说'没事的别担心'，这会让孩子感觉情绪不被理解"
        },
        "excited": {
            "label": "兴奋",
            "tip": "先跟上孩子的兴奋状态，再慢慢引导。可以说：'哇，你好开心！发生什么好事了？'",
            "avoid": "避免在孩子兴奋时泼冷水"
        },
        "resistant": {
            "label": "抗拒",
            "tip": "给孩子有限选择而非命令。可以说：'你是想先做A，还是先做B？'",
            "avoid": "避免正面强硬对抗，容易激化抗拒情绪"
        }
    }

    guidance = guidance_map.get(emotion, {
        "label": emotion,
        "tip": "保持耐心，先倾听再引导",
        "avoid": "避免在情绪激动时评判孩子"
    })

    return {
        "emotion": emotion,
        "intensity": intensity,
        "guidance": guidance,
        "recorded": session is not None,
        "message": f"已记录孩子情绪：{guidance['label']}（强度 {intensity}/5）"
    }


async def start_story_session(
    child_age: int,
    topic: str = "courage",
    task_id: str = "",
    user_id: str = ""
) -> Dict[str, Any]:
    """
    开启亲子故事互动会话（类比 get_new_words 逻辑）

    Args:
        child_age: 孩子年龄
        topic:     故事主题
        task_id:   会话 task_id
        user_id:   用户 ID

    Returns:
        第一个故事互动节点
    """
    from src.parenting_session_state import _parenting_sessions

    # TODO: 后续从故事库加载，此处用示例数据
    story_steps = [
        {
            "step": 1,
            "text": "有一只小兔子叫跳跳，今天他要去森林里探险。走到森林口，他看到一条黑漆漆的小路。你觉得跳跳应该怎么办呢？",
            "type": "choice",
            "choices": ["勇敢走进去", "先回家拿手电筒"]
        },
        {
            "step": 2,
            "text": "跳跳决定先去拿手电筒，真聪明！回到家，妈妈问他：'你为什么回来了？'跳跳怎么说呢？",
            "type": "open",
            "choices": []
        },
        {
            "step": 3,
            "text": "跳跳告诉了妈妈实话，妈妈夸他很诚实！现在跳跳拿着手电筒出发了。你想跟跳跳一起去探险吗？",
            "type": "choice",
            "choices": ["想去！", "有点害怕..."]
        }
    ]

    session = _parenting_sessions.get(task_id)
    if session:
        session.story_steps = story_steps
        session.current_step_index = 0
        session.story_mode = "interactive"
        session.story_id = f"{topic}_{child_age}"

    first_step = story_steps[0]

    return {
        "started": True,
        "story_id": f"{topic}_{child_age}",
        "total_steps": len(story_steps),
        "current_step": first_step,
        "message": first_step["text"]
    }


async def next_story_step(
    choice: str = "",
    task_id: str = "",
    user_id: str = ""
) -> Dict[str, Any]:
    """
    推进故事到下一节点（类比 next_word 逻辑）
    孩子回答后必须调用此工具才能继续

    Args:
        choice:  孩子的选择或回答内容
        task_id: 会话 task_id
        user_id: 用户 ID

    Returns:
        下一个故事节点，或故事结束信息
    """
    from src.parenting_session_state import _parenting_sessions

    session = _parenting_sessions.get(task_id)
    if not session:
        return {"error": "会话不存在"}

    if not session.story_steps:
        return {"error": "当前没有进行中的故事"}

    # 奖励星星
    stars = session.award_star()

    # 推进进度
    next_step = session.advance_story()

    if next_step is None:
        return {
            "finished": True,
            "stars_earned": stars,
            "message": f"故事讲完啦！你今天好棒，一共得了 {stars} 颗星星！⭐"
        }

    return {
        "finished": False,
        "current_step": next_step,
        "progress": f"{session.current_step_index + 1}/{len(session.story_steps)}",
        "stars": stars,
        "message": next_step["text"]
    }


# ─────────────────────────────────────────────
# Function Calling 工具定义（火山引擎格式）
# 参照 oral_function_calling.py 的 ORAL_TOOLS 结构
# ─────────────────────────────────────────────

PARENTING_TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "get_parenting_scenario",
            "description": "检索亲子冲突场景化对话脚本。识别到具体冲突场景时调用，返回误区话术和推荐替换语。",
            "parameters": {
                "type": "object",
                "properties": {
                    "scenario_type": {
                        "type": "string",
                        "description": "场景类型：homework_delay（作业拖延）/ emotion_breakdown（情绪崩溃）/ phone_conflict（手机争夺）/ bedtime_resistance（睡前抗拒）/ sibling_conflict（兄弟姐妹矛盾）"
                    },
                    "child_age": {
                        "type": "integer",
                        "description": "孩子年龄",
                        "default": 8
                    }
                },
                "required": ["scenario_type"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "record_child_emotion",
            "description": "记录孩子情绪状态并返回家长引导建议。听到孩子情绪描述时调用。",
            "parameters": {
                "type": "object",
                "properties": {
                    "emotion": {
                        "type": "string",
                        "description": "情绪类型：angry / sad / anxious / excited / resistant"
                    },
                    "intensity": {
                        "type": "integer",
                        "description": "情绪强度 1-5",
                        "default": 3
                    }
                },
                "required": ["emotion"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "start_story_session",
            "description": "开始亲子故事互动会话。孩子选择开始听故事时调用。",
            "parameters": {
                "type": "object",
                "properties": {
                    "child_age": {
                        "type": "integer",
                        "description": "孩子年龄，影响故事复杂度"
                    },
                    "topic": {
                        "type": "string",
                        "description": "故事主题：friendship / courage / sharing / emotion",
                        "default": "courage"
                    }
                },
                "required": ["child_age"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "next_story_step",
            "description": "【必须调用】孩子回答后推进故事到下一节点。不调用则故事无法推进。",
            "parameters": {
                "type": "object",
                "properties": {
                    "choice": {
                        "type": "string",
                        "description": "孩子的选择或回答内容"
                    }
                },
                "required": []
            }
        }
    }
]


# Function Calling 路由映射（类比 ORAL_FUNCTION_MAP）
PARENTING_FUNCTION_MAP = {
    "get_parenting_scenario": get_parenting_scenario,
    "record_child_emotion":   record_child_emotion,
    "start_story_session":    start_story_session,
    "next_story_step":        next_story_step,
}
