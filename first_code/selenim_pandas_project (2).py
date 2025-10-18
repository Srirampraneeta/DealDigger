#!/usr/bin/env python
# coding: utf-8

# In[15]:


# selenium_pandas_project.py
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import pandas as pd
import time

# ---- Step 1: Setup Chrome WebDriver ----
options = Options()
options.add_argument("--headless")  # Run without opening browser window
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")

driver_path = r"C:/Users/Lenovo/Downloads/chromedriver-win64/chromedriver-win64/chromedriver.exe"
service = Service(driver_path)  # Path to your chromedriver
driver = webdriver.Chrome(service=service, options=options)

# ---- Step 2: Navigate to website ----
url = "https://www.flipkart.com/search?q=laptop"
driver.get(url)
# Wait until product containers appear
WebDriverWait(driver, 10).until(
    EC.presence_of_all_elements_located((By.CSS_SELECTOR, "div[data-id]"))
)
time.sleep(5)  # Wait for page to load

# ---- Step 3: Extract data ----
products = []
prices = []
ratings = []

# Each product card on the page
items = driver.find_elements(By.CSS_SELECTOR, "div[data-id]")

for item in items:
    # Product Name
    try:
        name = item.find_element(By.CSS_SELECTOR,  "div.KzDlHZ").text
    except:
        name = "N/A"

    # Price
    try:
        price = item.find_element(By.CSS_SELECTOR,  "div.Nx9bqj._4b5DiR").text
    except:
        price = "N/A"

    # Rating
    try:
        rating = item.find_element(By.CSS_SELECTOR,"div.XQDdHH").text
    except:
        rating = "N/A"

    # Append to lists
    products.append(name)
    prices.append(price)
    ratings.append(rating)


# In[18]:


# ---- Step 4: Store in Pandas DataFrame ----
data = pd.DataFrame({
    "Product Name": products,
    "Price": prices,
    "Rating": ratings
})
# Step 5: Data Cleaning
# Convert Price column to string first
data["Price"] = data["Price"].astype(str)  # ensure all values are strings
data["Price"] = data["Price"].str.replace("₹", "", regex=False).str.replace(",", "", regex=False)

# Remove rows where Price is 'N/A'
data = data[data["Price"].str.isdigit()]
# Convert to integer
data["Price"] = data["Price"].astype(int)
# ---- Step 6: Analysis ----
print("\n🔹 Top 5 Cheapest Laptops:")
print(data.sort_values(by="Price").head())

print("\n🔹 Average Laptop Price:")
print(data["Price"].mean())

# ---- Step 7: Save results ----
data.to_csv("laptop_data.csv", index=False)
print("\n✅ Data saved to laptop_data.csv")

# ---- Step 8: Close Browser ----
driver.quit()
#data
data = pd.read_csv("laptop_data.csv")
data.head(10)


# In[ ]:




