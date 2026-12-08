"""对比服务领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class CompareServiceService(BaseModuleService):
    MODULE = "compare_service"
    ENTITY = "对比任务"
    OPERATION_TERM = "启动对比"
    ACTION_HOLD = None
    LIST_FIELDS = ["任务编号", "对比文档", "对比维度", "对比结果", "差异摘要", "生成模型", "对比时间", "任务状态"]
    REQUIRED_FIELDS = ["任务编号", "对比文档", "对比维度"]
    STATUS_ORDER = ["已完成", "对比失败"]
    ACTION_RULES = {"启动对比": "对比失败", "查看结果": "对比失败", "导出对比": "对比失败"}
    NEGATIVE_ACTIONS = []
