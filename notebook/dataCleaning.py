import pandas as pd
from pandas.api.types import is_bool_dtype

def data_cleaning(raw_dataframe):
    proceseed_data = raw_dataframe.copy()

    numeric_columns = ['user_id','role_id','campaign_id','id_type_id','number_id']
    string_columns = ['user_full_name']
    boolean_columns = ['status']

    proceseed_data[numeric_columns] = proceseed_data[numeric_columns].apply(pd.to_numeric, errors='coerce')

    for column in string_columns:
        proceseed_data[column] = proceseed_data[column].astype('string').str.strip().str.lower()
    
    for column in boolean_columns:
        proceseed_data[column] = proceseed_data[column].apply(
        lambda x: True if (x == 1 and type(x) != bool) 
             else False if (x == 0 and type(x) != bool) 
             else x
    )
    
    proceseed_data['user_id'] = proceseed_data['user_id'].fillna(proceseed_data.index.to_series())

    proceseed_data = proceseed_data.dropna()
    proceseed_data = proceseed_data.drop_duplicates()

    return proceseed_data