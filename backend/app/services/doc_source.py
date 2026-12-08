"""文档来源领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class DocSourceService(BaseModuleService):
    MODULE = "doc_source"
    ENTITY = "文档来源"
    OPERATION_TERM = "启用来源"
    ACTION_HOLD = None
    LIST_FIELDS = ["来源名称", "来源类型", "文档格式", "接入方式", "文档数量", "最近同步", "负责人", "启用状态"]
    REQUIRED_FIELDS = ["来源名称", "来源类型", "文档格式"]
    STATUS_ORDER = ["已启用", "已暂停", "已停用"]
    ACTION_RULES = {"启用来源": "已启用", "暂停来源": "已暂停", "停用来源": "已停用"}
    NEGATIVE_ACTIONS = ["停用来源"]
