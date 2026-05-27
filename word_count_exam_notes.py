import sys

line_count = 0
word_count = 0
char_count = 0

if len(sys.argv) != 2:
    print("請正確附上檔案喔!")
    sys.exit()
try:
    with open(sys.argv[1], encoding="utf-8") as f:
        txt = f.read()

except FileNotFoundError:
    print("找不到檔案，請確認檔案名稱或路徑是否正確!")
    sys.exit()

line_count = len(txt.splitlines())
word_count = len(txt.split())
txt_s = txt.split("\n")
for char in txt_s:
    char_count += len(char)

print(word_count)


print(f"總行數:{line_count} 總字數:{word_count} 總字元數: {char_count}")
