import core.get_data_population
import core.get_kosai_data
import sys

target_url = 'https://opendata.pref.shizuoka.jp/api/package_show'
data_ID = '5c47fbc8-e460-4552-b72c-bcd2b69e22b1'


def main() -> None:
    """_summary_
    Entry Point
    """
    print("プログラム開始")
    print(target_url)
    print(data_ID)
    # API 経由での情報取得
    response_fuji = core.get_data_population.get_data_from_fujinokuni_datacatalog(target_url,
                                                                                  data_ID)
    if (response_fuji["success"]):
        # API 経由で取得した情報からダウンロード用のパスを取得
        urls = core.get_kosai_data.get_URL_List_population(response_fuji)
    else:
        print("Fail to get from resource")
        sys.exit(-1)

    # ダウンロード用パスよりファイルをダウンロードｰ>結合
    download_files = core.get_kosai_data.download_data_file_population(urls)

    # 最低限のデータクレンジングとディメンションのテーブル化
    download_files = core.get_kosai_data.cleaning_kosai_conbine(download_files)
    # 結合データ（正規化）のファイル化
    core.get_kosai_data.export_data_parquet(
        download_files, "..//..//data//conbine_ts_kosai_population.parquet")
    core.get_kosai_data.export_data_csv(
        download_files, "..//..//data//conbine_ts_kosai_population_2015_2025.csv")


if __name__ == '__main__':
    main()
