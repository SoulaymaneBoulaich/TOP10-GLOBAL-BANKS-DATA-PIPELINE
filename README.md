# 🏦 Top 10 Global Banks Data Pipeline

An end-to-end ETL (Extract, Transform, Load) pipeline that compiles and processes market capitalization data for the world's largest banks, with multi-currency conversion capabilities.

## 📊 Project Overview

This project extracts real-time data about the top 10 largest banks in the world ranked by market capitalization (in billion USD), transforms the data into multiple currencies (USD, GBP, EUR, and INR), and loads it into both CSV and SQLite database formats for easy access and analysis.

## 🎯 Objectives

- **Extract** the list of the top 10 largest banks and their market capitalization from Wikipedia
- **Transform** market cap values from USD to GBP, EUR, and INR using live exchange rates
- **Load** the processed data into:
  - CSV file for easy distribution
  - SQLite database for querying and analysis
- **Log** all process steps with timestamps for monitoring and debugging

## 🛠️ Technologies Used

- **Python 3.x**
- **pandas** - Data manipulation and analysis
- **BeautifulSoup4** - Web scraping
- **requests** - HTTP library
- **SQLite3** - Database management
- **NumPy** - Numerical computations

## 📁 Project Structure

```
TOP10-GLOBAL-BANKS-DATA-PIPELINE/
├── banks_project.py          # Main ETL pipeline script
├── exchange_rate.csv          # Exchange rate data (USD to GBP, EUR, INR)
├── Largest_banks_data.csv     # Output CSV file
├── Banks.db                   # SQLite database
├── code_log.txt              # Process execution log
└── README.md                  # Project documentation
```

## 🔄 ETL Pipeline Workflow

### 1. **Extract**
```python
def extract(url, table_attribs):
    # Scrapes Wikipedia page for bank data
    # Extracts bank names and market cap in USD
    # Returns: pandas DataFrame
```
- **Data Source**: [Wikipedia - List of Largest Banks](https://web.archive.org/web/20230908091635/https://en.wikipedia.org/wiki/List_of_largest_banks)
- **Extraction Method**: BeautifulSoup HTML parsing
- **Output**: DataFrame with columns `['Name', 'MC_USD_Billion']`

### 2. **Transform**
```python
def transform(df, csv_path):
    # Reads exchange rates from CSV
    # Converts USD to GBP, EUR, and INR
    # Rounds values to 2 decimal places
    # Returns: Enhanced DataFrame
```
- Adds three new columns:
  - `MC_GBP_Billion`
  - `MC_EUR_Billion`
  - `MC_INR_Billion`
- Uses real exchange rate data for accurate conversions

### 3. **Load**
```python
def load_to_csv(df, output_path):
    # Saves DataFrame to CSV
    
def load_to_db(df, sql_connection, table_name):
    # Loads DataFrame into SQLite database
```
- **CSV Output**: `Largest_banks_data.csv`
- **Database**: `Banks.db` (Table: `Largest_banks`)

### 4. **Query & Analysis**
```python
def run_query(query_statement, sql_connection):
    # Executes SQL queries on the database
    # Prints query results
```

## 📝 Sample SQL Queries

```sql
-- View all bank data
SELECT * FROM Largest_banks;

-- Calculate average market cap in GBP
SELECT AVG(MC_GBP_Billion) FROM Largest_banks;

-- Get top 5 banks by name
SELECT Name FROM Largest_banks LIMIT 5;
```

## 🚀 How to Run

### Prerequisites
```bash
pip install pandas beautifulsoup4 requests numpy
```

### Execution
```bash
python banks_project.py
```

### Expected Output
1. **Console**: Step-by-step progress messages and query results
2. **CSV File**: `Largest_banks_data.csv` with transformed data
3. **Database**: `Banks.db` with `Largest_banks` table
4. **Log File**: `code_log.txt` with timestamped execution log

## 📈 Sample Data Output

| Name | MC_USD_Billion | MC_GBP_Billion | MC_EUR_Billion | MC_INR_Billion |
|------|----------------|----------------|----------------|----------------|
| JPMorgan Chase | 432.92 | 346.34 | 402.62 | 35910.71 |
| Bank of America | 231.52 | 185.22 | 215.31 | 19204.58 |
| ... | ... | ... | ... | ... |

## 🔍 Key Features

- ✅ **Automated Web Scraping**: Extracts live data from Wikipedia
- ✅ **Multi-Currency Support**: Converts to 4 major currencies
- ✅ **Dual Storage**: CSV for portability, SQLite for querying
- ✅ **Comprehensive Logging**: Tracks every step with timestamps
- ✅ **Query Ready**: Pre-configured SQL queries for analysis
- ✅ **Error Handling**: Robust exception management

## 📚 Learning Outcomes

This project demonstrates proficiency in:
- **Data Engineering**: Building production-ready ETL pipelines
- **Web Scraping**: Extracting structured data from HTML
- **Data Transformation**: Currency conversion and data cleaning
- **Database Management**: SQLite operations and SQL queries
- **Python Programming**: pandas, BeautifulSoup, and data manipulation
- **Logging & Monitoring**: Process tracking and debugging

## 🎓 Use Cases

- Financial analysis and reporting
- Market capitalization tracking across currencies
- Database querying for business intelligence
- Data pipeline demonstration for portfolios
- Educational resource for ETL concepts

## 🤝 Contributing

Contributions, issues, and feature requests are welcome! Feel free to check the issues page.

## 📜 License

This project is open source and available under the [MIT License](LICENSE).

## 👤 Author

**Soulaymane Boulaich**
- GitHub: [@SoulaymaneBoulaich](https://github.com/SoulaymaneBoulaich)
- LinkedIn: [Connect with me](https://www.linkedin.com/in/soulaymane-boulaich)

## 🌟 Acknowledgments

- Data source: Wikipedia (List of Largest Banks)
- Exchange rate data: Various financial APIs
- Inspired by real-world financial data engineering challenges

---

⭐ If you found this project helpful, please consider giving it a star!
