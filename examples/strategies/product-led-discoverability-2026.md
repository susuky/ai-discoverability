# Product-led Discoverability 外部實證與策略備忘（2026-12-16）

本文件彙整 2025–2026 年四大 AI Answer Engine（Google AI Overviews / AI Mode、ChatGPT Search、Perplexity、Claude Search）的檢索、JavaScript 渲染與引用實證，作為 `ai-discoverability` 與 `productive-ui` 下一階段曝光改善的決策依據。

## 一、AI 搜尋爬蟲與引用機制實證

| 平台 | 索引爬蟲 | JS 渲染 | 實證引用特徵 |
| :--- | :--- | :--- | :--- |
| Google AIO / AI Mode | Googlebot | 完整渲染 | Query Fan-Out 拆解子查詢；僅 ~37%–38% 引用來自該字自然前 10；重視品牌與 Reddit/YouTube |
| ChatGPT Search | `OAI-SearchBot` / `ChatGPT-User` | 不執行 JS | 偏好百科與權威說明；對傳統 DR 門檻較低，是新開源工具最易先切入的入口 |
| Perplexity | `PerplexityBot` / `Perplexity-User` | 不執行 JS | 高度依賴社群評測（Reddit 佔 6.6%）與結構化 HTML 內容 |
| Claude Search | `Claude-SearchBot` / `Claude-User` | 未承諾執行 JS | 嚴守 `robots.txt`；對開發者文件、GitHub 原始碼與乾淨靜態 HTML 擷取佳 |

### 關鍵數據
- **第三方提及與影音共現遠勝站內頁數**：Ahrefs 75,000 品牌研究顯示 YouTube 提及數（`~0.737`）與全網品牌提及（`0.656–0.709`）相關性最高，站內頁數僅 `0.194`。
- **外部無連結提及與品類詞近距共現**：BrandMentions 2026（41 萬筆提及）顯示高能見度品牌 70%–80% 提及來自第三方，重點在於品牌名與品類定義詞於 5–10 字內共現；Seer Interactive（54 萬筆回答）顯示有外部提及時引用率達 53.1%（未提及僅 10.6%）。
- **免費工具頁是 AI 導流主力**：Ahrefs 實測超過 80% AI 流量導向首頁、產品頁與免費工具頁。

## 二、應避免投入的無效或過度吹捧作法
1. **`llms.txt` 當成排名神器**：Google 官方明言忽略；SE Ranking（30 萬網域）無正向效果；Ahrefs（2026/5）測得 97% 檔案零抓取。僅需低成本自動產出供 Coding Agent 讀取，勿列為曝光 KPI。
2. **單純狂塞複雜 Schema / JSON-LD**：Google 官方明言生成式搜尋不需特殊 Schema，且不執行 JS 的 AI 爬蟲讀不到 JS 注入的 JSON-LD。維持準確靜態 JSON-LD 即可。
3. **為 Query Fan-Out 批量鋪薄弱頁（Programmatic SEO）**：頁數與能見度幾無相關且易觸發 Scaled Content Abuse。
4. **堆砌關鍵字或刻意切碎段落（Micro-Chunking）**：KDD 2024 GEO 論文實測堆砌關鍵字反而低於未優化基準。

## 三、針對 `productive-ui` × `ai-discoverability` 的 5 項優先行動
1. **確保所有工具頁與案例頁在關閉 JS 時完整可讀（SSR/靜態 HTML）**，並在 `robots.txt` 驗證索引爬蟲放行與 404 率。
2. **實體消歧與近距共現**：在首頁、GitHub README、npm、`skills.sh` 首段統一「實體名 + 具體品類 + 可驗證能力」句型，明確說明與 `axe-core`、`Lighthouse`、`Playwright`、`Anthropic frontend-design` 的互補邊界。
3. **發布可引用的公開 Benchmark 實證頁**：以 Rendered Audit / Workspace Meter 掃描公開站點並提供原生 HTML 數據表與可重播案例。
4. **拆分獨立工具入口頁**：每個工具頁採「上方立即互動 + 下方靜態預渲染案例與限制說明 + 安裝指令」。
5. **真實第三方生態分發**：上架 `skills.sh` / npm / GitHub Topics / 相關 Awesome Lists，並以真實實測復盤形式發表 YouTube 短片與開發者社群文章。

## 主要一手來源
- Google Search Central AI Optimization Guide: https://developers.google.com/search/docs/fundamentals/ai-optimization-guide
- OpenAI Crawlers: https://developers.openai.com/api/docs/bots
- Anthropic Crawlers: https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler
- Perplexity Crawlers: https://docs.perplexity.ai/docs/resources/perplexity-crawlers
- Vercel & MERJ AI Crawler Study: https://vercel.com/blog/the-rise-of-the-ai-crawler
- Ahrefs 75k Brand Visibility Correlations: https://ahrefs.com/blog/ai-brand-visibility-correlations/
- Ahrefs 80% AI Traffic to Product/Free Tool Pages: https://ahrefs.com/blog/ai-search-traffic-by-page-type-ahrefs/
- SE Ranking llms.txt Study: https://seranking.com/blog/llms-txt/
- Aggarwal et al. (KDD 2024) GEO: https://arxiv.org/abs/2311.09735
