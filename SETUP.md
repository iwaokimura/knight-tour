# Knight Tour Project - セットアップと実行ガイド

## プロジェクト概要

このプロジェクトは、チェスのナイト（騎士）が一般化されたボード上のすべてのセルを訪問できるかどうかを検証するプログラムです。Google OR-Toolsを使用して、制約満足問題として定式化し、すべての解を列挙します。

## 機能

- **カスタマイズ可能な移動パターン**：標準L字移動に加えて、任意のパターンを定義可能
- **2つの動作モード**：
  - **ハミルトン経路モード**：各セルを正確に1回訪問
  - **一般経路モード**：セルを複数回訪問可能
- **完全な解の列挙**：OR-Toolsを使用してすべての有効な経路を検出
- **可視化**：ASCIIボードに経路を数値で表示
- **柔軟なボードサイズ**：任意の矩形ボードに対応

## セットアップ手順

### 1. 前提条件

```bash
# Python 3.10以上がインストール済みか確認
python --version
# または
python3 --version

# uvがインストール済みか確認
uv --version
# なければインストール
pip install uv
```

### 2. プロジェクトディレクトリの構成

```
knight_tour/
├── pyproject.toml
├── README.md
├── SETUP.md (このファイル)
├── src/
│   └── knight_tour/
│       ├── __init__.py
│       ├── board.py
│       ├── knight.py
│       ├── solver.py
│       ├── main.py
│       └── visualizer.py (オプション)
└── tests/
    ├── __init__.py
    └── test_knight_tour.py
```

### 3. プロジェクトのセットアップ

```bash
# プロジェクトディレクトリに移動
cd knight_tour

# 仮想環境を作成し、依存関係をインストール
uv sync

# 仮想環境を有効化（オプション、uvはデフォルトで処理）
source .venv/bin/activate  # Unix/macOS
# または
.venv\Scripts\activate  # Windows
```

### 4. 依存関係のインストール確認

```bash
# インストール状態を確認
uv pip list

# Google OR-Toolsが正しくインストールされているか確認
python -c "from ortools.sat.python import cp_model; print('OR-Tools OK')"
```

## 実行方法

### 基本的な使用方法

```bash
# 8x5ボード、ハミルトン経路、標準ナイト移動
uv run knight-tour --rows 8 --cols 5

# 5x5ボード
uv run knight-tour --rows 5 --cols 5

# セルを複数回訪問可能に
uv run knight-tour --rows 8 --cols 5 --allow-revisit

# 詳細出力
uv run knight-tour --rows 5 --cols 5 --verbose

# 見つかる解の数を制限
uv run knight-tour --rows 6 --cols 6 --max-solutions 10
```

### 移動パターンのカスタマイズ

```bash
# プリセット（standard, extended, wazir, camel）
uv run knight-tour --rows 8 --cols 5 --moves-preset extended

# カスタムパターン
uv run knight-tour --rows 8 --cols 5 --moves "(2,1),(1,2),(2,-1),(1,-2),(-2,1),(-1,2),(-2,-1),(-1,-2)"
```

### テストの実行

```bash
# すべてのテストを実行
uv run pytest tests/ -v

# 特定のテストをロード
uv run pytest tests/test_knight_tour.py::TestBoard -v

# カバレッジレポート付きで実行
uv run pytest tests/ --cov=knight_tour -v
```

## Pythonスクリプトでの使用

```python
from src.knight_tour import Board, KnightTourSolver

# ボードを作成
board = Board(rows=8, cols=5)

# ソルバーを作成（ハミルトン経路モード）
solver = KnightTourSolver(
    board=board,
    move_pattern=None,  # 標準移動を使用
    allow_revisit=False
)

# すべての解を検出
solutions = solver.find_all_solutions(max_solutions=100)

# 結果を表示
print(f"Found {len(solutions)} solution(s)")
if solutions:
    print("First solution:")
    print(board.visualize(solutions[0]))
```

## トラブルシューティング

### ImportError: cannot import name 'cp_model'

```bash
# OR-Toolsを再インストール
uv pip uninstall ortools
uv pip install "ortools>=9.7.0"
```

### ModuleNotFoundError: No module named 'knight_tour'

```bash
# 正しいディレクトリ構成を確認
ls src/knight_tour/
# __init__.py, board.py, knight.py, solver.py, main.py が存在することを確認

# PYTHONPATHを設定（必要に応じて）
export PYTHONPATH="${PYTHONPATH}:$(pwd)/src"
```

### ソルバーがタイムアウト

大きなボード（8x8以上）でハミルトン経路を求めると計算時間が長くなります。

```bash
# 解の探索時間を短縮するには、max-solutions を低めに設定
uv run knight-tour --rows 8 --cols 8 --max-solutions 5

# または allow-revisit オプションで一般経路を探索
uv run knight-tour --rows 8 --cols 8 --allow-revisit
```

## プロジェクト構造の詳細

### board.py
- `Cell`: セルを表すデータクラス
- `Board`: ボード定義と操作（セルの取得、隣接セル探索など）

### knight.py
- `KnightMoves`: 移動パターンの定義とパースロジック
- プリセット：STANDARD_MOVES, EXTENDED_MOVES, WAZIR_MOVES, CAMEL_MOVES

### solver.py
- `KnightTourSolver`: OR-Toolsを使用した制約満足ソルバー
- `SolutionCollector`: コールバック機構で解を収集

### main.py
- CLIインターフェース
- 引数パース、入力検証、出力フォーマット

## 出力形式

```
Solution 1:
   0   1   2   3   4
   5   6   7   8   9
  10  11  12  13  14
  15  16  17  18  19
  20  21  22  23  24
  25  26  27  28  29
  30  31  32  33  34
  35  36  37  38  39
```

各数字はナイトがそのセルに到達した順序（ステップ数）を表します。

## パフォーマンス特性

| ボードサイズ | ハミルトン経路 | 一般経路 |
|-----------|------------|--------|
| 3×3      | < 1秒      | < 1秒   |
| 4×4      | < 5秒      | < 1秒   |
| 5×5      | 数秒～数分  | 数秒    |
| 8×5      | 数分～数十分| 数秒    |
| 6×6      | 非常に困難  | 数秒    |

## 高度な使用方法

### カスタム移動パターンの例

```bash
# ビショップ的な移動（対角線）
uv run knight-tour --rows 8 --cols 8 --moves "(1,1),(1,-1),(-1,1),(-1,-1)"

# ルック的な移動（直線）
uv run knight-tour --rows 8 --cols 8 --moves "(1,0),(-1,0),(0,1),(0,-1)"

# キング的な移動（1セル）
uv run knight-tour --rows 8 --cols 8 --moves "(1,0),(-1,0),(0,1),(0,-1),(1,1),(1,-1),(-1,1),(-1,-1)"
```

### API経由での詳細制御

```python
from src.knight_tour import Board, KnightTourSolver, KnightMoves

# カスタムボード
board = Board(7, 7)

# カスタム移動パターン
moves = KnightMoves.parse_moves_string("(3,1),(1,3)")

# ソルバー設定
solver = KnightTourSolver(
    board=board,
    move_pattern=moves,
    allow_revisit=True,
    verbose=True
)

# 可到達性チェック
if solver.check_reachability():
    solutions = solver.find_all_solutions()
    print(f"Found {len(solutions)} solution(s)")
else:
    print("All cells are not reachable")
```

## ライセンス

MIT License

## 参考資料

- [Google OR-Tools ドキュメント](https://developers.google.com/optimization)
- [ナイトツール問題 - Wikipedia](https://en.wikipedia.org/wiki/Knight%27s_tour)
- [制約充足問題](https://ja.wikipedia.org/wiki/制約充足問題)
