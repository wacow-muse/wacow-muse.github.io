# Muse 教學文件

放在 GitHub Pages 站點的 `muse/` 資料夾，公開網址：https://muse.ctrla.me/muse/

## 檔案命名規則（後續課程沿用）

- 課程目錄：`muse/index.html`
- 第一課：`muse/lesson-01-getting-started.html`
- 第二課：`muse/lesson-02-github-first-page.html`；應用範例：`muse/demo-housing-map.html`
- 第三課：`muse/lesson-03-auto-service.html`；DEMO 影片：`muse/assets/lesson-03-demo-4x.mp4`
- 之後依序 `lesson-04-...`、`lesson-05-...`

新增一課時：建立新的 `lesson-XX-*.html`，並更新 `muse/index.html` 把該課從「敬請期待」改成連結。

## 統一版面

參考 [zarazhangrui/frontend-slides](https://github.com/zarazhangrui/frontend-slides) 的作法：

- 單一 HTML 檔案，CSS/JS 全部 inline，零依賴、不用 build
- 16:9 投影片版面，手機自動改為直式捲動
- 藍色專業風格（Blue Professional 方向）：深藍 `#0b3fa8`、主藍 `#1457d9`、橘色點綴 `#ff8a3d`、淺藍底 `#f7faff`
- 每頁固定結構：kicker 小標 → 大標題 → 內容卡片／步驟／範例指令框 → 頁尾（課程名＋頁碼）
- 翻頁：方向鍵、空白鍵、上一頁／下一頁按鈕、手機滑動；頂部進度條與頁碼計數
- 列印時每頁自動分頁

## 課程清單

1. **第一課**（lesson-01-getting-started.html）：申請介紹 muse.ai、查看點數／用量、隱私教學、申請 Muse Mail、第一次寄信、測試任務（工作日 17:35 下班打卡 email 提醒）
2. **第二課**（lesson-02-github-first-page.html）：把想法即時具現化的成果表達、用 Muse 申請 GitHub、放上第一個頁面（GitHub Pages／自訂網域），房屋代銷應用範例（區域行情、周邊美食、Google Map 互動、Open Data），互動範例頁 demo-housing-map.html（板橋生活圈），並附送花動畫頁（../iloveyou.html）實際截圖作為生活範例
3. **第三課**（lesson-03-auto-service.html）：只會打字也可以——受眾為不太懂電腦的人，由簡到繁：先 WhatsApp 綁定（手機叫 Muse 訂位／點餐／候位 QR Code 取號，給不想裝 App 的人）、再自動填表（安裝 Chrome 擴充、分享分頁、請假等表單送出前確認）、再監視應用（以售後服務為例，監視 Chrome 後台自動作業、有狀況 WhatsApp 聯絡，附 4 倍速 DEMO 影片 assets/lesson-03-demo-4x.mp4），最後加強說明客服系統如何一步一步做出來（Muse 生成工作提示詞、提交 VS Code、放知識庫、自動化測試找 bug、修正上線）
