# Marketing Recommendation Engines

This repository contains a Marketing Recommendation Engines project designed to evaluate the creditworthiness of individuals or organizations. The project utilizes various data analysis and machine learning techniques to assess credit risk, providing insights for financial institutions to make informed lending decisions.

---

## Table of Contents

- [Project Overview](#project-overview)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Usage](#usage)
- [Data Sources](#data-sources)
- [Model Development](#model-development)
- [Results](#results)
- [Contributing](#contributing)

---

## Project Overview

The Marketing Recommendation Engines  project aims to develop a model that can predict the likelihood of a borrower defaulting on a loan. The project involves data preprocessing, feature engineering, model training, evaluation, and deployment.

### Key Features

- Data preprocessing and cleaning
- Exploratory data analysis (EDA)
- Machine learning model selection and training
- Evaluation metrics for model performance
- Visualization of results

---

## Prerequisites

Before running this project, ensure you have the following software installed:

- Python 3.7 or later
- Pip (Python package installer)

## Installation
1. **Clone the repository:**
   ```bash
   git clone https://github.com/Shiva-programmer-2008/marketing_recommendation_engines.git

2. **Navigate to the project directory**
    ```bash
   cd repository-name
   
3. **Install dependencies: If you have a requirements.txt file**
   ```bash
   pip install -r requirements.txt

# Usage
1. **Load the Dataset:**
The dataset is expected to be in the data folder. Ensure that you have the required CSV files.

2. **Run the Analysis:**
Execute the main script to run the credit risk analysis:
  
     python main.py
     
3. **View Results:**
The results will be saved in the results folder, including model performance metrics and visualizations.

## Data Sources
**This project uses the following datasets:**

  Kaggle Credit Risk Dataset (provide specific dataset link if applicable)

Make sure to comply with the licensing agreements of any datasets used.

## Model Development
The model development process includes the following steps:
1. **Data Exploration: Analyze the dataset to understand its structure and contents.**
2. **Preprocessing: Clean and prepare the data for modeling, including handling missing values and encoding categorical variables.**
3. **Model Selection: Choose appropriate machine learning algorithms (e.g., Logistic Regression, Random Forest, etc.) based on project goals.**
4. **Training: Train the model on the prepared dataset.**
5. **Evaluation: Evaluate model performance using metrics like accuracy, precision, recall, and ROC-AUC.**
   
## Results
•	Model performance metrics
•	Visualizations of important features
•	Comparison of different models

## Contributing
**Contributions are welcome! Please follow these steps to contribute:**
1.	Fork the repository.
2.	Create a new branch (git checkout -b feature-branch).
3.	Make and commit your changes (git commit -m 'Add new feature').
4.	Push to the branch (git push origin feature-branch).
5.	Open a pull request.

# JENKINS
**Steps:**
1. **Building the files required: app.py: flask code, requirements.txt: contains required libraries, JenkinFile: contains commands to be run in Jenkins, test_app.py: code to test app.py file.dataset csv file(marketing-recommendation-engines.csv), Docker File**
2. **Create a new item in Jenkins with the desired name in Pipeline item type.**
3. **Select GitHub hook trigger for GITScm polling**
4. **Select Pipeline script from SCM in the pipeline section**
5. **Paste the github repository url that contains all teh required files**
6. **Save the configurations**
7. **Build now & visualize the console output.**


![Screenshot 2024-10-25 230838](https://github.com/user-attachments/assets/84de8320-33f8-4af3-adc4-722cb96c077f)


# Marketing Recommendation Engines with Docker

This repository contains a Marketing Recommendation Engines project that utilizes Docker for easy deployment and management. The project aims to evaluate the creditworthiness of individuals or organizations through data analysis and machine learning techniques.

---

## Table of Contents

- [Project Overview](#project-overview)
- [Prerequisites](#prerequisites)
- [Docker Installation](#docker-installation)
- [Building the Docker Image](#building-the-docker-image)
- [Running the Docker Container](#running-the-docker-container)
- [Usage](#usage)
- [Data Sources](#data-sources)
- [Contributing](#contributing)


---

## Project Overview

The Marketing Recommendation Engines project is designed to build a predictive model that assesses the risk of loan default. This project includes data preprocessing, exploratory data analysis (EDA), model training, and evaluation. Using Docker ensures a consistent environment for development and deployment.

### Key Features

- Dockerized application for easy setup
- Data preprocessing and cleaning
- Exploratory data analysis (EDA)
- Machine learning model training and evaluation
- Results visualization

---

## Prerequisites

Before you begin, ensure you have the following software installed:

- [Docker](https://docs.docker.com/get-docker/) (Docker Desktop for Windows, macOS, or Docker Engine for Linux)

---

## Docker Installation

1. **Install Docker**:
   - Follow the instructions on the [Docker installation page](https://docs.docker.com/get-docker/) to install Docker on your operating system.

2. **Verify Docker Installation**:
   - Open your terminal or command prompt and run:
   ```bash
   docker --version

## Installation
1. **Clone the repository:**
   ```bash
   git clone https://github.com/Shiva-programmer-2008/marketing_recommendation_engines.git

2. **Navigate to the project directory**
    ```bash
   cd credit_risk_management
   
3. **Build the Docker Image:**
   ```bash
   docker build -t Marketing_Recommendation_Engines .
•	Ensure you have a Dockerfile in the project directory. Then run:

## Running the Docker Container
1. **Run the Docker Container:**
   ```bash
   docker run -d -p 5000:5000 Marketing_Recommendation_Engines
•  This command runs the container in detached mode and maps port 5000 on your local machine to port 5000 on the container (adjust the ports as necessary).
2. **Access the Application:**
•	Open your web browser and go to http://localhost:5000 to access the Marketing Recommendation Engines application.

## Usage
1.	**Load the Dataset:**
o	Place the required dataset files in the data folder within your project directory.
2.	**Run Analysis:**
o	The application will automatically run the credit risk analysis upon starting. Check the logs for details.
3.	**View Results:**
o	Results will be generated and can be accessed via the web interface.

## Data Sources
This project uses datasets for credit risk assessment. Ensure to comply with any licensing agreements:
•	Kaggle Marketing Recommendation Engines Dataset (provide specific dataset link if applicable)

## Contributing
Contributions are welcome! To contribute:
1.	Fork the repository.
2.	Create a new branch (git checkout -b feature-branch).
3.	Make your changes and commit them (git commit -m 'Add new feature').
4.	Push to the branch (git push origin feature-branch).
5.	Open a pull request.


![Screenshot 2024-10-09 022005](https://github.com/user-attachments/assets/1f7ad12d-4810-428e-bf1f-c43f14cf28eb)

# Marketing_Recommendation_Engines - Selenium Testing

This repository contains Selenium tests for the Credit Risk Management web application. Selenium is used to automate web applications for testing purposes, allowing for effective validation of the application's functionality.

## Table of Contents

- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Running Selenium Tests](#running-selenium-tests)
- [Example Test Script](#example-test-script)
- [Troubleshooting](#troubleshooting)

## Prerequisites

Before running the Selenium tests, ensure you have the following installed:

- Python 3.x
- [Selenium](https://www.selenium.dev/) Python package
- A compatible web browser (e.g., Google Chrome or Firefox)
- Corresponding WebDriver (e.g., ChromeDriver or GeckoDriver)

## Installation

1. **Install Python**:
   Download and install Python from the [official Python website](https://www.python.org/downloads/).

2. **Install Required Libraries**:
   Use `pip` to install Selenium:

   ```bash
   pip install selenium
   
**Download WebDriver: Download the WebDriver for your browser:**

•	ChromeDriver: ChromeDriver Download
•	GeckoDriver for Firefox: GeckoDriver Releases

**Make sure the WebDriver executable is in your system’s PATH or specify its path in your test scripts.**


## Running Selenium Tests
**To run the Selenium tests for the Credit Risk Management application, follow these steps:**
1. **Clone the repository:**
   ```bash
   git clone https://github.com/Shiva-programmer-2008/marketing_recommendation_engines.git

2. **Open the Terminal: Navigate to the directory where your test script is located.**

3. **Run the Test Script: Use the following command to execute the test script:**
   python test_credit_risk.py

## Troubleshooting
**WebDriver Not Found: Ensure the WebDriver executable is correctly set in your system PATH.**
**Element Not Found: If an element cannot be located, ensure that the selector used (e.g., name, ID) matches the HTML structure of your application.**

![Screenshot 2024-10-10 003055](https://github.com/user-attachments/assets/fbda009c-aa19-4a10-9ddf-f395af0ca282)

