# AI Discoverability 公開版獨立驗收

**changes_requested**

**a85a36c4 的安裝及主要功能通過。乾淨下載的歷史重播會因缺少相鄰專案文件而中止，三道發布測試通過兩道。** 在另一份相同版本備妥該份公開文件後，原程式可完整重播 20 組紀錄。

## 阻擋發布的重現步驟

1. 下載 [GitHub 公開版](https://github.com/susuky/ai-discoverability/tree/a85a36c4f204caa9eeb678a6eb1d23f52400e11b) 到沒有相鄰 productive-ui 專案的資料夾。驗收採用 commands/public.sh 解壓到 public-tree。
2. 進入目錄，執行 `python3 examples/independent-review/recheck/replay.py`。預期從公開資料重播 20 組既有 run。實際在第 20 行讀取 `../productive-ui/WORKING_PLAN.md` 時拋出 FileNotFoundError，退出碼 1。[錯誤原文](actual/public/replay.stderr)。
3. 用安裝器下載的同版本副本進行對照。在其上一層備妥 [公開的共同計畫](https://github.com/susuky/productive-ui/blob/main/WORKING_PLAN.md)，再跑原命令，退出碼 0。14 個搜尋字串、6 個 AI 問題與原計畫一致，20 組匯入試次均與原觀察一致。[對照輸出](actual/with-plan/replay.stdout)。
4. 修正後驗收條件為單獨下載公開專案，在無相鄰專案的情況下完成同一批離線重播，並把此命令加到既有的公開檢查流程。

## 公開安裝與三道測試

在空白目錄 clean-install 執行 README 的 `npx skills add susuky/ai-discoverability --skill ai-discoverability -a codex`。環境為 Node 24.15.0、npm 11.12.1、skills 1.10.1、Python 3.12.12。選 Project、確認安裝，安裝器顯示完成後中止額外的 find-skills 安裝提示，未安裝其他技能。安裝前後的遠端 main 與安裝器實際取回的 Git 版本相同。安裝目錄 .agents/skills/ai-discoverability 中 14 個檔案與指定公開版本逐檔一致。README 內建 prepare 產出四個未觀測試次。

| 項目 | 實測 | 證據 |
| --- | --- | --- |
| 指定版本 | a85a36c4f204caa9eeb678a6eb1d23f52400e11b | [安裝記錄](actual/public/install-transcript.txt)、[版本](actual/public/installer-revision.txt)、[檔案清單](actual/public/installed.txt) |
| 單元測試 | 90 項通過，17.978 秒 | [原始輸出](actual/public/unittest.stderr) |
| HTTP 範例 | 修正前 fix 4、review 4、error 2，修正後皆為 0 | [原始輸出](actual/public/benchmark.stdout) |
| 乾淨目錄重播 | 退出碼 1 | [三項命令](actual/public/commands.jsonl)、[結果](actual/public/gates.json) |

## 自訂的英語與繁中題庫

先閱讀操作規格，自擬雙語印刷排版工具 Fold／摺頁。完成 [獨立初判](first-findings.md) 後才查閱既有重播內容。所有本輪回答及搜尋結果均為人工合成。使用 23 組單題分類、21 個 AI 試次、4 個搜尋試次、15 個來源對照。凍結版與從 GitHub 實際安裝的版本，各通過 146 項核對。兩次的 report、sources 及逐項比較結果一致。

| 群組 | 收錄 | 可用 | 確認推薦 | Top 3 | Top 5 |
| --- | ---: | ---: | ---: | ---: | ---: |
| 英語 task | 11 | 9 | 4/9 | 1/7 | 2/6 |
| 繁中 task | 3 | 1 | 1/1 | 未知，分母 0 | 未知，分母 0 |
| 繁中 category | 1 | 0 | 未知，分母 0 | 未知，分母 0 | 未知，分母 0 |
| 英語搜尋 | 4 | 4 | — | 1/4 | 2/3 |

- 完整題意為印刷折線或摺頁實物時標記 common。將印刷檔匯入 Fold、混用品牌及普通詞、明列官網或 owner/repo 則歸入 branded。故意遺漏分類與誤放非品牌組的對照都依預期遭拒。題文逐字保留，填答用文件未帶出分類。官網 HTTP 變體及緊貼中文的官網、獨立 owner/repo 都辨識成功。側域、旁支路徑和外站含相同 owner/repo 的路徑皆放行。
- 在原答、inline 及來源面板分別提供真的 guide 可確認。只有 root、旁支網址、事後補入或僅在 checked_url、checkedUrl、verificationUrl、response_url 出現的網址，目標與競品均為 unresolved_url，未進入重複網址。無網址的 Fold、摺頁是 unresolved_name，Glass Corners 是 other 且 URL 為 null。
- 部分排序第一名同時命中兩個 cutoff，前兩名未命中兩項未知，排到三名仍未命中只計 Top 3 的缺席，第四名命中 Top 5。英文引用率 3/9、支持答案 1/8、精確率 1/2、覆核率 2/3。已存 AI 和搜尋 run 可重新 prepare，題目與分類不變，試次歸零。
- [公開 Recall](https://susuky.github.io/productive-ui/apps/recall/) 回傳 200。自動推測地圖 404，JSON 為 null，Markdown 為 unknown。指定 [專案地圖](https://susuky.github.io/productive-ui/sitemap.xml) 後回傳 200，JSON 為 true，Markdown 為 yes。公開頁面及 french.csv 均為 200，主張、來源連結與「le sentier,小徑」均可定位。
- 首輪自建核對器有兩筆錯誤，用完整題庫比對經 --kind 選取的子集。修正為依照原始題庫的 AI 及搜尋條目分別比對後全數通過。[首輪核對](actual/local/comparisons-before-scope.json) 和 [原始核對器](commands/check-before-scope.py) 保留。

## 重跑與取證

[原始題庫](inputs/suite.json)、[合成回答](inputs/answers-ai.json)、[來源邊界](inputs/answers-edges.json)、[預期分母](expected/rates.json)、[預期身分](expected/identity.json)、[逐筆核對](actual/public/comparisons.json)、[報告](actual/public/report.md)、[來源](actual/public/sources.md)、[推測地圖](actual/public/audit-guessed.md)、[指定地圖](actual/public/audit-explicit.md)。

從保留的安裝目錄重跑，請在驗收資料夾使用一個尚未存在的輸出名稱。

```bash
export TMPDIR="$PWD/tmp" PYTHONDONTWRITEBYTECODE=1 RUN_LABEL=rerun SKILL_DIR=clean-install/.agents/skills/ai-discoverability
for step in prepare analyze edges audit check gates; do python3 "commands/$step.py"; done
```

初次安裝與下載的命令見 commands/install.sh、commands/public.sh。對照組命令見 commands/with-plan.sh。所有自建檔案均置於 .work/joint-release-gate 下。執行已結束，無常駐服務。
