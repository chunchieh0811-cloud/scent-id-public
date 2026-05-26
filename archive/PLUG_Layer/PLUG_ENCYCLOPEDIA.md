# Scent-ID 插頭擴展層百科全書 (PLUG)

## 一、 Scent-ID v38.0 核心運算公式集 (A-Z 字典核心骨架)
外圍 AI 在協助編寫 `G_Execution` 模組中的 `ScentCoreEngine` 時，必須遵循以下黑盒子公式邏輯（嚴禁在代碼中寫死具體數值，數據必須由外部加密文件載入）：

### 1. 空間定位公式 (Spatial Positioning)
$$D_{\text{vector}} = \sqrt{\sum_{i=1}^{18} (V_i - Z_i)^2}$$
* $V_i$：18 個維度權重。
* $Z_i$：絕對 0 度基準（系統常數）。
* 用途：判定氣味在 `S1_Foundation` 中的物理穩定性與歐幾里得距離。

### 2. 視覺-物理映射公式 (Visual-Physical Mapping)
$$H, S, V = f_{\text{mapping}}\left(\sum_{i=1}^{6} V_{\text{flash}}, \sum_{i=7}^{12} V_{\text{heart}}\right)$$
* 邏輯：前 6 維度（揮發區）決定明度 (Value)，中 6 維度（核心區）決定色相 (Hue) —— 角度座標 ($\theta$) 與飽和度 (S) —— 徑向座標 ($r$)。
* 鎖定：若計算結果不符合安全鎖定區間（如：Hue 45°-52°），系統判定資產非法。

### 3. 混合主權公式 (Blending Sovereignty)
$$V_{\text{final}} = \frac{\sum (V_{\text{asset}} \times \alpha_{\text{asset}} \times P_{\text{purity}})}{\sum (\alpha_{\text{asset}})}$$
* $\alpha$：Alpha 融合係數（如 N5 的 0.98，作為第四維度深度）。
* $P$：物體來源純度。
* 用途：確保具備「高 Alpha」與「高純度」的物體在混合時佔據主導地位，防範誤差偏移。

## 二、 八大語義化模組樹狀結構基準 (The 8-Pillar Tree)
所有正式模組採雙層制（`current/` 存放現行公式，`archive/` 存放歷史版本供回滾），結構代號為：
1. **C_Constitution (治理)**：存放系統規範、18 維 DNA 權重定義與核心法律。
2. **P_Provenance (溯源)**：紀錄氣味身分的產生過程，包含 API 生成的 scent_data。
3. **S_Standard (界面)**：存放技術規格、API 通訊協定（如 OAS 3.1、S3_DataModel）。
4. **L_Laboratory (實驗)**：用於測試黑盒子公式與模擬數據。
5. **G_Execution (執行)**：黑盒子所在地。負責運行 Registry API 與數據運算。
6. **W_Publication (發布)**：存放對外展示的數位資產（如 Scent-ID 證書）。
7. **M_Interface (市場/界面)**：系統與使用者互動的 UI/UX 設計規範。
8. **A_Application (應用)**：具體的應用端程式（如手機 App 對接邏輯）。
