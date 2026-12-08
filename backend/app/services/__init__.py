"""领域服务注册表：通用资源路由按模块 key 分派到独立业务服务。"""
from __future__ import annotations

from app.services.base import BaseModuleService
from app.services.doc_source import DocSourceService
from app.services.preprocess_config import PreprocessConfigService
from app.services.summary_type import SummaryTypeService
from app.services.keypoint_define import KeypointDefineService
from app.services.annotation_task import AnnotationTaskService
from app.services.annotation_audit import AnnotationAuditService
from app.services.golden_corpus import GoldenCorpusService
from app.services.model_registry import ModelRegistryService
from app.services.training_pipeline import TrainingPipelineService
from app.services.model_evaluation import ModelEvaluationService
from app.services.summary_service import SummaryServiceService
from app.services.quality_review import QualityReviewService
from app.services.feedback_collect import FeedbackCollectService
from app.services.compare_service import CompareServiceService
from app.services.usage_statistics import UsageStatisticsService
from app.services.notify_push import NotifyPushService
from app.services.template_mgr import TemplateMgrService
from app.services.export_task import ExportTaskService
from app.services.data_archival import DataArchivalService
from app.services.global_config import GlobalConfigService

SERVICES: dict[str, BaseModuleService] = {
    "doc_source": DocSourceService(),
    "preprocess_config": PreprocessConfigService(),
    "summary_type": SummaryTypeService(),
    "keypoint_define": KeypointDefineService(),
    "annotation_task": AnnotationTaskService(),
    "annotation_audit": AnnotationAuditService(),
    "golden_corpus": GoldenCorpusService(),
    "model_registry": ModelRegistryService(),
    "training_pipeline": TrainingPipelineService(),
    "model_evaluation": ModelEvaluationService(),
    "summary_service": SummaryServiceService(),
    "quality_review": QualityReviewService(),
    "feedback_collect": FeedbackCollectService(),
    "compare_service": CompareServiceService(),
    "usage_statistics": UsageStatisticsService(),
    "notify_push": NotifyPushService(),
    "template_mgr": TemplateMgrService(),
    "export_task": ExportTaskService(),
    "data_archival": DataArchivalService(),
    "global_config": GlobalConfigService(),
}


def service_for(module: str) -> BaseModuleService | None:
    return SERVICES.get(module)
