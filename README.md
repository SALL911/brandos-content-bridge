# BrandOS Content Bridge

BCI 方法論觀點文章的單一事實來源與自動化分發管線。
由 symcio-ai-gm 統整，Huang 發布前檢查。

## 流程

```
articles/*.md（SSoT，含 frontmatter 標記分發目標）
   │
   ├─ 電子報：接 symcio 既有 Resend 管線（雙週，ready 才寄）
   ├─ 官網：symcio.tw 文章
   └─ Taiwan.md：轉換為 Taiwan.md 格式 → 對 frank890417/taiwan-md 開 PR
```

## Taiwan.md 分類對應

- BCI 方法論／品牌資本／無形資產 → `Economy`（經濟）
- AI 產業事件分析／AI 可見度 → `Technology`（科技）
- 兩者交叉連結，不重複投稿同一篇到兩個分類。

## 邊界

- Taiwan.md 內容授權為 CC BY-SA 4.0，投稿即同意以該授權釋出；只投公開方法論層級內容，不投產業校準參數、子項分數、客戶資料。
- 不做股價預測或投資建議；不對單一企業公開出具評價分數或意見。
- 所有對外發布（電子報、官網、Taiwan.md PR）先經 Huang 檢查；自動化只做到「產出 PR 草稿」為止，不自動合併上游。

## 自動化

`.github/workflows/syndicate-taiwanmd.yml`：articles/ 有新文章且 frontmatter `taiwanmd: true` 時，
執行 `scripts/to_taiwanmd.py` 轉換格式，輸出到 `taiwanmd-out/` 並開 PR 草稿。
上游 PR 需要 fork 與 `TAIWANMD_FORK_TOKEN` secret（Huang 本人設定，值不進 repo）。
