## Word Count 自我考試練習紀錄

### 這次練習目標

練習自己不查詢不翻任何資料寫出一個簡單的文字統計程式，可以：

1. 從終端機接收檔案名稱
2. 開啟並讀取檔案
3. 統計行數、字數、字元數
4. 處理基本錯誤，例如沒給檔案、找不到檔案

---

### 目前學到的重點

#### 1. `sys.argv`

代表使用者在終端機輸入的檔案名稱。

例如：

```bash
python word_count.py test.txt
```

這時：

```python
sys.argv[1]  # test.txt
```

---

#### 2. `with open()` 可以安全讀檔

```python
with open(sys.argv[1], encoding="utf-8") as f:
    txt = f.read()
```

意思是：

```text
打開檔案 → 讀取內容 → 自動關閉檔案
```

---

#### 3. `txt.splitlines()` 用來算行數

```python
line_count = len(txt.splitlines())
```

---

#### 4. `txt.split()` 用來算字數

```python
word_count = len(txt.split())
```

`split()` 會用空白、換行、tab 來切字。

---

### 這次需要修正的問題

#### 1. 測試用輸出要刪掉

原本有：

```python
print(word_count)
```

這只是測試用，正式版應該刪掉。

---

#### 2. 要分清楚兩種字元數

如果想算「包含換行符號」的總字元數：

```python
char_count = len(txt)
```

如果想算「不包含換行符號」的字元數：

```python
char_count = 0

for line in txt.splitlines():
    char_count += len(line)
```

這兩種都可以，但意思不同。

---

#### 3. 變數名稱要準確

如果寫：

```python
for char in txt:
```

`char` 才是一個字元。

如果寫：

```python
for line in txt.splitlines():
```

`line` 是一行文字，不是字元。

所以不要把一行文字命名成 `char`，容易讓自己誤會。

---

#### 4. 可以補上 `UnicodeDecodeError`

```python
except UnicodeDecodeError:
    print("檔案不是 UTF-8 編碼，請確認檔案編碼!")
    sys.exit(1)
```
這樣如果檔案不是 UTF-8，也可以友善提示。

---

### 本次結論

這次主要問題不是整體流程，而是細節：

1. 測試用 `print(word_count)` 要刪掉
2. `len(txt)` 可以直接算整份文字長度
3. 如果不想算換行符號，要用 `splitlines()` 後再加總每一行長度
4. 變數名稱要符合實際內容，避免把 `line` 誤叫成 `char`






## 本次自我檢討

這次靠自己重寫，已經能完成基本架構，代表我開始理解程式流程，而不是只是在記單行語法。

目前主要問題不是大方向，而是細節：

1.要刪掉測試用輸出
2.要分清楚字串迴圈拿出來的內容是甚麼
4.錯誤處理可以補上 UnicodeDecodeError
5.錯誤結束時可以用 sys.exit(1)
for char in txt 裡的 char 不是 char，而是 line

整體來說，這份程式已經可以算是一個基本可用的文字統計工具