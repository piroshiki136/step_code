# この問題で問う知識:
ファイル分けとimport、関数の作り方、returnの意味、偶数の見分け方。

# 解答一覧
- calc.py 問題1:
```py
def sub(a, b):
    return a - b
```
引き算をする関数なので a - b を返す。
- calc.py 問題2:
```py
def is_even(a):
    return a % 2 == 0
```
偶数かどうかを True/False で返す関数だから、a % 2 == 0 を使う。
- main.py 問題1:
```py
# ファイルの先頭で読み込む
from calc import sub

# TODOの下に書く
print(sub(3, 5))
```
calc から sub を import して、関数を使って結果を表示する。
- main.py 問題2:
```py
# ファイルの先頭で読み込む
from calc import is_even

# TODOの下に書く
print(is_even(4))
```
calc から is_even を import して、関数を使って結果を表示する。

# ディレクトリ内のファイルと役割
- calc.py
計算に使う関数をまとめたファイル。
- main.py
calc.py の関数を import して実行するファイル。

# 詳しい解説
この例題は「計算の関数を別ファイルに分けて使う」練習です。calc.py に計算の関数を集めて、main.py では使いたい関数だけを import して呼び出します。sub は引き算なので a - b を返せばOKです。is_even は「偶数なら True、偶数でなければ False」を返す関数です。a % 2 == 0 を使うと、2で割った余りが0かどうかが分かるので、偶数判定が簡単にできます。main.py では add と同じように sub と is_even を呼んで、print で結果を表示します。

# プログラム内で押さえるポイント
- 役割ごとに関数を分けると使い回しができる。
- import は使いたい関数名をそのまま書く。
- 偶数の判断は「2で割った余りが0か」で考える。
- 関数は return で答えを返す。
