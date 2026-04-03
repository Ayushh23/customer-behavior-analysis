# Customer Behavior Analysis

This project analyzes customer shopping behavior using **Python**, **PostgreSQL**, and **Power BI**. It cleans and preprocesses raw shopping data, engineers new features, and loads the refined data into a database for further visualization.

## Project Structure

- `customer_shopping_behavior.csv`: The raw dataset containing customer shopping records.
- `customer_behaviour_analysis.py`: The Python script responsible for data cleaning, feature engineering, and loading the data into a PostgreSQL database.
- `Customer Behavior Dashboard.pbix`: A Power BI file that provides interactive visualizations and insights based on the processed data.
- `README.md`: Project documentation.

## Features & Workflow

The Python script (`customer_behaviour_analysis.py`) performs the following operations:
1. **Data Loading**: Reads the raw CSV dataset into a Pandas DataFrame.
2. **Data Cleaning**: 
   - Imputes missing `Review Rating` values with the median rating per product category.
   - Standardizes column names making them lowercase and replacing spaces with underscores.
3. **Feature Engineering**:
   - Creates an `age_group` column by grouping the customers' ages into four quantiles (Young Adult, Adult, Middle-aged, Senior).
   - Maps descriptive frequencies (e.g., 'Weekly', 'Monthly') into a numeric `purchase_frequency_days` column.
4. **Data Reduction**: Drops redundant columns like `promo_code_used`.
5. **Database Integration**: Connects to a PostgreSQL instance and loads the pipeline's output into the `customer` table.

## Prerequisites

To run this pipeline, you will need:
- **Python 3.x**
- **PostgreSQL** installed and running on your local machine
- **Power BI Desktop** (for viewing the dashboard)
- Python packages requirements:
  ```bash
  pip install pandas sqlalchemy psycopg2 python-dotenv
  ```

## How to Run

1. **Set Up PostgreSQL**: Ensure your PostgreSQL server is running. Create a new database named `customer_behaviour` (or update your configuration to match an existing one).
2. **Setup Environment Variables**: We use environment variables to store credentials securely.
   - Create a copy of `.env.example` and rename it to `.env`
   - Open `.env` and fill in your PostgreSQL credentials:
     ```env
     DB_USER=postgres
     DB_PASSWORD=your_actual_password_here
     DB_HOST=localhost
     DB_PORT=5432
     DB_NAME=customer_behaviour
     ```
3. **Execute the Script**: Run the Python script to process the CSV data and upload it to the database:
   ```bash
   python customer_behaviour_analysis.py
   ```
4. **View Dashboards**: Open the provided `Customer Behavior Dashboard.pbix` with Power BI. Make sure its data source is securely connected to the newly created PostgreSQL table.

## License

This is for educational and analytical purposes.
