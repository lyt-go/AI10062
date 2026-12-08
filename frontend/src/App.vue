<template>
  <div class="app-shell">
    <aside class="app-side">
      <h1 class="app-title">智能文档摘要生成系统</h1>
      <nav class="nav-list">
        <RouterLink v-for="item in navItems" :key="item.path" :to="item.path" class="nav-item">
          {{ item.label }}
        </RouterLink>
      </nav>
    </aside>
    <main class="app-main">
      <header class="app-head">
        <span class="head-desc">对长文档进行自动摘要生成，编辑标注摘要质量和关键信息点，训练摘要模型后为各类文档生成结构化摘要，经审核员复核摘要准确性和完整性。</span>
      </header>
      <RouterView :key="$route.path" />
    </main>
  </div>
</template>

<script setup lang="ts">
const navItems = [{ label: "运营概览", path: "/" }, { label: "文档来源", path: "/doc_source" }, { label: "预处理配置", path: "/preprocess_config" }, { label: "摘要类型", path: "/summary_type" }, { label: "关键信息", path: "/keypoint_define" }, { label: "标注任务", path: "/annotation_task" }, { label: "标注审核", path: "/annotation_audit" }, { label: "黄金语料", path: "/golden_corpus" }, { label: "模型注册", path: "/model_registry" }, { label: "训练管道", path: "/training_pipeline" }, { label: "模型评估", path: "/model_evaluation" }, { label: "摘要服务", path: "/summary_service" }, { label: "质量审核", path: "/quality_review" }, { label: "反馈收集", path: "/feedback_collect" }, { label: "对比服务", path: "/compare_service" }, { label: "使用统计", path: "/usage_statistics" }, { label: "通知推送", path: "/notify_push" }, { label: "模板管理", path: "/template_mgr" }, { label: "数据导出", path: "/export_task" }, { label: "数据归档", path: "/data_archival" }, { label: "全局配置", path: "/global_config" }]
</script>
