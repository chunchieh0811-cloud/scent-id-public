# SID 核心生產環境凍結架構標準書 (Freeze v1)

---

# 一、核心架構三大原則 (Core Philosophy)

## 1. Single Source of Truth（單一真實來源）

- 核心定義：
  整個系統有且僅有一份真正有效的 SID 真實資料。

- 唯一真相路徑：

```text
D:\Scent-ID\registry\data\scent_registry.json
```

- 動態分流：

以下所有資料皆屬於臨時狀態：

```text
sandbox/
logs/
cache/
compiled/
output.jsonl
temp/
```

禁止直接覆蓋或污染正式 registry。

---

## 2. Frozen Core Architecture（凍結核心）

### 永久凍結區（不可修改）

```text
SID encoding
18D coordinate mapping
Canonical schema
Hash rules
Verify rules
Resolve rules
```

---

### 可擴展外圍（允許新增）

```text
plugin/
adapter/
gateway/
api/
billing/
```

---

### 核心價值

確保：

:contentReference[oaicite:0]{index=0}

同樣輸入永遠得到同樣結果。

防止 AI 自我迭代造成：

```text
State Corruption
```

---

## 3. API Isolation（API 隔離）

將：

```text
generate
verify
resolve
anchor
billing
```

完全拆分成獨立端點。

---

任何外部服務失敗：

- 不可 rollback registry
- 不可污染 canonical truth
- 不可修改 SID 主資料

---

# 二、成功判定數學模型 (Success Criteria Formulas)

系統成功不再等於：

```text
HTTP 200
```

而是必須同時滿足以下五大條件。

---

## 1. 總體成功度公式

:contentReference[oaicite:1]{index=1}

只有五項全部成立：

```text
overall success = 1
```

---

## 2. Deterministic（確定性）

:contentReference[oaicite:2]{index=2}

若：

```text
f(x1)==f(x2)
```

則：

```text
D = 1
```

否則：

```text
D = 0
```

代表系統存在污染風險。

---

## 3. Immutable（不可變）

:contentReference[oaicite:3]{index=3}

SID 一旦生成後：

```text
cannot mutate
```

---

## 4. Registry Safety（註冊表安全）

:contentReference[oaicite:4]{index=4}

任何 API 錯誤：

不得修改 registry。

---

## 5. Replayable Proof（可重現證明）

:contentReference[oaicite:5]{index=5}

任何時間重新 verify：

都必須得到相同 proof。

---

## 6. Canonical Hash（標準雜湊）

:contentReference[oaicite:6]{index=6}

---

### Registry 寫入鐵律

只有：

```text
verify == success
AND
schema == canonical
AND
hash == deterministic
```

才能：

```text
write registry
```

否則：

```text
reject commit
```

---

# 三、實體目錄真相圖 (Physical Directory Tree)

```text
D:\Scent-ID
├── archive
│   ├── 01_AI_Conversations
│   ├── 02_System_Garbage_Collapsed
│   ├── CLOUD_Layer
│   ├── CORE_Layer
│   │   └── SECRET_Vault
│   ├── GATE_Layer
│   │   └── BLACK_BOX
│   └── PLUG_Layer
├── core
├── INBOX
├── legacy
├── runtime
├── ssot
├── migration_log.txt
└── PROJECT_INDEX.md
```

---

# 四、核心控制自動化指令集 (Automation Scripts)

## 1. Freeze Protection（核心凍結保護）

```powershell
# ============================================================
# Scent-ID Freeze Protection Script
# ============================================================

$Registry = "D:\Scent-ID\registry\data\scent_registry.json"
$BackupDir = "D:\Scent-ID\backup"
$Timestamp = Get-Date -Format "yyyyMMdd_HHmmss"

# 建立防禦性備份
if (-not (Test-Path $BackupDir)) {

    New-Item -ItemType Directory -Path $BackupDir -Force | Out-Null

}

if (Test-Path $Registry) {

    Copy-Item $Registry "$BackupDir\scent_registry_$Timestamp.json" -Force

    Write-Host "[OK] Registry backup completed." -ForegroundColor Green

    # 讀取 registry
    $data = Get-Content $Registry -Raw

    # UTF8 bytes
    $bytes = [System.Text.Encoding]::UTF8.GetBytes($data)

    # SHA256
    $sha256 = [System.Security.Cryptography.SHA256]::Create()

    $hashBytes = $sha256.ComputeHash($bytes)

    $hash = [BitConverter]::ToString($hashBytes) -replace "-", ""

    Write-Host ""
    Write-Host "===== SID CANONICAL HASH =====" -ForegroundColor Cyan
    Write-Host $hash
    Write-Host "================================" -ForegroundColor Cyan

    # Registry 設定唯讀
    attrib +R $Registry

    Write-Host "[FROZEN] Registry locked as read-only." -ForegroundColor Yellow

}
else {

    Write-Host "[WARN] Registry file not found." -ForegroundColor Red

}
```

---

## 2. Verify Isolation（獨立驗證安全閥門）

```powershell
# ============================================================
# SID Verify Isolation Script
# ============================================================

$Registry = "D:\Scent-ID\registry\data\scent_registry.json"

try {

    if (-not (Test-Path $Registry)) {

        throw "Registry file missing."

    }

    $data = Get-Content $Registry -Raw

    if ($data.Length -lt 10) {

        throw "Registry corrupted."

    }

    Write-Host "[VERIFY SUCCESS]" -ForegroundColor Green

}
catch {

    Write-Host "[VERIFY FAILED]" -ForegroundColor Red

    Write-Host $_ -ForegroundColor Red

    # IMPORTANT:
    # 絕對禁止在這裡修改 registry

}
```

---

# 五、最終核心原則

```text
Core never changes.
Everything extends outside.
```

---

# 六、最終架構目的

這份 Freeze v1 的真正目的：

不是建立普通 API。

而是建立：

```text
Deterministic Scent Infrastructure
```

避免：

- AI 自我污染
- registry rollback
- verify mismatch
- canonical corruption
- runtime mutation

並建立：

```text
Scent-ID Operating Standard Layer
```

作為未來所有 AI、Gateway、Cloud Worker、Plugin 的最高真相層。