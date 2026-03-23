"""
亲子教育 AI 实时对话系统 - 会话状态模型
参照现有 VoiceSessionState 结构扩展

作者：张鑫岩
日期：2026-03-23
"""

from __future__ import annotations
from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional


@dataclass
class ParentingSessionState:
    """
    亲子教育会话状态
    在 VoiceSessionState 基础上，增加亲子教育专属字段
    存储于 _parenting_sessions 字典，key 为 task_id
    """

    # ── 基础字段（与 VoiceSessionState 保持一致） ──
    task_id: str
    room_id: str
    app_id: str
    target_user_id: str
    agent_user_id: str
    start_time: float
    is_active: bool = True

    # ── 端类型 ──
    endpoint: str = "parent"           # "parent" | "child"

    # ── 孩子信息 ──
    child_age: int = 0                 # 孩子年龄，影响语气和内容复杂度
    child_name: str = ""               # 孩子昵称（可选，用于个性化称呼）

    # ── 家长端：场景与情绪追踪 ──
    current_scenario_id: str = ""      # 当前识别到的冲突场景 ID
    emotion_log: List[Dict[str, Any]] = field(default_factory=list)
    # emotion_log 格式：[{"emotion": "angry", "intensity": 3, "timestamp": 1234567890}, ...]

    # ── 孩子端：故事互动进度（类比口语陪练的 teaching_words 机制） ──
    story_steps: List[Dict[str, Any]] = field(default_factory=list)
    # story_steps 格式：[{"text": "...", "choices": ["A", "B"], "type": "choice"}, ...]
    current_step_index: int = 0        # 当前故事节点进度（类比 current_word_index）
    story_mode: str = ""               # "interactive" | "listening"
    story_id: str = ""                 # 当前故事 ID

    # ── 激励系统（孩子端） ──
    stars: int = 0                     # 累计星星数（完成互动节点 +1）

    # ── 对话历史（用于 Context 传递） ──
    transcripts: List[Dict[str, str]] = field(default_factory=list)

    # ── 引导式对话控制（与 VoiceSessionState 逻辑一致） ──
    guided_task_id: Optional[str] = None

    def add_emotion(self, emotion: str, intensity: int = 3) -> None:
        """记录情绪事件到 emotion_log"""
        import time
        self.emotion_log.append({
            "emotion": emotion,
            "intensity": intensity,
            "timestamp": time.time()
        })

    def advance_story(self) -> Optional[Dict[str, Any]]:
        """
        推进故事到下一节点，类比 next_word 逻辑
        返回下一个故事节点，若已结束返回 None
        """
        self.current_step_index += 1
        if self.current_step_index < len(self.story_steps):
            return self.story_steps[self.current_step_index]
        return None

    def current_story_step(self) -> Optional[Dict[str, Any]]:
        """获取当前故事节点"""
        if 0 <= self.current_step_index < len(self.story_steps):
            return self.story_steps[self.current_step_index]
        return None

    def award_star(self) -> int:
        """孩子完成互动节点，奖励一颗星星"""
        self.stars += 1
        return self.stars


# 全局活跃会话字典（类比 volc_rtc_ai.py 中的 _active_sessions）
_parenting_sessions: Dict[str, ParentingSessionState] = {}
