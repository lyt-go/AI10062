"""质量审核领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class QualityReviewService(BaseModuleService):
    MODULE = "quality_review"
    ENTITY = "审核复核记录"
    OPERATION_TERM = "领取审核"
    ACTION_HOLD = None
    LIST_FIELDS = ["复核编号", "生成摘要", "审核人", "信息完整性", "语言流畅性", "事实准确性", "审核结论", "审核时间"]
    REQUIRED_FIELDS = ["复核编号", "生成摘要", "审核人"]
    STATUS_ORDER = ["待审核", "审核中", "已通过", "需修改"]
    ACTION_RULES = {"领取审核": "审核中", "通过审核": "已通过", "退回修改": "审核中"}
    NEGATIVE_ACTIONS = []
