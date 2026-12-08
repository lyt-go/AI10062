"""数据导出领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class ExportTaskService(BaseModuleService):
    MODULE = "export_task"
    ENTITY = "导出任务"
    OPERATION_TERM = "提交导出"
    ACTION_HOLD = None
    LIST_FIELDS = ["任务名称", "导出类型", "数据范围", "输出格式", "任务状态", "文件大小", "创建人", "创建时间"]
    REQUIRED_FIELDS = ["任务名称", "导出类型", "数据范围"]
    STATUS_ORDER = ["排队中", "导出中", "已完成", "导出失败"]
    ACTION_RULES = {"提交导出": "排队中", "下载文件": "已完成", "重新导出": "排队中"}
    NEGATIVE_ACTIONS = []
