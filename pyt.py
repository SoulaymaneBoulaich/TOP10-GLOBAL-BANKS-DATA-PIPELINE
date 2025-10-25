# Code for ETL operations on Country-GDP data

# Importing the required libraries
from bs4 import BeautifulSoup
import requests
import pandas as pd
import numpy as np
import sqlite3
from datetime import datetime

def log_progress(message):
    ''' This function logs the mentioned message of a given stage of the
    code execution to a log file. Function returns nothing'''
    timestamp_format = '%Y-%h-%d-%H:%M:%S'
    now = datetime.now()
    timestamp = now.strftime(timestamp_format)
    with open(log_file, "a") as f:
        f.write(timestamp + ' : ' + message + '\n')

def extract(url, table_attribs):
    ''' This function aims to extract the required
    information from the website and save it to a data frame. The
    function returns the data frame for further processing. '''
    
    page = requests.get(url).text
    data = BeautifulSoup(page, 'html.parser')
    df = pd.DataFrame(columns=table_attribs)
    
    tables = data.find_all('tbody')
    rows = tables[0].find_all('tr')
    
    for row in rows:
        col = row.find_all('td')
        if len(col) != 0:
            # Check if this is a data row (not header)
            if col[1].find('a') is not None:
                # Extract bank name from second column (index 1)
                data_cell = col[1].find_all('a')
                if len(data_cell) >= 2:
                    bank_name = data_cell[1]['title']
                else:
                    bank_name = data_cell[0].contents[0]
                
                # Extract market cap from third column (index 2) and remove '\n'
                market_cap = col[2].contents[0][:-1]
                
                data_dict = {
                    "Name": bank_name,
                    "MC_USD_Billion": float(market_cap)
                }
                df1 = pd.DataFrame(data_dict, index=[0])
                df = pd.concat([df, df1], ignore_index=True)
    
    return df

def transform(df, csv_path):
    ''' This function accesses the CSV file for exchange rate
    information, and adds three columns to the data frame, each
    containing the transformed version of Market Cap column to
    respective currencies'''
    
    # Read exchange rate CSV and convert to dictionary
    exchange_rate_df = pd.read_csv(csv_path)
    exchange_rate = exchange_rate_df.set_index('Currency').to_dict()['Rate']
    
    # Add transformed columns
    df['MC_GBP_Billion'] = [np.round(x * exchange_rate['GBP'], 2) for x in df['MC_USD_Billion']]
    df['MC_EUR_Billion'] = [np.round(x * exchange_rate['EUR'], 2) for x in df['MC_USD_Billion']]
    df['MC_INR_Billion'] = [np.round(x * exchange_rate['INR'], 2) for x in df['MC_USD_Billion']]
    
    return df

def load_to_csv(df, output_path):
    ''' This function saves the final data frame as a CSV file in
    the provided path. Function returns nothing.'''
    df.to_csv(output_path, index=False)

def load_to_db(df, sql_connection, table_name):
    ''' This function saves the final data frame to a database
    table with the provided name. Function returns nothing.'''
    df.to_sql(table_name, sql_connection, if_exists='replace', index=False)

def run_query(query_statement, sql_connection):
    ''' This function runs the query on the database table and
    prints the output on the terminal. Function returns nothing. '''
    print(query_statement)
    query_output = pd.read_sql(query_statement, sql_connection)
    print(query_output)

''' Here, you define the required entities and call the relevant
functions in the correct order to complete the project. Note that this
portion is not inside any function.'''

# Define the required entities
url = 'https://web.archive.org/web/20230908091635/https://en.wikipedia.org/wiki/List_of_largest_banks'
table_attribs = ['Name', 'MC_USD_Billion']
csv_path = 'https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBMSkillsNetwork-PY0221EN-Coursera/labs/v2/exchange_rate.csv'
output_path = './Largest_banks_data.csv'
db_name = 'Banks.db'
table_name = 'Largest_banks'
log_file = 'code_log.txt'

# Log the initialization
log_progress('Preliminaries complete. Initiating ETL process')

# Task 2: Extract
log_progress('Data extraction complete. Initiating Transformation process')
df = extract(url, table_attribs)
print("Extracted Data:")
print(df)

# Task 3: Transform
log_progress('Data transformation complete. Initiating Loading process')
df = transform(df, csv_path)
print("\nTransformed Data:")
print(df)
print('\nMarket capitalization of the 5th largest bank in billion EUR:')
print(df['MC_EUR_Billion'][4])

# Task 4: Load to CSV
log_progress('Data saved to CSV file')
load_to_csv(df, output_path)

# Task 5: Load to Database
log_progress('SQL Connection initiated')
conn = sqlite3.connect(db_name)
log_progress('Data loaded to Database as a table, Executing queries')
load_to_db(df, conn, table_name)

# Task 6: Run queries
query_statement_1 = f"SELECT * FROM {table_name}"
run_query(query_statement_1, conn)

query_statement_2 = f"SELECT AVG(MC_GBP_Billion) FROM {table_name}"
run_query(query_statement_2, conn)

query_statement_3 = f"SELECT Name from {table_name} LIMIT 5"
run_query(query_statement_3, conn)

log_progress('Process Complete')

conn.close()
log_progress('Server Connection closed')