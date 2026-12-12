# 曝光策略 Skill：第二輪陌生產品比較

**修訂候選版對正式版及無 Skill 均取得 2／3 匿名偏好，三項候選功能門檻通過。** 本輪固定三個不同產品與九份首交；判決全部保存後才揭露身分。[完整結果](results.json) · [事前規格](protocol.json) · [身分揭露](identity-reveal.json) · [原始交付](first/)

| 情境 | 匿名順序揭露後 | 影響選擇的實際結果 |
|---|---|---|
| MEND 修理活動交班 | 候選版 U02 ＞ 正式版 U05 ＞ 無 Skill U07 | 候選版讓篩選後仍可回到草稿，匯入前能確認檔名、草稿所屬案件與歷史取代範圍；競品研究與新的接手流程相連。 |
| Frame Studio 裱框報價 | 候選版 U06 ＞ 正式版 U04 ＞ 無 Skill U03 | 候選版保留完整查詢結果、實際競品操作與接手驗算。新作 20×30 cm 的鋁框低反射玻璃報價為 NT$906，收件人改寬 25 cm 後為 NT$966；原案和圖片保存。 |
| Court Score 新產品首次公開 | 正式版 U01 ＞ 無 Skill U08 ＞ 候選版 U09 | 正式版把交班範例、來源及授權直接接到可用入口。候選版可檢查末球，但訪客缺少離線準備方法，唯一外部原始碼入口當時為 404。 |

三位全新 Reviewer 分別從原站、三個匿名版本開始操作，使用相同測試輸入及桌機、390 px、320 px 畫面。各自保存六項評分、完整操作及初次判決；三位建構者的條件對照在判決保存後才由主代理讀取。修復或整合後的產品另行驗收，初次交付未更動。

## 可重現的方法

模型及推理固定為 `gpt-6.3-astra`、`max`，各條件取得相同原始產品、普通需求、工具權限及約 600 工作秒的目標。原始起訖、實際工作秒數、作者測試、介入及首次失敗都保存在各份 `delivery.json`。Host 未提供實際 Token 與成本，欄位保持 `null`。

正式版使用預先登錄的 Git 版本；[第二候選完整指令](guide-candidate/GUIDE.md)與參考、工具在建構前固定。[事前根因研究](rebuild/README.md)保留第一輪重播及改法的推導。這次正式採用的 Skill 內容與受測候選一致。

完整匿名產品、查詢、競品來源、下載、畫面與重播程式：

- [MEND：草稿、歷史、篩選、CSV 與 HTML 交班](https://github.com/susuky/productive-ui/tree/main/research/discoverability/strategy-round-2/mend-handoff)
- [Frame Studio：報價、客戶 HTML、圖片及新裝置接手](https://github.com/susuky/productive-ui/tree/main/research/discoverability/strategy-round-2/frame-studio-quote)
- [Court Score：跨局、發球、改判及新手機接手](https://github.com/susuky/productive-ui/tree/main/research/discoverability/strategy-round-2/court-launch)

每個 `review/review.md` 指向自己的原始證據與可寫目錄重播方式。[匿名原判決](reviews/)與[公開結果](results.json)可直接重算 2 勝、0 平、1 負。執行 `python3 examples/strategy-benchmark/second/recompute.py` 即可由原判決與身分表重新核對結果及實際時間欄位。大型證據集中在共同研究 Repository，Skill 安裝只取用維護中的指令、參考與工具。

## 實驗帶回的改變

第一輪候選版對正式版 **0／3**、對無 Skill **1／3** 的[失敗結果](../README.md)完整保留。第二候選把研究重心移到訪客真正的選擇與操作：先找會影響決策的缺口，實際試用替代產品，將證據接到自己的輸入，再由新裝置或收件人完成後續工作。

MEND 的改善是讓未完成草稿在交班時可找到；Frame 的改善是讓收件人檢查及調整自己的報價。Court 的落敗顯示首次公開仍需把離線方法與當下可開啟的原始碼放到入口。維護中產品採用各情境實際最好的做法，Frame 保留衝突副本時重複人類可讀編號的問題另列為整合版的修正與重驗案例；整合版本交由新的 Reviewer 驗收。

各產品首次公開的基準與後續觀測見[冷啟動研究](../../cold-start/README.md)。曝光結果持續保留實際平台、觀察時間與分母。
