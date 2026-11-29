# GO開発環境構築

## 1．GOインストールと確認

下記にてインストラーを取得

https://go.dev/dl/

インストール後下記のコマンドで確認


```sh
## GOのバージョンを確認
go version
```

## 2. VScode拡張機能

https://marketplace.visualstudio.com/items?itemName=golang.Go

- VS Code 「拡張機能」を開く
- Go で検索
- 発行元が「Go Team at Google」 の「Go」をインストール

| ツール | 役割 |
|---|---|
| `gopls` | 公式の言語サーバー（補完・定義ジャンプ・エラー表示） |
| `dlv`（Delve） | デバッガー（ブレークポイント・変数の確認） |
| `staticcheck` | 静的解析（バグになりやすい書き方を指摘） |

> settings.jsonの設定

```json
{
  "[go]": {
    "editor.formatOnSave": true,
    "editor.codeActionsOnSave": {
      "source.organizeImports": "explicit"
    }
  },
  "go.lintTool": "staticcheck",
  "go.testFlags": ["-v"],
  "gopls": {
    "ui.semanticTokens": true
  }
}
```

- **保存時の自動整形**：`gofmt` 形式に自動で整えます
- **import の自動整理**：使っていない import の削除や、不足している import の追加を自動で行います

## 3.プログラムを作成

### 3-1.プロジェクト作成

```sh
mkdir Go_camp
cd Go_camp
go mod init go_camp.com/go_camp
```

> ディレクトリ構成

```
.IntroProject
│
├─ category01
│　　├─ work01.go
│　　└─ work01_test.go
├─ main.go
└─ go.mod
```

`go mod init` によって `go.mod`（依存関係を管理するファイル）が作成される。

> go.modとは

Goプロジェクトの設定ファイル

下記を記録
- プロジェクト名
- Goのバージョン
- 外部ライブラリなど

> 関係するコマンド

| コマンド | `go.mod` への影響 |
|---|---|
| `go mod init <名前>` | `go.mod` を新しく作る |
| `go get <パッケージ>` | ライブラリを追加し、`require` に書き込む |
| `go get <パッケージ>@latest` | ライブラリを最新版に更新する |
| `go mod tidy` | コードで使っていないライブラリを削除し、足りないものを追加して整理する |

### 3-2. main.goの実行方法

> 実行

```sh
go run .

# Hello, Go!
```

## 4.テスト方法

> テストファイルのルール

| ルール | 内容 |
|---|---|
| ファイル名 | **`_test.go` で終わる**こと（`go build` のときは無視されます） |
| 置き場所 | テストしたいコードと**同じフォルダ** |
| パッケージ名 | 同じ `package basics` にする |
| 関数名 | **`Test` で始まり**、次の文字が大文字（例：`TestGreet`） |
| 引数 | `t *testing.T` を受け取る |

> テスト実行

```sh
# basics パッケージだけテスト
go test ./category01

# 詳しい結果を表示
go test -v ./category01
```

> カバレッジ

```bash
# カバレッジの割合を表示
go test -cover ./category01

# どの行がテストされているかをブラウザで確認
go test -coverprofile=coverage.out ./category01
go tool cover -html=coverage.out
```