import requests
import pandas as pd


def get_URL_List_population(res_webapi: dict) -> pd.DataFrame:
    """_summary_
    得られたJsonファイルからURLリストを返す

    Parameters
    ----------

    res_webapi : dict
        データカタログから取得したレスポンス（辞書型）
        中身はJSONになっている

    Returns
    -------
    pd.DataFrame

        対象のURL一覧
        あとからquery をかけたいのでDataFrame で作成
    """
    print("URL取得開始")

    # データフレームの宣言
    res_df = pd.DataFrame(columns=[
        "filename",
        "download_url"
    ]
    )
    # 各カラム文字列
    res_df = res_df.astype("str")

    # ファイル名とダウンロードパスを取得
    for value_res in res_webapi["result"]["resources"]:
        res_df.loc[value_res["id"]] = [
            value_res["filename"],
            value_res["download_url"]]

    # わかりやすいようファイル名でソート
    res_df.sort_values(by="filename")
    return res_df


def get_start_end_month(ser: pd.Series) -> pd.Series:
    """_summary_
        Serise内のファイル名より、データの開始月と終了月を取得

    Parameters
    ----------
    ser : pd.Series
        入力Serise

    Returns
    -------

    pd.Series
        開始月と終了月が追加されたSerise_
    """

    # ファイル名書式として　202204-202303 の形式になっている
    # まずは - の位置を探す
    match_key = "-"
    filename = ser["filename"]
    base_position = filename.find(match_key)

    # - の位置前後で開始月、終了月を取得する
    start_tail_position = base_position
    start_head_position = start_tail_position - 6
    start_month = filename[start_head_position:start_tail_position]
    ser["start_month"] = start_month
    end_head_position = base_position + 1
    end_tail_position = end_head_position + 6
    end_month = filename[end_head_position:end_tail_position]
    ser["end_month"] = end_month
    return ser


def create_ts_data_from_urls(ser: pd.Series) -> pd.DataFrame:
    """_summary_
    URLリストからデータをダウンロードし結合データを作成する

    Parameters
    ----------
    ser : pd.Series
        URLのリスト（Serise 型）

    Returns
    -------

    pd.DataFrame
        結合データ
    """
    # データフレームの初期化
    ret_df = pd.DataFrame()
    for arg_url in ser:
        # データの取得
        # 今回は事前にCSVファイルでかつ、カラムが揃っていることがわかっているため
        # 本当は型チェック、失敗したときのロジックが必要
        read_data = pd.read_csv(arg_url,
                                low_memory=False)
        # 結合
        ret_df = pd.concat([ret_df, read_data])
    return ret_df


def download_data_file_population(urls_df: pd.DataFrame) -> dict:
    """_summary_
    WebAPI で取得されたデータをもとに、対象のデータを選択しダウンロードする

    Parameters
    ----------

    urls_df : pd.DataFrame
        WebAPI で取得したデータ

    Returns
    -------
    dict
        人口の時系列データ
    """
    print("データダウンロード開始")
    file_select_key = "area_age"
    res_dist = dict()
    # 今回の対象は　地区/年齢別データを対象にする
    # このデータはファイル名の一部に　area_age を含んでおり、その対象を抽出する
    query_str = 'filename.str.match("^.*{}.*$")'.format(file_select_key)
    selected_urls = urls_df.query(query_str)
    # データの古い順に取得したいため、ファイル名から年月を抽出し、古い順にファイル名を並び替えている
    selected_urls = selected_urls.apply(get_start_end_month, axis=1)
    selected_urls.sort_values(by="start_month", inplace=True)

    # データを取得し、結合
    conbine_ts_data = create_ts_data_from_urls(selected_urls["download_url"])
    return conbine_ts_data


def cleaning_kosai_conbine(df_kosai_ts_raw: pd.DataFrame) -> pd.DataFrame:
    """_summary_
    データクレンジングをする
     * 不要なカラムの削除
     * ディメンションのマスタ化
     * 型の厳密な定義 

    Parameters
    ----------

    df_kosai_ts_raw : pd.DataFrame
        データクレンジング前のデータ

    Returns
    -------
    pd.DataFrame
        クレンジング後のデータ
    """
    ret_df = df_kosai_ts_raw

    # クレンジング前のデータもCSVで出力する
    not_clean_data = df_kosai_ts_raw

    # 和暦は使わないので削除
    ret_df.drop("基準日和暦", axis=1, inplace=True)

    # 厳密な型定義
    # この定義が後々　parquetに効いてくる為
    value_type_define = {
        "年齢": "category",
        "地区名": "category",
        "地区コード": "str",
        "行政区名": "category",
        "行政区コード": "str",
        "日本人住民男": 'uint8',
        "日本人住民女": 'uint8',
        "日本人住民計": 'Int64',
        "外国人住民男": 'Int64',
        "外国人住民女": 'Int64',
        "外国人住民計": 'Int64',
        "住民男": 'Int64',
        "住民女": 'Int64',
        "住民計": 'Int64'
    }
    ret_df = ret_df.astype(value_type_define)
    not_clean_data = not_clean_data.astype(value_type_define)

    # マスター化
    # 地区マスタ
    region_general_col = [
        "地区コード",
        "地区名"
    ]
    region_general = ret_df.loc[:, region_general_col].drop_duplicates()
    ret_df.drop("地区名",
                axis=1,
                inplace=True
                )
    region_general.to_parquet(
        "..//..//data//地区マスター.parquet",
        index=False,
        engine="pyarrow"
    )

    # マスター化
    # 行政区マスタ
    region_gyousei_col = [
        "行政区コード",
        "行政区名"
    ]
    gyousei_general = ret_df.loc[:, region_gyousei_col].drop_duplicates()
    gyousei_general.to_parquet(
        path="..//..//data//行政区マスター.parquet",
        index=False,
        engine="pyarrow"
    )
    # 単純結合ファイル
    not_clean_data.to_csv("..//..//data//jp_shizuoka_kosai_tokei_area_age_201510-202602.CSV",
                          index=False)
    return ret_df


def export_data_parquet(export_df: pd.DataFrame,
                        export_path: str) -> None:
    """_summary_
    データをparquet ファイルに書き出します

    Parameters
    ----------
    export_df : pd.DataFrame
        書き出す対象のデータフレーム

    export_path : str
        書き出し先のパス（ファイル名）
    """
    print("結合データをエクスポートします")
    export_df.to_parquet(path=export_path,
                         index=False,
                         engine="pyarrow")


def export_data_csv(export_df: pd.DataFrame,
                    export_path: str) -> None:
    """_summary_
    CSVファイルに書き出します
    ----------

    Parameters

    export_df : pd.DataFrame
        書き出す対象のデータフレーム

    export_path : str
        書き出し先のパス
    """
    print("CSVファイルに書き出しをします")
    export_df.to_csv(export_path, index=False)
