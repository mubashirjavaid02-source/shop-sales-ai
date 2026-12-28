# shop-sales-ai

A small Python notebook that looks at one week of sales at Sunrise Mart.

## Results
- Total sales: 38900
- Average sale per day: 5557.14
- Highest sale: 7800

## How to run
Open shop_sales.ipynb in Google Colab or VS Code and run the cells from top to bottom.

## What I did and why
I stored the seven daily sales in a Python list so the numbers stay together. I used sum() for the total, divided it by len() for the average, and used max() for the highest sale. These built-in functions keep the code short and easy to read.
## Task 2: Cleaning the sales table
 
Notebook: `clean_sales.ipynb`

What I did and why:
- Removed one repeated row (Wed, Bread), because it would count the same sale twice.
- Filled the missing Eggs quantity (Tue) with 7, the median of the other Eggs sales. This is an estimate.
- Added a Sale Amount column (Price x Quantity).
