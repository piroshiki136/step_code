# この問題で問う知識:
モジュール分割とimport、定数の利用、関数の使い分け。

# 解答一覧
- (1) W  
config.py に書かれている画面の幅 W を import する。
- (2) H  
config.py に書かれている画面の高さ H を import する。
- (3) FPS  
config.py に書かれているフレームレート FPS を import する。
- (4) SPAWN_MS  
config.py に書かれている生成間隔 SPAWN_MS を import する。
- (5) handle_events  
events.py に書かれている入力処理の関数 handle_events を import する。
- (6) spawn_drop  
rain_logic.py に書かれている雨粒生成の関数 spawn_drop を import する。
- (7) update_drops  
rain_logic.py に書かれている雨粒更新の関数 update_drops を import する。
- (8) filter_drops  
rain_logic.py に書かれている雨粒削除の関数 filter_drops を import する。
- (9) draw_screen  
draw.py に書かれている描画の関数 draw_screen を import する。

# ディレクトリ内のファイルと役割
- config.py  
画面サイズやFPS、生成間隔などの定数をまとめたファイル。
- events.py  
入力処理をまとめたファイル。
- rain_logic.py  
雨粒の生成・更新・削除の処理をまとめたファイル。
- draw.py  
描画処理をまとめたファイル。
- main.py  
各モジュールをimportして全体の流れを動かすファイル。

# 詳しい解説
この問題は、雨粒のプログラムを複数ファイルに分けたときに、必要な名前を正しく import できるかを確認します。画面サイズやFPSなどは config.py にまとめてあり、イベント処理は events.py、雨粒の生成・更新・削除は rain_logic.py、描画は draw.py にあります。main.py ではそれらを呼び出してループを動かします。

# プログラム内で押さえるポイント
- config.py の定数は「大文字」で統一されている。
- main.py は処理の流れだけを書き、詳細は各モジュールに分ける。
- import 名と実際の関数名を一致させる。
- 分割しても「入力→更新→描画」の順番は同じ。
