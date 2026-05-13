import pandas as pd

def preprocess_input(data: dict):
    
    df = pd.DataFrame([data])

    possible_categories = ['kyc_status_incomplete', 'kyc_status_pending']
    
    for col in possible_categories:
        df[col] = 0

    current_status = data.get('kyc_status')
    column_name = f"kyc_status_{current_status}"
    
    if column_name in possible_categories:
        df[column_name] = 1

    df = df.drop(columns=['kyc_status'])
    
    return df
