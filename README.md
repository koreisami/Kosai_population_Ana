# Kosai_population_Ana
[ふじのくにオープンデータカタログ](https://opendata.pref.shizuoka.jp/)内、[湖西市　人口統計データ](https://opendata.pref.shizuoka.jp/dataset/fuji-892.html)の人口データの分析用ソフトウェアとなります。
## 1. 行っていること
 *  [ふじのくにオープンデータカタログ](https://opendata.pref.shizuoka.jp/)内、[湖西市　人口統計データ](https://opendata.pref.shizuoka.jp/dataset/fuji-892.html)の人口データの取得
 *  "行政区・年齢別の日本人・外国人データ" の結合
    * 掲載データは2015年から2025年まで1年ごとに存在
    * 10年分のデータを1表に結合
    * 結合したデータをCSV/parquetファイルで出力

## 2. 作成にあたった背景
 * モチベーション：人口推移がみたい
 * 問題点：年ごとにファイルが別れていては分析がしにくい
   * 結合ファイルを作成するのに、10年分のファイルをダウンロードして、一つづつExcelで開いて結合は、手間である
 * 解決方法：ソフトウェアで自動で結合データを作成しようと考えた

## 3. 成果物
### プログラム一式
* https://github.com/koreisami/Kosai_population_Ana/tree/main/src/CreateTSData_Kosai_Data
  * main.py : エントリポイント
  * core/get_data_population.py: ふじのくにデータカタログからWebAPIを用いた取得
  * core/get_kosai_data.py : CSVデータのダウンロード、結合、クレンジング、マスタ化などを実施
### 出力
 * [単純結合データデータ(CSV形式)](https://github.com/koreisami/Kosai_population_Ana/blob/main/data/jp_shizuoka_kosai_tokei_area_age_201510-202602.CSV)
 * [マスタ化した結合データ(Parquet形式)](https://github.com/koreisami/Kosai_population_Ana/blob/main/data/conbine_ts_kosai_population.parquet)
 * [地区マスタテーブル(Parquet形式)](https://github.com/koreisami/Kosai_population_Ana/blob/main/data/%E5%9C%B0%E5%8C%BA%E3%83%9E%E3%82%B9%E3%82%BF%E3%83%BC.parquet)
 * [行政区マスタテーブル(Parquet)](https://github.com/koreisami/Kosai_population_Ana/blob/main/data/%E8%A1%8C%E6%94%BF%E5%8C%BA%E3%83%9E%E3%82%B9%E3%82%BF%E3%83%BC.parquet)

## 04 実行方法
### 前提ライブラリ
やや古典な共有方法ですが　[requirements.txt](https://github.com/koreisami/Kosai_population_Ana/blob/main/requirements.txt)を共有します
### 実行方法
src/CreateTSData_Kosai_Dataに入り以下で実行可能です
`python main.py`
### 実行結果
data フォルダに結合データなどが生成されます

## 98.連絡先
* Souichirou Ishikawa
  * e-mail : souichirho@gmail.com
  * blog: https://note.com/isamin_abc


## 99. 知的財産
本ソリューションはふじのくにオープンデータカタログ内の[湖西市　人口統計データ](https://opendata.pref.shizuoka.jp/dataset/fuji-892.html)のデータを改変して作成したものです。

元データ
[湖西市　人口統計データ](https://opendata.pref.shizuoka.jp/dataset/fuji-892.html)、静岡県[湖西市](https://opendata.pref.shizuoka.jp/dataset/chiiki/shizuoka/kosai/)、[クリエイティブ・コモンズ・ライセンス 表示 4.0 国際](https://creativecommons.org/licenses/by/4.0/deed.ja)

