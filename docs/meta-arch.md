# meta architecture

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
   ```

## Repo 結構設計

```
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
    ├── user-cases.md
    ├── user-story.md
    └── meta-arch.md
```


