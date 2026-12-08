"""预处理配置领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class PreprocessConfigService(BaseModuleService):
    MODULE = "preprocess_config"
    ENTITY = "预处理规则"
    OPERATION_TERM = "启用规则"
    ACTION_HOLD = None
    LIST_FIELDS = ["规则名称", "处理类型", "处理参数", "适用格式", "优先级", "启用状态", "编辑人", "编辑时间"]
    REQUIRED_FIELDS = ["规则名称", "处理类型", "处理参数"]
    STATUS_ORDER = ["草稿", "已启用", "已停用"]
    ACTION_RULES = {"启用规则": "已启用", "停用规则": "已停用", "测试效果": "已启用"}
    NEGATIVE_ACTIONS = ["停用规则"]
