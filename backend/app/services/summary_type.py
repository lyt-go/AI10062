"""摘要类型领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class SummaryTypeService(BaseModuleService):
    MODULE = "summary_type"
    ENTITY = "摘要模板"
    OPERATION_TERM = "启用模板"
    ACTION_HOLD = None
    LIST_FIELDS = ["模板名称", "摘要结构", "适用场景", "字数限制", "输出格式", "质量标准", "创建人", "更新时间"]
    REQUIRED_FIELDS = ["模板名称", "摘要结构", "适用场景"]
    STATUS_ORDER = ["草稿", "已启用", "已停用"]
    ACTION_RULES = {"启用模板": "已启用", "停用模板": "已停用", "更新标准": "已启用"}
    NEGATIVE_ACTIONS = ["停用模板"]
