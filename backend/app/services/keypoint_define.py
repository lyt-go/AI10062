"""关键信息领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class KeypointDefineService(BaseModuleService):
    MODULE = "keypoint_define"
    ENTITY = "信息类型"
    OPERATION_TERM = "启用类型"
    ACTION_HOLD = None
    LIST_FIELDS = ["类型编码", "信息名称", "所属类别", "提取规则", "重要程度", "关联摘要类型", "创建人", "启用状态"]
    REQUIRED_FIELDS = ["类型编码", "信息名称", "所属类别"]
    STATUS_ORDER = ["草稿", "已启用", "已停用"]
    ACTION_RULES = {"启用类型": "已启用", "停用类型": "已停用", "更新规则": "已启用"}
    NEGATIVE_ACTIONS = ["停用类型"]
