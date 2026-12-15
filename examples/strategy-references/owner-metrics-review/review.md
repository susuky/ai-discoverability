# Google 站主報表獨立審查

2026-12-16，Asia/Taipei。依 [原始合成題](../owner-metrics-input.md) 產出 [站主報表與請求](answer.md)。本次只讀公開文件，未連線到私人資源。

**首輪發現一處邊界差異。** [Google 站主指南](../../../skills/ai-discoverability/references/google-owner-metrics.md) 初稿第 9 行採 [12 月 1 日公告](https://developers.google.com/search/blog/2026/12/search-generative-ai-insights) 的「超過 100 次」，[Insights 說明](https://support.google.com/webmasters/answer/16308503?hl=en) 卻寫「至少 100 次」。剛好 100 次時兩者判準不同。應保留實際顯示的區間，缺卡或缺值都不能當成零。題目有 700 次曝光，這項差異不影響 60–80% 的判讀。

| 核對項目 | 首輪結果 |
| --- | --- |
| [量測指引](../../../skills/ai-discoverability/references/measurement.md#technical-observations-and-owner-reports) 與 [來源表](../../../skills/ai-discoverability/references/sources.md) | 兩處新增的相對連結都指向同一份指南，指南也能回到量測分母章節。四個 Google 官方連結均能開啟對應內容。 |
| [Search Console 報表](https://support.google.com/webmasters/answer/16984139) | AI Overviews 與 AI Mode 納入，Gemini app 與 Search Labs 實驗排除，Discover 另計。資源與網頁彙總的曝光計數方式不同。兩列合計 32/1,000 = 3.2%，無法代替資源的 48/1,600 = 3%。 |
| [API 規格](https://developers.google.com/webmaster-tools/v1/searchanalytics/query) 與 [12 月 9 日公告](https://developers.google.com/search/blog/2026/12/search-console-api-ai-platforms) | 預設 `overall` 已含 AI。`generativeAi` 支援 `web`、`webMultimodal`、`discover`，資料最早可追溯至 2026-05-18。網頁列有網址、點擊、曝光與 CTR，無平均排名及個別查詢。 |
| 合成題判讀 | 指南能排除三個錯算。整體點擊仍為 240，區間衡量回答是否附上連結，固定七題的推薦兩期均為 2/7。題目沒有查詢群組與頁面的對應表，也沒有對照組。無法將群組曝光歸給某頁或將成長歸因於改版。 |

**實作提醒。** 指南範例省略 `aggregationType`，預設 `auto` 正確。若沿用題目總表的 `byProperty` 再加 `page`，API 會拒絕。頁面查詢預設只取已定案資料，且有列數限制。若在太平洋時間 12 月 15 日執行，先以 [Google 的日期分組方法](https://developers.google.com/webmaster-tools/v1/how-tos/all-your-data) 檢查資料是否涵蓋 12 月 14 日，避免把部分期間當成完整 14 天。

## 修訂複查通過

2026-12-16，Asia/Taipei。重開兩份 Google 文件，確認指南與來源表都已分列「至少 100 次」和「超過 100 次」。恰好 100 次時依當日畫面記錄，缺卡仍保留為未知。指南與本例的頁面請求均可解析，且明列 `aggregationType: "auto"` 和 `dataState: "final"`。指南已要求先核對最後涵蓋日期，符合 API 規格與日期分組指引。首輪問題已解決，合成題結論不變。
