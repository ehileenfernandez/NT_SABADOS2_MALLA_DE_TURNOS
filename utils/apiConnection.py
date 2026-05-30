import requests
import pandas as pd

base_url = 'http://localhost:8080'

def getApi(service , body=None):
    
    requestUrl = f'{base_url}/{service}'
    response = requests.get(requestUrl) if not body else requests.get(requestUrl , json=body)

    data = response.json()
    data = data if isinstance(data, list) else [data]

    df = pd.json_normalize(data, max_level=1)
    df = df[[c for c in df.columns if '.' not in c]]
    df = df.dropna(axis=1, how='all')

    return df

# body = {
#     "usersIds": [4, 5],
#     "mondayDate": "2026-05-18",
#     "sundayDate": "2026-05-24",
# }

# # api_shift_schedules =getApi('shift_schedules/historical_shifts_schedules', body)
# # api_users = getApi('users')
# api_campaigns = getApi('campaigns')
# print(api_campaigns)