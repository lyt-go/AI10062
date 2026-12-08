"""反馈收集领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class FeedbackCollectService(BaseModuleService):
    MODULE = "feedback_collect"
    ENTITY = "反馈记录"
    OPERATION_TERM = "采纳反馈"
    ACTION_HOLD = None
    LIST_FIELDS = ["记录编号", "生成摘要", "反馈类型", "详细意见", "反馈人", "反馈时间", "处理状态", "是否采纳"]
    REQUIRED_FIELDS = ["记录编号", "生成摘要", "反馈类型"]
    STATUS_ORDER = ["待处理", "已采纳", "已忽略"]
    ACTION_RULES = {"采纳反馈": "已采纳", "忽略反馈": "已忽略", "发起讨论": "待处理"}
    NEGATIVE_ACTIONS = ["忽略反馈"]
