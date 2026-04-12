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

    response_fuji = core.get_data_population.get_data_from_fujinokuni_datacatalog(target_url,
                                                                                  data_ID)
    if (response_fuji["success"]):
        urls = core.get_kosai_data.get_URL_List_population(response_fuji)
    else:
        print("Fail to get from resource")
        sys.exit(-1)

    download_files = core.get_kosai_data.download_data_file_population(urls)
    download_files = core.get_kosai_data.cleaning_kosai_conbine(download_files)
    core.get_kosai_data.export_data_parquet(
        download_files, "..//..//data//conbine_ts_kosai_population.parquet")
    core.get_kosai_data.export_data_csv(
        download_files, "..//..//data//conbine_ts_kosai_population.csv")


if __name__ == '__main__':
    main()
