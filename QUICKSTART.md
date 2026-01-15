# Knight Tour Solver - クイックスタートガイド

**作成日:** 2026年1月15日
**言語:** Python 3.10+
**パッケージマネージャー:** uv
**外部ツール:** Google OR-Tools

## 30秒でスタート

```bash
# 1. プロジェクトフォルダに移動
cd knight_tour

# 2. 依存関係をインストール
uv sync

# 3. 実行！
uv run knight-tour --rows 8 --cols 5
```

## 出力例

```
======================================================================
Knight Tour Problem Solver
======================================================================
Board Size:        8 rows × 5 columns
Start Position:    (0, 0)
Mode:              Hamiltonian Path (each cell visited once)
Movement Pattern:  standard
Moves:             [(2, 1), (2, -1), (-2, 1), (-2, -1), (1, 2), (1, -2), (-1, 2), (-1, -2)]
Total Cells:       40
======================================================================

Searching for solutions...

Found 3 solution(s) in 2.34 seconds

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

## よく使う実行パターン

### 1. 異なるボードサイズ

```bash
# 小さいボード（早い）
uv run knight-tour --rows 4 --cols 4

# 標準ボード
uv run knight-tour --rows 8 --cols 8

# 長方形ボード
uv run knight-tour --rows 10 --cols 6
```

### 2. セル複数訪問モード

```bash
# 通常のハミルトン経路（各セル1回）
uv run knight-tour --rows 8 --cols 5

# 複数訪問許可（より多くの解）
uv run knight-tour --rows 8 --cols 5 --allow-revisit
```

### 3. 移動パターンの変更

```bash
# プリセット使用
uv run knight-tour --rows 8 --cols 8 --moves-preset wazir

# カスタムパターン（カメル）
uv run knight-tour --rows 8 --cols 8 --moves "(3,1),(3,-1),(1,3),(1,-3),(-3,1),(-3,-1),(-1,3),(-1,-3)"
```

### 4. 詳細表示

```bash
# 詳細ログ
uv run knight-tour --rows 5 --cols 5 --verbose

# 解の数を限定
uv run knight-tour --rows 6 --cols 6 --max-solutions 5

# 可視化なし（テストのみ）
uv run knight-tour --rows 8 --cols 5 --no-visualization
```

## Pythonコードでの使用

```python
from src.knight_tour import Board, KnightTourSolver, KnightMoves

# ボード作成
board = Board(8, 5)

# ソルバー作成
solver = KnightTourSolver(
    board=board,
    move_pattern=KnightMoves.STANDARD_MOVES,
    allow_revisit=False
)

# 解を検索
solutions = solver.find_all_solutions(max_solutions=10)

# 結果表示
print(f"Found {len(solutions)} solutions")
if solutions:
    print(board.visualize(solutions[0]))
```

## Jupyter/Google Colabでの使用

```python
# Colabの場合、最初にインストール
!pip install ortools

# コード
from knight_tour import Board, KnightTourSolver

board = Board(5, 5)
solver = KnightTourSolver(board)
solutions = solver.find_all_solutions()

print(f"Solutions found: {len(solutions)}")
if solutions:
    print(board.visualize(solutions[0]))
```

## テストの実行

```bash
# すべてのテスト
uv run pytest tests/

# 詳細表示
uv run pytest tests/ -v

# 特定のテスト
uv run pytest tests/test_knight_tour.py::TestBoard -v

# カバレッジ確認
uv run pytest tests/ --cov
```

## トラブルシューティング

### 問題: "command not found: uv"

**解決策:**
```bash
pip install uv
# または
curl -LsSf https://astral.sh/uv/install.sh | sh
```

### 問題: "ModuleNotFoundError: No module named 'ortools'"

**解決策:**
```bash
uv pip install "ortools>=9.7.0"
```

### 問題: ソルバーが遅い

**解決策:**
- より小さいボードでテスト（5×5まで）
- `--allow-revisit` で一般経路に切り替え
- `--max-solutions 1` で最初の解だけ取得

## 推奨される学習進行

### 初級（アルゴリズム理解）

```bash
# シンプルな小さいボード
uv run knight-tour --rows 3 --cols 3
uv run knight-tour --rows 4 --cols 4 --verbose
```

### 中級（拡張機能）

```bash
# 複数の解を見つける
uv run knight-tour --rows 5 --cols 5 --max-solutions 20

# 異なる移動パターン
uv run knight-tour --rows 6 --cols 6 --moves-preset camel
```

### 上級（カスタムコード）

```python
# カスタム移動パターン定義
from src.knight_tour import KnightMoves

custom_moves = KnightMoves.parse_moves_string("(1,1),(1,-1),(-1,1),(-1,-1)")

# 複雑なボード設定
from src.knight_tour import Board, KnightTourSolver

for rows in [3, 4, 5]:
    for cols in [3, 4, 5]:
        board = Board(rows, cols)
        solver = KnightTourSolver(board, move_pattern=custom_moves)
        if solver.check_reachability():
            sols = solver.find_all_solutions(max_solutions=1)
            print(f"{rows}x{cols}: {len(sols)} solution(s)")
```

## パフォーマンスヒント

| ボード | モード | 予想時間 | 推奨設定 |
|--------|--------|---------|--------|
| 3×3 | Hamiltonian | < 1秒 | 通常実行 |
| 4×4 | Hamiltonian | 1-2秒 | 通常実行 |
| 5×5 | Hamiltonian | 5-30秒 | `--max-solutions 5` |
| 6×6 | Hamiltonian | 1分+ | `--allow-revisit` 検討 |
| 8×8 | General | < 5秒 | `--allow-revisit` 推奨 |

## よくある質問

**Q: すべての解を見つけるには？**
```bash
uv run knight-tour --rows 5 --cols 5 --max-solutions 9999
```

**Q: カスタムボードサイズは？**
```bash
uv run knight-tour --rows 7 --cols 9
```

**Q: 別の開始位置は？**
現在は(0,0)に固定。将来の拡張で対応予定。

**Q: 出力をファイルに保存するには？**
```bash
uv run knight-tour --rows 5 --cols 5 > results.txt
```

**Q: Pythonスクリプトで使用するには？**
```python
import sys
sys.path.insert(0, 'src')
from knight_tour import Board, KnightTourSolver
# ... your code
```

## 参考リンク

- [プロジェクトフォルダ構成](SETUP.md)
- [詳細なアルゴリズム説明](ALGORITHM.md)
- [Google OR-Tools公式](https://developers.google.com/optimization)
- [uv パッケージマネージャー](https://github.com/astral-sh/uv)

## ファイル説明

| ファイル | 目的 |
|---------|------|
| `pyproject.toml` | プロジェクト設定、依存関係定義 |
| `README.md` | プロジェクト概要 |
| `SETUP.md` | セットアップガイド |
| `ALGORITHM.md` | アルゴリズム詳細 |
| `src/knight_tour/board.py` | ボード実装 |
| `src/knight_tour/knight.py` | 移動パターン定義 |
| `src/knight_tour/solver.py` | OR-Tools ソルバー |
| `src/knight_tour/main.py` | CLI インターフェース |
| `tests/test_knight_tour.py` | ユニットテスト |

---

**楽しいナイトツール探索を！** 🐴♞️

何か質問があれば、SETUP.md または ALGORITHM.md を参照してください。
