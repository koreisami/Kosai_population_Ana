import requests
import json


def get_data_from_fujinokuni_datacatalog(url: str,
                                         Data_id: str) -> dict:
    """_summary_
    ### [ふじのくにデータカタログ](https://opendata.pref.shizuoka.jp/)から、
    ### API公開されているデータを取得するデータを取得する関数

    Parameters
    ----------
    url : str
        _description_
        API公開URL
    id : str
        _description_
        API公開ID

    Returns
    -------
    dict
        _description_
        API の返し（辞書型）
    """
    print("データカタログからAPI経由で取得開始")

    # API 取得の為のパラメータ
    pyaload = {
        "id": Data_id,
        "Limit": 56
    }
    # API経由での取得
    res = requests.get(url,
                       pyaload)
    return res.json()
