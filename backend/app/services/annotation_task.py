"""标注任务领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class AnnotationTaskService(BaseModuleService):
    MODULE = "annotation_task"
    ENTITY = "标注批次"
    OPERATION_TERM = "启动标注"
    ACTION_HOLD = None
    LIST_FIELDS = ["批次名称", "文档数量", "摘要类型", "标注指南", "分配编辑", "任务状态", "完成率", "截止日期"]
    REQUIRED_FIELDS = ["批次名称", "文档数量", "摘要类型"]
    STATUS_ORDER = ["准备中", "标注中", "质检中", "已完成", "废弃"]
    ACTION_RULES = {"启动标注": "标注中", "提交质检": "质检中", "确认入库": "已完成", "废弃": "废弃"}
    NEGATIVE_ACTIONS = []
