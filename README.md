# Data Pipeline Automation (Job Listings Scraper)

## Overview

This project is a fully automated data pipeline designed to scrape job listings from dynamic websites. It uses Python and Selenium to navigate Indeed.com, extract job market data for "Python Developer" roles in Pakistan, and then processes this data using Pandas and NumPy.

The primary goal of this project is to demonstrate skills in web scraping, data cleaning, data transformation, and automation. The cleaned data is structured and saved into a CSV file, ready for analysis or storage.

## Features

- **Dynamic Web Scraping**: Utilizes Selenium to effectively scrape data from modern, JavaScript-heavy websites.
- **Multi-Page Scraping**: Automatically navigates through multiple pages of job listings to gather a high volume of data.
- **Data Cleaning & Structuring**: Employs Pandas and NumPy to clean the raw scraped data by handling missing values, removing duplicates, and structuring it into a clean, usable format.
- **Automated Data Export**: The final, cleaned dataset is exported to a uniquely named CSV file using the current timestamp.
- **Robust & Resilient**: Includes error handling to manage cases where elements are not found, ensuring the scraper runs smoothly without crashing.

## Technologies Used

- **Language**: Python 3.x
- **Web Scraping**: Selenium, WebDriver Manager
- **Data Manipulation**: Pandas, NumPy
- **File I/O**: Python's built-in libraries

## Setup and Installation

Follow these steps to set up the project on your local machine.

### 1. Prerequisites

Make sure you have Python 3.7 or newer installed on your system. You can download it from [python.org](https://www.python.org/downloads/).

### 2. Clone the Repository

Clone this repository to your local machine using the following command:
```bash
git clone <your-repository-url>
cd <repository-folder-name>
```

### 3. Create a Virtual Environment (Recommended)

It's a best practice to create a virtual environment to keep project dependencies isolated.
```bash
# For Windows
python -m venv venv
venv\Scripts\activate

# For macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 4. Install Dependencies

Install all the required libraries using the `requirements.txt` file.
```bash
pip install -r requirements.txt
```

## How to Run

Once the setup is complete, you can run the scraper with a single command:
```bash
python indeed_scraper.py
```
The script will start, open a Chrome browser, scrape the data, and save it in a CSV file in the project's root directory.

## Project Structure

```
.
├── indeed_scraper.py      # The main Python script for the scraper.
├── requirements.txt       # A list of all Python dependencies.
└── README.md              # The documentation you are currently reading.
```

## Output

The script generates a CSV file named `indeed_job_listings_YYYYMMDD_HHMMSS.csv` containing the following columns:
- `Title`: The job title.
- `Company`: The name of the company.
- `Location`: The geographical location of the job.
