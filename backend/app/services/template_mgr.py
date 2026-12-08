"""模板管理领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class TemplateMgrService(BaseModuleService):
    MODULE = "template_mgr"
    ENTITY = "输出模板"
    OPERATION_TERM = "启用模板"
    ACTION_HOLD = None
    LIST_FIELDS = ["模板名称", "适用场景", "布局配置", "样式主题", "创建人", "创建时间", "启用状态", "使用次数"]
    REQUIRED_FIELDS = ["模板名称", "适用场景", "布局配置"]
    STATUS_ORDER = ["草稿", "已启用", "已停用"]
    ACTION_RULES = {"启用模板": "已启用", "停用模板": "已停用", "设为默认": "已启用"}
    NEGATIVE_ACTIONS = ["停用模板"]
