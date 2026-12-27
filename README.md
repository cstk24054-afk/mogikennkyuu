# mogikennkyuu

## フォルダ構成
mogikennkyuu/
├── docker/                       # 実験環境構築用 Dockerfile（LLVM 22, llvm-cbe, Frama-C, C-Reduce等）
├── docs/                         # 研究資料・記録
│   ├── AIプロンプト記録/         # AIとの対話・設計ログ（PDF）
│   ├── 研究ノート/               # 研究経過・考察メモ
│   └── selected_dataset_80.txt   # 実験用に選定した80問の問題ID一覧
├── results/                      # 実験の集計結果CSV・比較グラフ（Week 2〜3で出力）
├── samples/                      # 代表的な問題の変換前後コードと評価指標の記録
│   ├── README.md                 # サンプル記録の説明
│   └── trial1_1-A(テスト1件手動実施)/ # Week 1 動作確認用の基準データと計測結果
└── scripts/                      # 実験・計測・テスト用スクリプト
    ├── README.md                 # スクリプト一覧と役割の説明
    ├── select_dataset.py         # CodeFlawsから検証用80件を自動抽出するスクリプト
    ├── measure_metrics.py        # 簡潔性・可読性の評価指標を自動計測するスクリプト
    └── 動作一致テスト.py         # 変換前後のプログラムの動作一致を検証するスクリプト


---

## フォルダ構成

```text
mogikennkyuu/
├── docker/                       # 実験環境構築用 Dockerfile（LLVM 22, llvm-cbe, Frama-C, C-Reduce等）
├── docs/                         # 研究資料・記録
│   ├── AIプロンプト記録/         # AIとの対話・設計ログ（PDF）
│   ├── 研究ノート/               # 研究経過・考察メモ
│   └── selected_dataset_80.txt   # 実験用に選定した80問の問題ID一覧
├── results/                      # 実験の集計結果CSV・比較グラフ（Week 2〜3で出力）
├── samples/                      # 代表的な問題の変換前後コードと評価指標の記録
│   ├── README.md                 # サンプル記録の説明
│   └── trial1_1-A(テスト1件手動実施)/ # Week 1 動作確認用の基準データと計測結果
└── scripts/                      # 実験・計測・テスト用スクリプト
    ├── README.md                 # スクリプト一覧と役割の説明
    ├── select_dataset.py         # CodeFlawsから検証用80件を自動抽出するスクリプト
    ├── measure_metrics.py        # 簡潔性・可読性の評価指標を自動計測するスクリプト
    └── 動作一致テスト.py         # 変換前後のプログラムの動作一致を検証するスクリプト
