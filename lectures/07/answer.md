# 第7回 解答

## 演習

- STEP 3 の plan の最後の行：

  Plan: 36 to add, 0 to change, 0 to destroy.

- STEP 3 の plan のうち、`aws_lambda_function.chat` のブロック（`# aws_lambda_function.chat will be created` の行から、対応する `}` まで）：

```text
  # aws_lambda_function.chat will be created
  + resource "aws_lambda_function" "chat" {
      + architectures                  = (known after apply)
      + arn                            = (known after apply)
      + code_sha256                    = (known after apply)
      + filename                       = "./.build/chat_lambda.zip"
      + function_name                  = "simplechat-chat"
      + handler                        = "index.lambda_handler"
      + id                             = (known after apply)
      + invoke_arn                     = (known after apply)
      + last_modified                  = (known after apply)
      + memory_size                    = 128
      + package_type                   = "Zip"
      + publish                        = false
      + qualified_arn                  = (known after apply)
      + qualified_invoke_arn           = (known after apply)
      + region                         = "us-east-1"
      + reserved_concurrent_executions = -1
      + response_streaming_invoke_arn  = (known after apply)
      + role                           = (known after apply)
      + runtime                        = "python3.14"
      + signing_job_arn                = (known after apply)
      + signing_profile_version_arn    = (known after apply)
      + skip_destroy                   = false
      + source_code_hash               = "97za2F2JQ5p2DkQFhVZZKgsRebHPG5rElraaqnXIPoM="
      + source_code_size               = (known after apply)
      + tags_all                       = {
          + "Environment" = "Dev"
          + "ManagedBy"   = "Terraform"
          + "Project"     = "simplechat"
        }
      + timeout                        = 30
      + version                        = (known after apply)

      + environment {
          + variables = {
              + "MODEL_ID"                = "us.amazon.nova-lite-v1:0"
              + "SHARED_BEDROCK_ROLE_ARN" = "arn:aws:iam::<ACCOUNT_ID>:role/simplechat-shared-bedrock"
            }
        }

      + ephemeral_storage (known after apply)

      + logging_config (known after apply)

      + tracing_config (known after apply)
    }
```

- STEP 4 の apply の最後の行：

  Apply complete! Resources: 36 added, 0 changed, 0 destroyed.

- STEP 4 の `cloudfront_distribution_id`：

  E1W5GBE272X2X2

- STEP 5 のログイン前の API の結果（`curl` の 1 行目）：

  HTTP/2 401

- STEP 5 の Lambda のログ（STEP 5 の手順 7 のコマンドで表示された行）：

```text
2026-12-05T08:16:41.918000+00:00 2026/12/05/[$LATEST]0d67068e0f524ed2af0350557a9cb1ed Using model: us.amazon.nova-lite-v1:0
2026-12-05T08:16:42.851000+00:00 2026/12/05/[$LATEST]0d67068e0f524ed2af0350557a9cb1ed Bedrock response: {"output": {"message": {"content": [{"text": "昔、日本に桃太郎という勇敢な少年がいました。\n犬・猿・雉の助けを借りて、悪い鬼から村人を救うために鬼ヶ島へと旅立ちました。\n桃太郎たちは悪い鬼たちを倒し、宝物を取り戻して平和を取り戻しました。"}], "role": "assistant"}}, "stopReason": "end_turn", "usage": {"inputTokens": 90, "outputTokens": 76, "totalTokens": 166, "cacheReadInputTokenCount": 0, "cacheWriteInputTokenCount": 0}}
2026-12-05T08:16:42.858000+00:00 2026/12/05/[$LATEST]0d67068e0f524ed2af0350557a9cb1ed REPORT RequestId: d702a3ce-a671-4e25-a668-56edaea8cce5 Duration: 2818.28 ms    Billed Duration: 3149 ms     Memory Size: 128 MB     Max Memory Used: 90 MB  Init Duration: 329.93 ms
```

- 気づき・疑問：

  Terraformを使用することで、複数のAWSサービスを組み合わせたアプリケーションの実行環境をコードで定義し、構築できることを学んだ。また、planによって実際に変更を加える前に作成されるリソースや権限を確認できることが分かった。
  実際にチャットアプリを動かし、認証されていないアクセスが拒否されることや、CloudWatchのログから使用モデル、トークン数、処理時間、メモリ使用量などを確認できることも学んだ。個々のAWSサービスの役割や相互の連携については、今後さらに理解を深めていきたい。

## 宿題

- どこまで進んだか：実装

- やったこと：

  Terraformを使用してAWS上にチャットアプリを構築し、ブラウザからのログイン、質問の送信、回答の取得を確認した。
  また、未認証のAPIアクセスが拒否されることを確認し、Lambdaの実行ログの取得、AWSリソースの構成確認、Bedrockの推論費用の月額試算を行った。
  実装課題では、使用するモデルをAmazon Nova LiteからAmazon Nova Microに変更し、planによる差分の確認と再デプロイを行った。
  同じ質問に対する回答内容や実行ログを比較した後、元のモデルに切り戻し、正常に動作することを確認した。

- 基礎の記録（動作・公開範囲・構成・月額試算。実装・発展1・発展2 は下の欄に書きます）：

  **1. 動作**

  チャット画面から「桃太郎の話を3行で教えてください。」と質問し、正常に回答が返ることを確認した。

  CloudWatchのログから、以下の実行結果を確認した。

  | 項目 | 結果 |
  | --- | --- |
  | 実行日時（JST） | 2026年12月5日 17:16頃 |
  | 使用モデル | Amazon Nova Lite |
  | モデルID | us.amazon.nova-lite-v1:0 |
  | 入力トークン数 | 90 |
  | 出力トークン数 | 76 |
  | 合計トークン数 | 166 |
  | Lambda実行時間 | 2818.28 ms |
  | 課金対象時間 | 3149 ms |
  | 初期化時間 | 329.93 ms |
  | メモリ割当 | 128 MB |
  | 最大メモリ使用量 | 90 MB |

  **2. 公開範囲**

  - チャットアプリの画面は、CloudFrontのURLを知っていればインターネットからアクセスできる。
  - ログインできるのは、allowed_emailsに登録されたユーザーのみ。
  - Cognitoは管理者のみがユーザーを登録できる設定になっており、一般ユーザーによるサインアップはできない。
  - API GatewayではCognitoによる認証が設定されている。
  - 認証情報なしでAPIを呼び出したところ、HTTP/2 401が返り、未認証のユーザーはチャットAPIを利用できないことを確認した。
  - フロントエンドを保存するS3バケットは直接公開せず、CloudFrontを経由して配信する構成になっている。

  **3. 構成**

  `terraform state list` を実行し、36個の管理対象リソースと8個のデータソースを確認した。

  主なリソースと役割は以下のとおり。

  | サービス | 主なTerraformリソース | 役割 |
  | --- | --- | --- |
  | CloudFront | aws_cloudfront_distribution.website | チャット画面の配信 |
  | S3 | aws_s3_bucket.website | フロントエンドの保存 |
  | Cognito | aws_cognito_user_pool.chatbot | ユーザー認証 |
  | Cognito | aws_cognito_user.allowed[0] | 利用を許可するユーザー |
  | API Gateway | aws_api_gateway_rest_api.chatbot | APIの受付 |
  | API Gateway | aws_api_gateway_authorizer.cognito | APIアクセス時の認証 |
  | Lambda | aws_lambda_function.chat | 質問の処理とBedrockの呼び出し |
  | IAM | aws_iam_role.chat_lambda | Lambdaの実行ロール |
  | IAM | aws_iam_role_policy.chat_lambda_bedrock | Bedrockの利用権限 |
  | CloudWatch | aws_cloudwatch_log_group.chat_lambda | Lambdaのログ保存 |
  | Bedrock | Terraformによる新規作成対象外 | LLMによる回答生成 |

  なお、Terraformのstateを保存するS3バケットは、別途スクリプトで作成されているため、`terraform state list` の一覧には含まれない。

  **4. 月額試算**

  教材の例を参考に、以下の利用条件を仮定した。

  - 利用者数：100人
  - 1人あたりの質問数：10回／日
  - 月間利用日数：20日
  - 月間質問数：100 × 10 × 20 = 20,000回

  1回あたりのトークン数は、今回の実測値を使用する。

  - 入力：90トークン
  - 出力：76トークン

  Amazon Nova Liteのオンデマンド料金の参考単価
  （米国東部・バージニア北部）：

  - 入力：100万トークンあたり0.06 USD
  - 出力：100万トークンあたり0.24 USD

  月間入力トークン数：
  20,000 × 90 = 1,800,000トークン

  月間出力トークン数：
  20,000 × 76 = 1,520,000トークン

  入力費用：
  1,800,000 ÷ 1,000,000 × 0.06 = 0.108 USD

  出力費用：
  1,520,000 ÷ 1,000,000 × 0.24 = 0.3648 USD

  推論の月額費用：
  0.108 + 0.3648 = 0.4728 USD

  以上の条件では、Bedrockの推論費用は月額約0.47 USDとなる。

  無料利用枠は考慮していない。
  Lambda、API Gateway、CloudFront、S3、CloudWatch Logsなどの利用料金は、この試算には含めていない。

  また、今回の試算は1回の実測値に基づくものであり、会話履歴の増加や質問・回答の長さによって費用は変動する。

  料金参照先：

  - https://aws.amazon.com/bedrock/pricing/
  - https://www.modeleol.com/pricing/amazon

- AI ツールを使った箇所と、自分で確かめた範囲：

  ChatGPTを使用して、コマンドの意味、エラーへの対処方法、AWSサービスの役割、実行ログの読み方、月額費用の計算方法を確認した。
  また、実行結果の整理にも活用した。
  AWSへの認証、Terraformのplanとapply、チャットアプリへのログインと質問の送信、未認証APIアクセスの確認、ログやstateの取得については、教材に沿って自分でコマンドを実行し、結果を確認した。

- 気づき・疑問：

  これまでAWSの各サービスがどのように連携してアプリケーションを動かしているのか、具体的なイメージを持てていなかったが、今回の演習を通じて、その構成や役割を少しずつ理解できた。
  また、実際のログからトークン数や処理時間を取得し、利用料金を試算できることも学んだ。
  アプリケーションの構築だけでなく、認証やアクセス制限、運用時の費用なども考慮する必要があることが分かった。

### 実装 の記録

<!-- 実装まで進んだら書きます。 -->

- 変更したところと理由：
    `terraform.tfvars` の `model_id` を変更した。

  - 変更前：us.amazon.nova-lite-v1:0
  - 変更後：us.amazon.nova-micro-v1:0

  モデルを変更することで、回答内容や処理時間、トークン使用量にどのような違いが生じるかを確認するために実施した。
  また、設定の変更からplan、apply、動作確認、切り戻しまでの一連の流れを理解することを目的とした。

- plan の差分（最後の行と、変わるリソース）：
  Plan: 0 to add, 1 to change, 0 to destroy.

  変更対象は `aws_lambda_function.chat` のみであり、既存のLambdaの環境変数 `MODEL_ID` が更新されることを確認した。

  ```text
  # aws_lambda_function.chat will be updated in-place
  ~ resource "aws_lambda_function" "chat" {
        id                             = "simplechat-chat"
        tags                           = {}
        # (32 unchanged attributes hidden)

      ~ environment {
          ~ variables = {
              ~ "MODEL_ID"                = "us.amazon.nova-lite-v1:0" -> "us.amazon.nova-micro-v1:0"
                # (1 unchanged element hidden)
            }
        }

        # (3 unchanged blocks hidden)
    }

  Plan: 0 to add, 1 to change, 0 to destroy.
  ```

  applyの実行時に `Saved plan is stale` というエラーが発生した。
  planを再作成したところ、以下の結果が表示された。

  ```text
  No changes. Your infrastructure matches the configuration.
  ```

  TerraformのoutputとAWS CLIによるLambdaの環境変数の確認を行い、いずれも `us.amazon.nova-micro-v1:0` になっていることを確認した。

  エラー発生までにモデル変更が反映された経緯については、特定できなかった。

- 変更の前後の結果（同じ質問での違い）：
  変更前後で「桃太郎の話を3行で教えてください。」という同じ質問を送り、回答内容とLambdaの実行ログを比較した。

  | 項目 | Nova Lite（変更前） | Nova Micro（変更後） |
  | --- | --- | --- |
  | 実行時刻（JST） | 17:16頃 | 19:13頃 |
  | 入力トークン数 | 90 | 12 |
  | 出力トークン数 | 76 | 77 |
  | 合計トークン数 | 166 | 89 |
  | Lambda実行時間 | 2818.28 ms | 2701.37 ms |
  | 課金対象時間 | 3149 ms | 3036 ms |
  | 初期化時間 | 329.93 ms | 334.50 ms |
  | 最大メモリ使用量 | 90 MB | 90 MB |

  **Nova Liteの回答**

  昔、日本に桃太郎という勇敢な少年がいました。
  犬・猿・雉の助けを借りて、悪い鬼から村人を救うために鬼ヶ島へと旅立ちました。
  桃太郎たちは悪い鬼たちを倒し、宝物を取り戻して平和を取り戻しました。

  **Nova Microの回答**

  桃太郎は、大きな桃を拾い、その中に犬、猿、キジが住んでいることを発見します。桃太郎は、これらの動物たちと共に鬼の住む島に旅立ち、悪鬼との戦いに挑みます。最後に桃太郎一行は鬼を倒し、無事に帰ってきます。

  今回はNova Microの方が処理時間がわずかに短かった。
  一方、回答内容には一般的な桃太郎の物語と異なる部分があり、3行という指示にも対応できていなかった。

  ただし、入力トークン数に差があり、会話履歴などの入力条件が完全に同一であることは確認できていない。
  また、1回ずつの比較であるため、モデル自体の性能差を判断するには、さらに検証が必要である。

- 戻し方と、戻した結果：
    `terraform.tfvars` の `model_id` を元の値に戻した。

  ```hcl
  model_id = "us.amazon.nova-lite-v1:0"
  ```

  terraform planを実行し、以下の差分を確認した。

  ```text
  # aws_lambda_function.chat will be updated in-place
  ~ resource "aws_lambda_function" "chat" {
        id                             = "simplechat-chat"
        tags                           = {}
        # (32 unchanged attributes hidden)

      ~ environment {
          ~ variables = {
              ~ "MODEL_ID"                = "us.amazon.nova-micro-v1:0" -> "us.amazon.nova-lite-v1:0"
                # (1 unchanged element hidden)
            }
        }

        # (3 unchanged blocks hidden)
    }

  Plan: 0 to add, 1 to change, 0 to destroy.
  ```

  terraform applyを実行した結果：

  ```text
  Apply complete! Resources: 0 added, 1 changed, 0 destroyed.
  ```

  TerraformのoutputとAWS CLIによるLambdaの環境変数の確認を行い、元のモデルに戻っていることを確認した。

  再度同じ質問を送り、CloudWatchのログから以下の結果を確認した。

  | 項目 | 切り戻し後の結果 |
  | --- | --- |
  | 実行時刻（JST） | 19:24頃 |
  | 使用モデル | us.amazon.nova-lite-v1:0 |
  | 入力トークン数 | 105 |
  | 出力トークン数 | 65 |
  | 合計トークン数 | 170 |
  | Lambda実行時間 | 2689.48 ms |
  | 課金対象時間 | 3036 ms |
  | 初期化時間 | 345.76 ms |
  | 最大メモリ使用量 | 90 MB |

  切り戻し後の回答：
  桃太郎は、大きな桃の中から現れた犬、猿、キジと共に、鬼の住む島に旅立ちました。戦いの末、桃太郎たちは悪鬼を倒し、宝を手に入れました。そして、桃太郎たちは幸せに暮らすことができました。
  Nova Liteに戻した後も回答内容に誤りが見られた。
  同じモデルに戻しても、必ずしも同じ回答が生成されるわけではないことが分かった。
  また、モデルの設定変更と切り戻しが正常に行われたかどうかと、生成された回答の品質については、分けて評価する必要があると感じた。

### 発展1 の記録

<!-- 発展1 まで進んだら書きます。API キーは書きません。 -->

- 接続先と、使ったモデル：
- API の仕様（認証・リクエストとレスポンスの形）：
- API キーの渡し方：
- 観測した失敗と、その原因・修正の根拠：
- 動作の結果（Lambda のログなど）：
- 元に戻した結果（発展2 に進む場合。plan の最後の行と、ログの `Using model:`）：

### 発展2 の記録

<!-- 発展2 まで進んだら書きます。plan やログは、必要な部分を貼り付けてかまいません（アカウント ID・メールアドレスは伏せます。plan は STEP 3 の手順 5 のコマンドの結果から貼ります）。 -->

- 2-1 判断の基準（Green を出す前に決めたもの）：
- 2-1 Green の変更：
- 2-1 各段階の plan の最後の行（エイリアス化・カナリア・切り替え・切り戻し）：
- 2-1 カナリアの結果（バージョンごとの回数、ログで見た違い）：
- 2-1 切り替えたか、切り戻したか、その理由：
- 2-1 切り戻しにかかった時間：
- 2-1 Terraform を通さずに切り戻したときの plan と、どちらにそろえたか：
- 2-2 使った AI と、指示（貼り付け）：
- 2-2 ① デプロイの報告と、自分の判断：
- 2-2 ② カナリアの状況の報告と、自分の判断：
- 2-2 ③ 切り替えの報告と、自分の判断：
- 2-2 AI の誤り・ルールに反した動き、自分で行った 2-1 との違い：

## 片付け

- 片付けの状況：済
- `terraform destroy` の最後の行：
  Apply complete! Resources: 0 added, 0 changed, 36 destroyed.
- state 用のバケットの削除：
  バケット simplechat-tfstate-<ACCOUNT_ID>-us-east-1 を削除しました。

削除計画を `terraform plan -destroy -out=cleanup.tfplan` で作成し、削除対象を確認した後、`terraform apply cleanup.tfplan` を実行した。
state 用のバケットについても、Versions 17件、DeleteMarkers 10件およびバケット本体の削除が完了した。
AWS マネジメントコンソールで、S3、CloudFront、Lambda、API Gateway、Cognito、CloudWatch Logs に今回作成したリソースが残っていないことを確認した。
