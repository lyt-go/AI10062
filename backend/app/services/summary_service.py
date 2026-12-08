"""摘要服务领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class SummaryServiceService(BaseModuleService):
    MODULE = "summary_service"
    ENTITY = "生成请求"
    OPERATION_TERM = "重新生成"
    ACTION_HOLD = None
    LIST_FIELDS = ["请求编号", "文档标题", "文档长度", "摘要类型", "生成耗时", "生成状态", "提交人", "提交时间"]
    REQUIRED_FIELDS = ["请求编号", "文档标题", "文档长度"]
    STATUS_ORDER = ["已完成", "生成失败"]
    ACTION_RULES = {"重新生成": "生成失败", "查看结果": "生成失败", "导出摘要": "生成失败"}
    NEGATIVE_ACTIONS = []
