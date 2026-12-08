# 智能文档摘要生成系统

对长文档进行自动摘要生成，编辑标注摘要质量和关键信息点，训练摘要模型后为各类文档生成结构化摘要，经审核员复核摘要准确性和完整性。

界面使用 Vue 3 + Vite + TypeScript，服务使用 FastAPI（Python）。
两边各自独立启动，前端 dev server 已关掉自动打开页面，启动后按终端打印的地址手工打开。

## 目录结构

```text
.
├── frontend/                 Vue 3 + Vite + TypeScript 前端
│   ├── src/views/WorkbenchView.vue|tsx  全部模块共享工作台
│   ├── src/data/modules.ts              18个业务模块配置
│   ├── src/api/              统一请求封装
│   └── vite.config.ts        dev server 配置（open: false）
├── backend/                  FastAPI（Python） 后端
│   ├── app/routers/resource.py  通用查询/导出/登记/动作接口
│   ├── app/services/<key>.py    每个模块独立领域逻辑
│   ├── app/services/base.py     共享服务骨架
│   └── app/store.py          内存数据仓库与示例数据
├── .gitignore
└── docker-compose.yml
```

## 启动

### 后端

```bash
cd backend
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
./run.sh
```

健康检查：`curl http://127.0.0.1:8000/api/health`

### 前端

```bash
cd frontend
npm ci
npm run dev
```

前端默认监听 `http://127.0.0.1:5173/`，dev server 不会自动打开浏览器，
需要自己访问。`/api` 由 vite 代理到后端 `http://127.0.0.1:8000`。

## 业务模块

| 模块 | 目录 | 业务对象 | 主要字段 |
| --- | --- | --- | --- |
| 文档来源 | `doc_source` | 文档来源 | 来源名称、来源类型、文档格式 |
| 预处理配置 | `preprocess_config` | 预处理规则 | 规则名称、处理类型、处理参数 |
| 摘要类型 | `summary_type` | 摘要模板 | 模板名称、摘要结构、适用场景 |
| 关键信息 | `keypoint_define` | 信息类型 | 类型编码、信息名称、所属类别 |
| 标注任务 | `annotation_task` | 标注批次 | 批次名称、文档数量、摘要类型 |
| 标注审核 | `annotation_audit` | 审核记录 | 审核对象、审核人、合格率 |
| 黄金语料 | `golden_corpus` | 训练样本 | 样本ID、文档摘要、标准摘要 |
| 模型注册 | `model_registry` | 模型版本 | 版本号、模型架构、训练数据量 |
| 训练管道 | `training_pipeline` | 训练任务 | 任务名称、目标模型、训练样本量 |
| 模型评估 | `model_evaluation` | 评估报告 | 评估模型、测试集、ROUGE-1 |
| 摘要服务 | `summary_service` | 生成请求 | 请求编号、文档标题、文档长度 |
| 质量审核 | `quality_review` | 审核复核记录 | 复核编号、生成摘要、审核人 |
| 反馈收集 | `feedback_collect` | 反馈记录 | 记录编号、生成摘要、反馈类型 |
| 对比服务 | `compare_service` | 对比任务 | 任务编号、对比文档、对比维度 |
| 使用统计 | `usage_statistics` | 统计报表 | 报表名称、统计周期、生成总量 |
| 通知推送 | `notify_push` | 通知记录 | 通知类型、接收人、通知内容 |
| 模板管理 | `template_mgr` | 输出模板 | 模板名称、适用场景、布局配置 |
| 数据导出 | `export_task` | 导出任务 | 任务名称、导出类型、数据范围 |
| 数据归档 | `data_archival` | 归档任务 | 任务名称、数据类型、归档范围 |
| 全局配置 | `global_config` | 系统参数 | 参数名称、参数值、参数说明 |

## 约定

- 全部模块共享`frontend/src/views/WorkbenchView.vue|tsx`和一套资源路由。
- 各模块的校验和状态流转位于对应的服务文件中。
- 列表接口统一返回 `{ items, total, page, size }`，动作接口统一返回 `{ ok, message }`。
- 状态流转只允许在 `app/services` 里改，路由层不做业务判断。

## 工作台使用

分类器在本机用带标签的反馈样本构建 TF-IDF 向量，按余弦相似度寻找邻近样本。样本不足或类别分数接近时转人工复核，复核记录会进入后续预测。无需模型密钥。
