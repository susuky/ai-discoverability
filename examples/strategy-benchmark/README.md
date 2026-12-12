# 曝光策略 Skill 的陌生任務比較

**第一輪候選版未達品質門檻：對正式版 0/3，對未安裝 Skill 1/3。** 九份首輪成品、完整匿名判決及產品失敗均保留。[原始結果](results.json) · [預先登錄](protocol.json) · [身分揭露](identity-reveal.json)

模型固定 `gpt-6.3-astra`、`max`。三種陌生產品情境，各由正式版、候選版及無 Skill 的新代理完成一次實作。每次目標 600 工作秒；實際起訖、工具等待、介入及作者檢查保存在 [first/](first/)。Host 未提供 Token 與成本，保持 null。

## 獨立觀察

| 情境 | 匿名排序揭露後 | 實際區分方案的結果 |
|---|---|---|
| Fairshare，同名分帳工具 | 正式版 ＞ 候選版 ＞ 無 Skill | 正式版把折扣算式接到使用者自己的帳單；候選版的同輸入競品操作證據完整，並修好手機定位頁離線重整，但第二份驗算樣本需自行下載、匯入。 |
| 面積教材 | 正式版 ＞ 無 Skill ＞ 候選版 | 正式版三個課堂目標各有切法、時間與證據，並提醒梯形第二刀須重新選 Cut。候選版的第一題有引導，另外兩題的教學連接較弱。 |
| 字幕工具 | 正式版 ＞ 無 Skill ＞ 候選版 | 正式版提供真正提早的字幕，修正後能對齊原聲並下載 SRT/VTT。候選版及無 Skill 的新回放頁在首次直接選檔時重疊兩軌，影響時間判讀。 |

Fairshare 兩個前位版本同為 22 分，評審以可查證自己的帳單決定順序。字幕候選與無 Skill 在來源複核後同為 20 分，評審依操作指引及實際回放差異維持原順序。分數、排序與比較理由各自保留，沒有把同分改寫成數字差距。

三個情境都完成核心輸出門檻。評審另外保留實際使用問題，將其反映在策略與實作品質判斷中。162 份幾何 PDF、127 份分帳 CSV、字幕在另一播放器的結果，以及首次直接上傳時的雙軌錯誤，都可回到原始檔。

## 完整證據與重播

大型瀏覽器證據和產品放在共同 Productive UI 研究目錄，保留原始匿名網站、輸入、下載、截圖和程式：

- [Fairshare：匿名判決、127 份 CSV、競品重播及離線結果](https://github.com/susuky/productive-ui/tree/main/research/discoverability/strategy-round-1/fairshare-identity)
- [面積教材：三圖形切拼、教學流程與 PDF](https://github.com/susuky/productive-ui/tree/main/research/discoverability/strategy-round-1/area-teaching)
- [字幕工具：實際校時、檔案轉移及兩種播放器](https://github.com/susuky/productive-ui/tree/main/research/discoverability/strategy-round-1/subtitle-launch)

每個資料夾的 `review/review.md` 提供可寫副本的重播方式。主代理只在所有首次匿名判決保存後讀取版本對照；面積與字幕另存 `final-assessment.json`，記錄來源複核後的分數，排序均未變。建構者未取得隱藏規格或評審程式。

[原始輸入](inputs/)與[第一候選指令及工具](guide-candidate/GUIDE.md)均保留。檔名 GUIDE.md 避免研究副本被當成正式安裝入口。正式版使用登錄中的 Git 版本。

## 由失敗進入下一輪

三份候選都有實際競品研究。需要改善的具體問題，是如何讓研究發現進入訪客真正要完成的決策與操作，而不是只放在作者報告或固定樣本裡。

主代理已把有實際價值的方案整合回三個產品，保留原始成品與判決。字幕新增 SRT、提早字幕練習與可讀原始碼；分帳新增隨自己帳單變化的算式；教材新增三個課堂目標及各自的題目與解答。雙軌與離線定位頁的問題另有重現、修正及重新測試；整合版本再交由新的 Reviewer 驗收。

[第二輪](second/protocol.json)改用三個不同產品，固定新輸入、相同模型與推理程度，重新比較正式版、新候選版與無 Skill。原輪的 0/3 和 1/3 始終留在本頁及結果資料中。

[第二候選的根因分析、事前推導與公開首交重播](second/rebuild/README.md)保留九份首交的重新操作、原始來源與可推翻的策略預期。
