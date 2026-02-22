# 📰 El País Opinion Scraper – Selenium + BrowserStack Automation

## 📌 Overview

This project demonstrates an end-to-end automation workflow using:

- **Selenium (Python)**
- **RapidAPI (Google Translate API)**
- **BrowserStack Automate**
- **Parallel execution with Python threading**

The solution:

- Scrapes the first **5 opinion articles** from *El País*
- Extracts **titles, full content, and cover images**
- Translates article titles from **Spanish → English**
- Performs **word frequency analysis** on translated headers
- Validates functionality locally
- Executes the same workflow across **5 parallel BrowserStack sessions** (desktop + real mobile devices)

This implementation showcases web automation, API integration, modular architecture, and scalable cross-platform cloud execution.

## 🛠 Tech Stack

- Python 3.12  
- Selenium 4 (W3C compliant)  
- RapidAPI – Google Translate  
- BrowserStack Automate  
- Python Threading  
- python-dotenv  

## 🚀 Features

### 🔎 Web Scraping

- Navigates to:  
  `https://elpais.com/opinion/`
- Extracts the first **5 opinion articles**
- Retrieves:
  - Article title
  - Full article content
  - Cover image
- Handles:
  - Dynamic content
  - Cookie popups

### 🌍 Translation & Text Processing

- Integrates with **RapidAPI (Google Translate API)**
- Translates article titles (Spanish → English)
- Identifies words repeated **more than twice** across translated headers

### 🌐 Cross-Browser Parallel Execution

Runs in parallel across:

- Chrome – Windows 11  
- Firefox – macOS Monterey  
- Edge – Windows 10  
- Safari – iPhone 14 (Real Device)  
- Chrome – Samsung Galaxy S23 (Real Device)

### 📊 Results

- ✅ 5 / 5 sessions passed  
- ✅ 0 errors  
- ✅ 100% automation stability  
- ✅ Desktop + real mobile coverage  

## ⚙ Parallel Execution Strategy

Parallel execution is implemented using **Python threading**.

Each thread:

1. Creates a Remote WebDriver session on BrowserStack  
2. Executes the scraping + translation workflow  
3. Validates successful extraction  
4. Closes the session cleanly  

### Benefits

- Reduced execution time  
- Cross-platform validation  
- Real device compatibility testing  
- Scalable automation design  

## 🔐 Secure Configuration

All credentials are managed via **environment variables**.

Create a `.env` file in the project root:

    RAPIDAPI_KEY=your_rapidapi_key
    RAPIDAPI_HOST=google-translate113.p.rapidapi.com
    BROWSERSTACK_USERNAME=your_browserstack_username
    BROWSERSTACK_ACCESS_KEY=your_browserstack_access_key

- The `.env` file is excluded from version control using `.gitignore`
- No credentials are hardcoded in the source code

## 📂 Project Structure

    browserstack-elpais/
    │
    ├── src/
    │   ├── driver_factory.py
    │   ├── scraper.py
    │   ├── translator.py
    │   ├── analyzer.py
    │   ├── browserstack_runner.py
    │   └── config.py
    │
    ├── images/
    │   ├── article_1.jpg
    │   ├── article_2.jpg
    │   ├── article_3.jpg
    │   ├── article_4.jpg
    │   └── article_5.jpg
    │
    ├── screenshots/
    ├── main.py
    ├── requirements.txt
    ├── .gitignore
    └── README.md

## 🧪 Setup Instructions

### 1️⃣ Clone the repository

    git clone <your-repo-url>
    cd browserstack-elpais

### 2️⃣ Install dependencies

    pip install -r requirements.txt

### 3️⃣ Add your .env file

Create a `.env` file in the project root and add:

    RAPIDAPI_KEY=your_rapidapi_key
    RAPIDAPI_HOST=google-translate113.p.rapidapi.com
    BROWSERSTACK_USERNAME=your_browserstack_username
    BROWSERSTACK_ACCESS_KEY=your_browserstack_access_key

### 4️⃣ Run the project

    python main.py

### 🔄 What the script will do

- Scrape 5 opinion articles locally  
- Save cover images to /images  
- Translate titles  
- Perform word frequency analysis  
- Execute parallel cross-browser testing on BrowserStack

## 📸 Execution Proof

### 🖥 Local Scraping – Article Content
![Local Article](screenshots/output1_terminal.png)

### 🔤 Translation & Word Frequency Analysis
![Translation](screenshots/output2_terminal.png)

### ☁ BrowserStack Build Summary
![Build Summary](screenshots/output2_dashboard.png)

### 📱 Cross-Platform Device Execution
![Devices](screenshots/output1_dashboard.png)

## 📊 BrowserStack Build Result

- 5 / 5 sessions passed  
- 0 failures  
- 100% automation stability  
- Real desktop + mobile coverage

## ✅ Summary

This project demonstrates:

- Real-world web scraping  
- Third-party API integration  
- Secure credential handling  
- Text processing & analysis  
- Parallel execution  
- Cross-browser cloud validation  
- Real mobile device testing  

The architecture is modular, scalable, and production-oriented.
