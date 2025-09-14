# Land Conflict Watch Web Scraper

A Python project that scrapes conflict-related data from [Land Conflict Watch](https://www.landconflictwatch.org/) using two different approaches:  

1. **Requests + BeautifulSoup** – for static HTML content.  
2. **Selenium** – for dynamic/JavaScript-rendered elements.  

This project was originally created as part of a **web scraping test**, but it demonstrates multiple scraping strategies and can be extended into a general-purpose data collection tool.

## 🚀 Features
- Extracts structured information (conflict stats, values, metadata).  
- Handles **both static and dynamic content**.  
- Uses `requests` + `BeautifulSoup` for efficiency.  
- Uses `Selenium` for JavaScript-rendered elements.  
- Stores extracted information in a clean Python dictionary.  

## 🛠️ Tech Stack
- **Python 3**  
- **Requests** – HTTP requests for static scraping.  
- **BeautifulSoup (bs4)** – HTML parsing & data extraction.  
- **Selenium** – dynamic scraping with a headless browser.  
- **ChromeDriver / GeckoDriver** – required for Selenium.  
