"""使用统计领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class UsageStatisticsService(BaseModuleService):
    MODULE = "usage_statistics"
    ENTITY = "统计报表"
    OPERATION_TERM = "生成报表"
    ACTION_HOLD = None
    LIST_FIELDS = ["报表名称", "统计周期", "生成总量", "平均长度", "各类型分布", "质量评分", "生成时间", "报表状态"]
    REQUIRED_FIELDS = ["报表名称", "统计周期", "生成总量"]
    STATUS_ORDER = ["生成中", "已生成", "已发布", "已归档"]
    ACTION_RULES = {"生成报表": "生成中", "发布报表": "已发布", "导出": "生成中"}
    NEGATIVE_ACTIONS = []
