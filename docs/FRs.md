## 專案目標
建立一個能在本地運行的 LLM 系統，自動抓取資安相關新聞或技術文章，
透過 AI 進行摘要、關鍵字萃取與情感分析，最後自動生成標準化的簡報。

## usercase(功能需求)
### FR-1資料攝取
-系統可定期抓取最新ithome資安文章
-每天文章應包含 標題、來源、日期與內文

### FR-2 LLM59 摘要與關鍵字提取
- 使用本地 LLM (e.g. Ollama, Mistral, Phi-3) 對文章進行摘要。
- 輸出文章摘要（300~500字）與 3-5 個關鍵字。
- 支援自定義 prompt 與多語輸出。

### FR-3 文章分析
- 分析文章傾向（正面 / 負面 / 中性）。

### FR-4 PPT 自動生成
- 根據user提供的模板（ppt_template.pptx）自動套用標題、摘要與關鍵字。
- 每篇文章對應一頁投影片
- 可選擇梯次輸出成單一報告

### R-5 本地執行與安全性
- 所有資料與模型皆於本地端執行。
- 不連接外部雲端 API，保護資料隱私。

# ✅ 成功條件
- 可穩定抓取文章並自動生成 PPT。
- 所有生成內容均可追溯來源（保留原文連結）。

## 🔄 資料流程
1. Fetcher 抓取 ithome 資安文章 (RSS or HTML)
2. LLM 模組進行：
   - 摘要 (300–500 字)
   - 關鍵字提取
   - 情感分析
3. 輸出 JSON 結構：
   ```json
   {
     "title": "文章標題",
     "date": "2025-11-13",
     "summary": "文章摘要內容...",
     "keywords": ["APT", "漏洞", "資安政策"],
     "sentiment": "neutral",
     "source_url": "https://ithome.com.tw/news/..."
   }


一、Repo 結構設計

auto-cyber-slides/
├── README.md
├── requirements.txt
├── .env.example
│
├── src/
│   ├── __init__.py
│   ├── main.py              # pipeline 執行進入點
│   │
│   ├── fetcher/
│   │   ├── __init__.py
│   │   └── ithome_crawler.py   # 專抓 ithome
│   │
│   ├── llm/
│   │   ├── __init__.py
│   │   └── summarizer.py       # 摘要 + 關鍵字提取
│   │
│   ├── analyzer/
│   │   └── sentiment.py        # 情感分析模組
│   │
│   ├── presenter/
│   │   └── ppt_generator.py    # PPT 產生器
│   │
│   ├── utils/
│   │   ├── config.py
│   │   └── logger.py
│   │
│   └── pipeline.py             # 串接所有模組
│
├── templates/
│   └── default_template.pptx
│
├── examples/
│   ├── sample_article.txt
│   └── output_demo.pptx
│
├── tests/
│   ├── test_fetcher.py
│   ├── test_summarizer.py
│   ├── test_ppt_generator.py
│   └── conftest.py
│
└── docs/
    ├── FRs.md
    └── architecture.md



