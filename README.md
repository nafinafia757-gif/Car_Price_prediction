# 🚗 Used Car Price Prediction

A Machine Learning based web application that predicts the estimated resale price of a used car based on its specifications.

The application is developed using **Python, Pandas, Scikit-learn, Joblib, and Streamlit** and provides an interactive interface where users can enter vehicle details and get an estimated used-car price.

## 🌐 Live Streamlit Application

👉 [Click here to use the Used Car Price Prediction App](https://carpriceprediction-bx2qxar5vne3a2lrdejp67.streamlit.app/)

---

# 📌 Project Overview

The **Used Car Price Prediction** project aims to predict the resale price of used cars using Machine Learning.

Used-car prices depend on several factors such as:

- Brand
- Model
- Manufacturing Year
- Kilometers Driven
- Fuel Type
- Transmission
- Owner Type
- Body Type
- Engine Type
- Number of Cylinders
- Wheel Base
- Kerb Weight
- Maximum Power
- Maximum Torque

A **Random Forest Regression** model is trained using these features to estimate the price of a used car.

The trained model is integrated into a **Streamlit web application**, allowing users to interact with the model through a simple and user-friendly interface.

---

# 🎯 Project Objective

The main objectives of this project are:

1. To analyze used-car data.
2. To preprocess and clean the dataset.
3. To identify useful features for price prediction.
4. To build a Machine Learning regression model.
5. To predict the resale price of used cars.
6. To develop an interactive Streamlit application.
7. To deploy the application online.
8. To demonstrate a real-world Machine Learning application.

---

# 🛠️ Technologies Used

- **Python**
- **Pandas**
- **NumPy**
- **Scikit-learn**
- **Joblib**
- **Streamlit**
- **Git**
- **GitHub**

---

# 🤖 Machine Learning Model

The project uses a:

### Random Forest Regressor

The model is implemented inside a Scikit-learn Pipeline.

The pipeline contains:

1. Data preprocessing
2. Numerical feature scaling
3. Categorical feature encoding
4. Random Forest Regression

### Numerical Features

- myear
- km
- No of Cylinder
- Wheel Base
- Kerb Weight
- Max Power Delivered
- Max Torque Delivered

### Categorical Features

- fuel
- oem
- model
- transmission
- owner_type
- body
- carType
- Engine Type

### Preprocessing

Numerical features are standardized using:

StandardScaler

Categorical features are encoded using:

OneHotEncoder

with:

handle_unknown="ignore"

The preprocessing and trained model are stored together in a single Machine Learning pipeline.

---

## Project Workflow
The project was developed through the following steps:

### Step 1: Data Collection

A used-car dataset containing information about different vehicles was used for the project.
The dataset contains vehicle details such as brand, model, year, kilometers, fuel type, engine specifications, and other features.
Step 2: Data Preprocessing
The dataset was inspected and cleaned before training the model.
The preprocessing included:
1. Handling missing values
2. Filling numerical missing values using median
3. Filling categorical missing values using mode
4. Removing columns with excessive missing values
5. Removing unnecessary columns
6. Preparing the dataset for Machine Learning
   
## Step 3: Feature Selection

Important features that can influence used-car prices were selected.
The final features include:

- Manufacturing Year
- Kilometers Driven
- Fuel
- Brand
- Model
- Transmission
- Owner Type
- Body Type
- Car Type
- Engine Type
- Number of Cylinders
- Wheel Base
- Kerb Weight
- Maximum Power
- Maximum Torque
  
## Step 4: Data Transformation

Numerical features were scaled using StandardScaler.
Categorical features were converted into numerical form using OneHotEncoder.
This allows the Machine Learning model to work with both numerical and categorical data.

## Step 5: Model Training

A Random Forest Regressor was selected for predicting the used-car price.

The model was trained using the processed dataset.
Random Forest was chosen because it can handle:

- Non-linear relationships
- Multiple features
- Numerical and categorical information after encoding
- Complex relationships between vehicle specifications and price
  
## Step 6: Model Saving

After training, the complete Machine Learning pipeline was saved using Joblib.
The model was compressed to reduce file size.

The final model file is:
final_car_price_model_compressed.pkl

## Step 7: Streamlit Application Development
A Streamlit application was developed to provide an interactive interface.

Users can select:
- Brand
- Model
- Engine Type
- Fuel Type
- Transmission
- Owner Type
- Body Type
- Car Type
- Manufacturing Year
- Kilometers Driven
  
- The application also allows users to review technical specifications such as:
  
- Number of Cylinders
- Wheel Base
- Kerb Weight
- Maximum Power
- Maximum Torque
  
## Step 8: Price Prediction

After entering the vehicle details, the user can click:
PREDICT CAR PRICE
The selected information is passed to the trained Machine Learning pipeline.
The model then predicts the estimated resale price.

## Step 9: Deployment
The Streamlit application was deployed using Streamlit Community Cloud.
The application is connected to the GitHub repository.
Whenever the project is updated and pushed to GitHub, the deployed application can be updated accordingly.

## Streamlit Deployment  

The application was deployed using Streamlit Community Cloud.
Deployment Process
Create the project in VS Code.
Create a Git repository.
Add the required project files.
Push the project to GitHub.
Connect GitHub with Streamlit Community Cloud.
Select the repository.
Select the required branch.
Select app.py as the main file.
Deploy the application.
Access the application through the generated Streamlit URL.

## Live Application
Open Used Car Price Prediction App⁠�

## Example Prediction
For example, when selecting a BMW 3 Series with specific vehicle details, the model can generate an estimated price.
Example:
Predicted Price: ₹32,94,830
Approximately:
₹32.95 Lakh
The prediction depends on the input features provided to the model.

## Challenges 

Several challenges were encountered during the development of this project.
1. Handling Missing Values
   
The dataset contained missing values in different columns.
These were handled using appropriate techniques such as:
Median imputation for numerical features
Mode imputation for categorical features

2. High Number of Categorical Features

The dataset contained many categorical columns such as brand, model, fuel, transmission, and body type.
These features needed to be converted into numerical representations using OneHotEncoder.

3. Large Model File Size

The initial trained Machine Learning model was very large.
To make deployment easier, the model was compressed using Joblib.
The compressed model was significantly smaller and easier to store in GitHub.

4. Connecting the Model with Streamlit
   
The trained Machine Learning model needed to be integrated correctly with the Streamlit application.
The input features provided by the user had to match the features used during model training.

5. Handling Unknown Categories
   
Users may select categories that were not present during model training.
To avoid errors, OneHotEncoder was configured with:
handle_unknown="ignore"

6. Deployment
   
Deploying the application required ensuring that:
Required files were available
requirements.txt was correctly configured
The model file was included
The Streamlit application loaded the correct model file

## Advantages
The project provides several advantages:

Easy-to-use interface

Fast price prediction

Automated Machine Learning prediction

Uses multiple vehicle features

No Machine Learning knowledge is required for the user

Can be accessed through a web browser

Can help users estimate used-car prices

Demonstrates a complete end-to-end Data Science workflow

## Real-World Applications

This type of Machine Learning system can be useful in several real-world scenarios.

- Used Car Buyers

Buyers can get an approximate idea of the market value of a used car before purchasing.

- Used Car Sellers

Sellers can estimate a reasonable resale price for their vehicle.

- Car Dealerships
  
Dealerships can use price prediction systems to support vehicle valuation and pricing decisions.

- Online Car Marketplaces

Used-car platforms can integrate similar Machine Learning models to automatically estimate vehicle prices.

- Vehicle Valuation Systems
  
Automobile companies and financial organizations can use predictive models for vehicle valuation and related services.

## Limitations
Although the application provides useful predictions, it has some limitations.
1. Dataset Dependency
The prediction quality depends on the quality and size of the training dataset.
2. Market Changes
Used-car prices can change over time due to market demand, economic conditions, and new vehicle launches.
3. Vehicle Condition
The model may not fully capture factors such as:
Accident history
Vehicle condition
Service history
Tyre condition
Interior condition
Exterior condition
4. Location
Used-car prices can vary depending on the city and region.
The current model may not fully account for location-based price differences.
5. Prediction is an Estimate
The predicted price is only an estimated value and should not be considered an official market valuation.
## Future Improvements
The project can be improved further by:
Adding more recent car data
Adding location as a feature
Including accident history
Including service history
Adding vehicle condition
Comparing multiple Machine Learning algorithms
Hyperparameter tuning
Improving model accuracy
Adding visual analytics
Adding price comparison with market listings
Adding automatic model recommendations
## Real-World Impact
This project demonstrates how Machine Learning can be used to solve a practical problem in the automobile industry.
Instead of manually estimating a used-car price, users can enter vehicle details and receive an instant estimated price.
It demonstrates the complete workflow of a Data Science project:
Data → Preprocessing → Feature Engineering → Model Training → Prediction → Web Application → Deployment
## Conclusion
The Used Car Price Prediction project successfully demonstrates the implementation of an end-to-end Machine Learning solution.
A Random Forest Regression model was trained using important vehicle features and integrated into an interactive Streamlit application.
The application allows users to enter vehicle information and receive an estimated resale price instantly.
The project also demonstrates important real-world Data Science skills including:
Data preprocessing
Feature selection
Machine Learning
Model serialization
Streamlit development
Git and GitHub
Cloud deployment
Overall, this project shows how Machine Learning can be transformed into a practical web-based application that can assist users in estimating used-car prices.
