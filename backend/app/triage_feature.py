"""Local TF-IDF 摘要生成器 with abstention and reviewed examples for AI10062."""
from collections import Counter
from contextlib import closing
from math import log, sqrt
import os
from pathlib import Path
import re
import sqlite3

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

router = APIRouter(prefix="/api/summarize", tags=["摘要生成器"])
SAMPLES = {
    "会议纪要": [
        "今天讨论了Q4产品路线图确定了三个优先级项目",
        "研发部周会纪要本周完成了登录模块重构",
        "项目复盘会议讨论了线上故障根因和改进措施",
        "季度规划会议确定了下半年的OKR目标和关键成果"
    ],
    "研究报告": [
        "本报告分析了人工智能在医疗领域的应用趋势",
        "市场调研显示用户对隐私保护的关注度持续上升",
        "行业白皮书指出云计算市场规模将在2027年突破万亿",
        "技术评估报告对比了五种主流数据库的性能指标"
    ],
    "合同摘要": [
        "甲乙双方就软件开发服务达成以下协议主要内容包括交付周期",
        "本采购合同规定了供应商的质量保证责任和验收标准",
        "租赁合同约定了租金支付方式和违约责任条款",
        "合作协议明确了双方知识产权的归属和使用限制"
    ],
    "新闻简报": [
        "今日股市收盘三大指数全面上涨成交额突破万亿",
        "科技部发布新一代人工智能发展规划纲要",
        "国际奥委会宣布2036年奥运会举办城市",
        "气象台发布台风红色预警预计明晚登陆"
    ],
    "技术文档": [
        "本API文档描述了用户认证模块的接口规范",
        "部署手册详细说明了在Kubernetes集群中的配置步骤",
        "数据库迁移指南提供了从MySQL到PostgreSQL的完整流程",
        "架构设计文档阐述了微服务间的通信机制和容错策略"
    ]
}

class Input(BaseModel):
    text: str = Field(min_length=2, max_length=1500, pattern=r"\S")

class Review(BaseModel):
    label: str

def connect():
    path = Path(os.environ.get("SUMMARIZE_DB", "runtime/summarize.sqlite3"))
    path.parent.mkdir(parents=True, exist_ok=True)
    db = sqlite3.connect(path, timeout=10)
    db.row_factory = sqlite3.Row
    db.execute(
        "CREATE TABLE IF NOT EXISTS records (id INTEGER PRIMARY KEY, text TEXT NOT NULL, suggested TEXT, score REAL, example TEXT, reviewed TEXT)"
    )
    return db

def tokens(text):
    chunks = re.findall(r"[\u3400-\u9fff]+|[a-z0-9]+", text.lower())
    return Counter(
        token
        for chunk in chunks
        for token in (
            [chunk]
            if chunk.isascii() or len(chunk) == 1
            else [chunk[i : i + 2] for i in range(len(chunk) - 1)]
        )
    )

def classify(text, examples):
    documents = [tokens(sample) for _, sample in examples]
    frequency = Counter(term for doc in documents for term in doc)

    def vector(counts):
        return {
            t: (1 + log(n)) * (1 + log((1 + len(documents)) / (1 + frequency[t])))
            for t, n in counts.items()
        }

    query = vector(tokens(text))
    query_norm = sqrt(sum(v * v for v in query.values()))
    scores = {}
    for (label, sample), doc in zip(examples, documents):
        vec = vector(doc)
        denom = query_norm * sqrt(sum(v * v for v in vec.values()))
        sim = sum(v * vec.get(t, 0) for t, v in query.items()) / denom if denom else 0
        if label not in scores or sim > scores[label][0]:
            scores[label] = (sim, sample)
    ranked = sorted(scores, key=lambda label: scores[label][0], reverse=True)
    best = ranked[0]
    score, sample = scores[best]
    runner_up = scores[ranked[1]][0] if len(ranked) > 1 else 0.0
    certain = score >= 0.18 and score - runner_up >= 0.055
    return (best if certain else None, round(score, 4), sample if score else None)

@router.post("/predict")
def predict(item: Input):
    text = item.text.strip()
    if len(text) < 2:
        raise HTTPException(422, "请至少输入两个字符")
    with closing(connect()) as db, db:
        base = [(k, s) for k, samples in SAMPLES.items() for s in samples]
        corpus = {sample: label for label, sample in base}
        for row in db.execute(
            "SELECT text,reviewed FROM records WHERE reviewed IS NOT NULL ORDER BY id"
        ):
            corpus[row["text"]] = row["reviewed"]
        label, score, source = classify(text, [(k, s) for s, k in corpus.items()])
        cursor = db.execute(
            "INSERT INTO records(text,suggested,score,example) VALUES(?,?,?,?)",
            (text, label, score, source),
        )
        return dict(
            id=cursor.lastrowid,
            text=text,
            suggested=label,
            score=score,
            example=source,
            reviewed=None,
        )

@router.get("/recent")
def recent():
    with closing(connect()) as db:
        return {
            "labels": list(SAMPLES),
            "items": [
                dict(r)
                for r in db.execute("SELECT * FROM records ORDER BY id DESC LIMIT 25")
            ],
        }

@router.post("/{item_id}/review")
def review(item_id: int, item: Review):
    if item.label not in SAMPLES:
        raise HTTPException(422, "未知标签")
    with closing(connect()) as db, db:
        if not db.execute(
            "UPDATE records SET reviewed=? WHERE id=?", (item.label, item_id)
        ).rowcount:
            raise HTTPException(404, "记录不存在")
        return dict(id=item_id, reviewed=item.label)
