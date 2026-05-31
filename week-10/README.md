# Heart Disease Prediction

This repository contains a Heart Disease Prediction project that utilizes data analysis and machine learning techniques to predict the likelihood of heart disease. The project is designed to assist healthcare providers in identifying high-risk individuals, enabling them to make informed decisions for preventive care.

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

The Heart Disease Prediction project aims to develop a predictive model that estimates the risk of heart disease based on patient data. This project covers data preprocessing, feature engineering, model training, evaluation, and deployment to deliver actionable insights.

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
   git clone https://github.com/Shiva-programmer-2008/Heart_Disease_Prediction.git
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
Execute the main script to run the heart risk analysis:
  
     python main.py
     
3. **View Results:**
The results will be saved in the results folder, including model performance metrics and visualizations.

## Data Sources
**This project uses the following datasets:**

  Kaggle Heart Risk Dataset (provide specific dataset link if applicable)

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
1. **Building the files required: app.py: flask code, requirements.txt: contains required libraries, heart_disease_dataset.csv: The required dataset for this model, train_model.py: code to test the file, Dockerfile: contains commands to be run in docker**
2. **Create a new item under Freestyle Project type in Jenkins.**
3. **Paste the github repository url that contains all teh required file**
4. **Add Execute windows batch command in Build Steps**
5. **Build now & visualize the console output.**


<img width="1276" alt="image" src="https://github.com/user-attachments/assets/fb446e62-25cf-48c7-8b13-61fb928cbc89">


# Heart Disease Prediction with Docker

This repository contains a Heart Disease Prediction project that utilizes Docker for seamless deployment and management. The project aims to predict the risk of heart disease using data analysis and machine learning techniques, helping healthcare providers make data-driven decisions.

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

The Heart Disease Prediction project is designed to build a predictive model that estimates heart disease risk based on patient data. This project includes data preprocessing, exploratory data analysis (EDA), model training, and evaluation. Docker is used to ensure a consistent environment for both development and deployment.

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
   git clone https://github.com/Shiva-programmer-2008/Heart_Disease_Prediction.git
   
2. **Navigate to the project directory**
    ```bash
   cd Heart_Disease_Prediction
   
3. **Build the Docker Image:**
   ```bash
   docker build -t heart_disease_prediction .
•	Ensure you have a Dockerfile in the project directory. Then run:

## Running the Docker Container
1. **Run the Docker Container:**
   ```bash
   docker run -d -p 5000:5000 heart_disease_prediction
•  This command runs the container in detached mode and maps port 5000 on your local machine to port 5000 on the container (adjust the ports as necessary).
2. **Access the Application:**
•	Open your web browser and go to http://localhost:5000 to access the Heart Disease Predection application.

## Usage
1.	**Load the Dataset:**
o	Place the required dataset files in the data folder within your project directory.
2.	**Run Analysis:**
o	The application will automatically run the credit risk analysis upon starting. Check the logs for details.
3.	**View Results:**
o	Results will be generated and can be accessed via the web interface.

## Data Sources
This project uses datasets for heart risk assessment. Ensure to comply with any licensing agreements:
•	Kaggle Marketing Recommendation Engines Dataset (provide specific dataset link if applicable)

## Contributing
Contributions are welcome! To contribute:
1.	Fork the repository.
2.	Create a new branch (git checkout -b feature-branch).
3.	Make your changes and commit them (git commit -m 'Add new feature').
4.	Push to the branch (git push origin feature-branch).
5.	Open a pull request.

![Screenshot 2024-10-24 152339](https://github.com/user-attachments/assets/ed4591a7-c343-4758-894f-e59f45166d16)


![Screenshot 2024-10-14 184409](https://github.com/user-attachments/assets/43f83e10-2282-44bd-a41b-6848ea7a457f)

# Heart Disease Prediction - Selenium Testing

This repository contains Selenium tests for the Heart Disease Prediction web application. Selenium is used to automate web application testing, ensuring effective validation of the application's functionalities.

---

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
   git clone https://github.com/Shiva-programmer-2008/Heart_Disease_Prediction.git

2. **Open the Terminal: Navigate to the directory where your test script is located.**

3. **Run the Test Script: Use the following command to execute the test script:**
   python test_heart_disease_prediction.py

## Troubleshooting
**WebDriver Not Found: Ensure the WebDriver executable is correctly set in your system PATH.**
**Element Not Found: If an element cannot 
