# Scent-ID 物理結構與收斂協議 (SSOT)

## 1. 一個入口 (Single Entry)
- 根目錄：D:\Scent-ID\
- 唯一真相文件：D:\Scent-ID\PROJECT_INDEX.md
- 變更追蹤日誌：D:\Scent-ID\migration_log.txt

## 2. 一個執行流 (Execution Flow)
- AI 必須嚴格遵守「分層指令輸出」格式。
- 禁止給予片段程式碼，必須輸出可直接覆蓋的「完整全文」。
- 嚴禁任何概念性說明或「自行修改」等模糊指令。

## 3. 一個鎖定規則 (Locking Rule)
- 核心鎖定：D:\Scent-ID\core\ 僅限讀取，AI 禁止寫入或修改。
- 物理邊界：僅限操作以下 14 個目錄，禁止建立任何版本化標籤（如 v38/v39）。
  [archive, automation, brand, business, core, governance, legacy, legal, pitch, protocol, registry, runtime, sdk, SNAPSHOT]

## 4. 記憶校準 (Self-Correction)
- 當 AI 格式漂移時，使用者貼出此文件，AI 必須立即回歸本格式。