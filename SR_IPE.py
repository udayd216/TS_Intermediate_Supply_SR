import requests
import pandas as pd

# Load the CSV file
df = pd.read_csv(r"G:\Results Web Scraping\2025\TS_INTERMEDIATE_SUPPLY_16062025\TS SR INTER 2025.txt", delimiter=',')

# Convert HTNO column to integer safely
df['HTNO'] = df['HTNO'].astype('Int64')  # nullable integer

filename = 'SR_IPE_SUPPLY.txt'

# Loop through each HTNO
for value in df['HTNO']:
    url = f"http://www.schools9.com/Telangana/2025/Inter-Sup/2nd-Year/I2SUP2025-TS.aspx?htno={value}"

    try:
        response = requests.get(url, timeout=10)
        response_text = response.text.replace('\r', '').replace('\n', '').strip()
        if response_text != '':
            if "<!DOCTYPE html>" not in response_text:
                with open(filename, 'a', encoding='utf-8', newline='') as f:
                    f.write(f"{response_text}\n")

    except requests.RequestException as e:
        print(f"An error occurred for HTNO {value}: {e}")