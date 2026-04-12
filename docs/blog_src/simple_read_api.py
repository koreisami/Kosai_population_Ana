import requests
import json

# ふじのくにオープンデータのWeb API URL
webapi_url = 'https://opendata.pref.shizuoka.jp/api/package_show'

# データID　本例では　[子育て支援ひろば一覧](https://opendata.pref.shizuoka.jp/dataset/12572.html) を例としている
data_id = '07ef3403-bc87-4c1e-8043-67e25ff055b5'

# API Param
api_param = {"id": data_id, }

# API 経由での情報取得
api_ret = requests.get(url=webapi_url,
                       params=api_param)
api_ret_json = api_ret.json()
with open("Output.json", "w") as fp:
    json.dump(api_ret_json, fp, indent=4)


print(api_ret_json["success"])

# そのデータのリリース日
print(api_ret_json["result"]["released"])

# そのデータの作成日
print(api_ret_json["result"]["created"])

# そのデータの最終更新日
print(api_ret_json["result"]["updated"])
