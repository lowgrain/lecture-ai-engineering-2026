# 第6回 解答

## 演習

<!-- [tool call] の行は、表示された行をそのまま貼り付けてください。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 1 のツールの名前：`glossary_search_glossary`
- STEP 2 の [tool call]：`glossary_search_glossary({'query': '3レベル'})`
- STEP 3 の [tool call]：`fetch_fetch({'url': 'https://modelcontextprotocol.io/'})`
- STEP 4 の [tool call]：`aws_aws___search_documentation({'search_phrase': 'Amazon S3 versioning overview', 'topics': ['general']})`
- 気づき・疑問：
  - エージェント本体のコードを変更したり、自分で関数を実装したりしなくても、設定ファイルにMCPサーバーを追加するだけで機能を拡張できることが分かった。
  - 複数のツールが利用可能な状態でも、モデルが質問に応じて適切なツールと引数を選択していることを、実行ログから確認できた。
  - 今回の演習では、利用可能なツールが増えるにつれて入力トークン数も増加した。ただし、質問や取得した情報も異なるため、ツール数だけを変えた場合に、トークン消費量やツール選択の精度にどの程度影響するのか気になった。

## 宿題

<!-- 基礎・実装・発展のどれか1つに取り組めば完了です。 -->

- 取り組んだレベル：基礎 / 実装 / 発展
- やったこと：
- 結果：
- 気づき・疑問：
