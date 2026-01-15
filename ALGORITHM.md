# Knight Tour Solver - 実装詳細とアルゴリズム

## 問題定式化

### 制約充足問題（CSP）として

ナイトツール問題を制約充足問題として定式化します：

**変数:**
- `position_to_step[cell]` ∈ {0, 1, ..., n-1}：セルが訪問されるステップ番号

**制約:**
1. **開始位置**：`position_to_step[(0,0)] = 0`
2. **ハミルトン経路（必須）**：すべてのセル位置は異なるステップに割り当てられる
3. **ナイト移動**：連続するステップ間の移動は有効なナイト移動でなければならない
4. **接続性**：すべてのセルが到達可能である

### 数学的表現

```
Minimize: (なし - 可能性判定問題)

Subject to:
  position_to_step[(0,0)] = 0
  ∀ cell_i, cell_j: position_to_step[cell_i] ≠ position_to_step[cell_j]  (Hamiltonian)
  ∀ step ∈ [0, n-2]:
    ∃ (cell_a, cell_b) ∈ valid_moves: 
      position_to_step[cell_a] = step ∧ position_to_step[cell_b] = step + 1
```

## OR-Tools実装

### CP-SAT ソルバーの利点

1. **効率的な探索**：最新のSATソルバー技術
2. **スケーラビリティ**：大規模問題にも対応
3. **完全性**：最適解またはすべての解を保証
4. **柔軟性**：複雑な制約をサポート

### 実装フロー

```python
from ortools.sat.python import cp_model

# 1. モデル作成
model = cp_model.CpModel()

# 2. 変数定義
position_to_step = {}
for cell in cells:
    position_to_step[cell] = model.NewIntVar(0, num_cells - 1, f"pos_{cell}")

# 3. 制約追加
model.Add(position_to_step[(0, 0)] == 0)  # 開始位置
model.AddAllDifferent(list(position_to_step.values()))  # ハミルトン制約

# 4. ナイト移動制約
for step in range(num_cells - 1):
    for cell in cells:
        neighbors = get_neighbors(cell, move_pattern)
        # step i から step i+1 への遷移を制約

# 5. ソルバー実行
solver = cp_model.CpSolver()
solution_collector = SolutionCollector(position_to_step)
solver.Solve(model, solution_collector)
```

## グラフ理論的アプローチ

### グラフ表現

**頂点（Vertices）:** ボード上のすべてのセル

**辺（Edges）:** 有効なナイト移動で接続されたセル対

**問題:** 開始頂点(0,0)から始まるハミルトンパスが存在するか？

### グラフの可到達性

すべてのセルが到達可能か事前チェック：

```python
def check_reachability(board, move_pattern):
    visited = set()
    queue = deque([(0, 0)])
    visited.add((0, 0))
    
    while queue:
        cell = queue.popleft()
        for neighbor in get_neighbors(cell, move_pattern):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)
    
    return len(visited) == board.rows * board.cols
```

**時間計算量：** O(n * m) ここで n,m はボードの寸法

## 移動パターンのカスタマイズ

### 標準パターン（チェスのナイト）

```
  -2 -1  0  1  2
2  .  .  .  .  .
1  .  X  .  X  .
0  .  .  N  .  .
-1 .  X  .  X  .
-2 .  .  .  .  .

移動: (±2, ±1), (±1, ±2)
方向数: 8
```

### 拡張パターン（より多くのセルへアクセス）

追加の直線移動：
- (3, 0), (0, 3) - より遠い直線移動
- 長方形ボードで有用

### フェアリーチェス駒

**ラクダ（Camel）:** (3, 1) タイプの移動
**ワジル（Wazir）:** (1, 0) 正交移動のみ

## ハミルトン経路 vs 一般経路

### ハミルトン経路モード

```
制約: AllDifferent(position_to_step)
難易度: NP完全
アプリケーション: グラフ理論, パズル
```

### 一般経路モード

```
制約: なし（セルの複数訪問を許可）
難易度: P（多項式時間で解ける）
アプリケーション: ロボットナビゲーション
```

## パフォーマンス分析

### 計算複雑度

| ボード | セル数 | ハミルトン | 一般経路 |
|--------|--------|----------|---------|
| 3×3    | 9      | O(9!)    | O(n³)   |
| 4×4    | 16     | O(16!)   | O(n³)   |
| 5×5    | 25     | O(25!)   | O(n³)   |
| 8×5    | 40     | O(40!)   | O(n³)   |

### OR-Toolsの最適化技術

1. **剪定（Pruning）**：不可能な部分探索を除外
2. **ドメイン縮小**：変数の定義域を段階的に縮小
3. **制約伝播（Constraint Propagation）**：制約から導出可能な情報を利用
4. **バックトラッキング**：矛盾時に前の状態に戻る

## メモリ効率

### 変数数

```
ハミルトン経路の場合:
  position_to_step: n変数（nはセル数）
  move_edges: O(n*k)変数（kは移動パターンサイズ）
  合計: O(n*k)変数
```

### 制約数

```
  開始位置制約: 1
  AllDifferent制約: 1
  ナイト移動制約: O(n*(n-1))
  合計: O(n²)制約
```

例：8×5ボード
- 変数：40 * 8 = 320
- 制約：約1600

## トレーニングと拡張

### 可能な拡張

1. **最短経路探索**：目的関数を追加して経路長を最小化
2. **複数起点/終点**：任意の位置から開始
3. **障害物対応**：特定セルを回避
4. **重み付き移動**：異なるコストの移動
5. **並列化**：複数のソルバーインスタンスで並列探索

### 学習用途

```python
# 初心者向け：小さいボードから始める
board = Board(3, 3)

# 中級者向け：異なる移動パターン
moves = KnightMoves.CAMEL_MOVES

# 上級者向け：複数の制約組み合わせ
solver = KnightTourSolver(
    board=Board(6, 6),
    move_pattern=custom_moves,
    allow_revisit=False,
    verbose=True
)
```

## 数学的背景

### ナイトツール問題の歴史

- 8×8チェス盤上で1000年以上前から研究
- オイラーが19世紀に一般化
- 完全な8×8解は1759年に発見

### 重要な定理

**Pósa-Hakimi定理**
あるグラフでハミルトンサイクルが存在するための十分条件

**チェスボード定理**
n×n (n≥5) ボードでは常にハミルトン経路が存在

## 参考文献

1. Google OR-Tools: https://developers.google.com/optimization
2. "The Knight's Tour Problem" - Mathematical Gazette
3. Constraint Programming - Handbook
4. Graph Theory and its Applications - Jonathan Gross

## 実装上の考慮事項

### バグ防止チェックリスト

- [ ] セル座標の有効性チェック
- [ ] 移動パターンの検証
- [ ] 重複した制約の確認
- [ ] メモリリークの監視
- [ ] タイムアウトの設定

### デバッグTips

```python
# 詳細なログ出力
solver.log_search_progress = True

# 解の検証
def validate_solution(solution, board, move_pattern):
    for i in range(len(solution) - 1):
        curr = solution[i]
        next_pos = solution[i + 1]
        # naiveシミュレーションで検証
        if not is_valid_knight_move(curr, next_pos, move_pattern):
            return False
    return True
```
