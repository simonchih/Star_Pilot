# Star_Pilot — Ren'Py 8.5.3 升級紀錄

本專案已使用本機 Ren'Py 8.5.3.26051504 編譯並執行驗證。從 SDK 啟動器選取 `Star_Pilot` 即可啟動。

## 已完成

- 啟動器顯示名稱、遊戲名稱、視窗標題、執行檔名稱設為 `Star_Pilot`，版本為 1.0。
- 保留原本 800×600 畫面、中文內容、人物與介面風格。
- 更新對話、輸入、選單、NVL 與確認畫面的參數及資料存取方式。
- 對話插值改成 `[variable]`，玩家姓名使用動態 Character；年份輸入限制為數字。
- 將 Python 2 的整數除法行為明確改成 `//`，圖片縮放改用 Transform。
- 從 `game/data.rpa` 找到並解出 33 張圖片，包括未被腳本使用的素材；與原有 24 張合計 57 張，全在 `game/images`。
- 同時解出兩首 MP3 至 `game`，並停用封存檔載入。原始 `data.rpa` 保留作備份，發佈時排除。
- 所有圖片引用改為明確的 `images/` 路徑。

## 驗證

`test-results.txt`：自動測試通過，9 項斷言，涵蓋所有圖片解碼、主選單、偏好設定、開場、姓名與年份輸入、遊戲選單、存檔與讀檔，以及送回地球的拖曳操作。

`screenshots/`：已檢視主選單及開場對話截圖。

`lint.txt`：沒有專案腳本錯誤；保留原始主題所使用的 SDK 內建 `00themes.rpy` 仍有舊式圖片操作提示。測試沒有遍歷每個隨機劇情組合。

`assets.json`：封存檔所有 35 項資源的原始名稱、輸出路徑、大小與 SHA-256。`tools/extract_assets.py` 可重新驗證／解出原封存檔，遇到與現有檔案不同的內容會停止，避免覆蓋編輯。

此目錄內的 `script.rpy`、`screens.rpy`、`options.rpy` 與 `project.json` 是修改前備份。舊存檔目錄識別保留為 `Star Pilot-1310264650`，未刪除既有存檔，但不保證 Ren'Py 6 時代的存檔可在新引擎載入。測試使用獨立的 `migration/test-saves`。

## 重跑驗證（在專案目錄執行 PowerShell）

```powershell
$env:RENPY_PATH_TO_SAVES = "$PWD\migration\test-saves"
& ..\lib\py3-windows-x86_64\python.exe ..\renpy.py . lint
& ..\lib\py3-windows-x86_64\python.exe ..\renpy.py . test migration_smoke --report-detailed --overwrite-screenshots
```

測試腳本、工具與本紀錄目錄均已排除於遊戲發佈包。
