# ML Automated Pipeline Dashboard

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![Machine Learning](https://img.shields.io/badge/Machine%20Learning-Scikit_Learn-orange)
![Streamlit](https://img.shields.io/badge/UI-Streamlit-red)

## About the Project
Built as part of my learning journey in ML pipeline automation. This project was developed to understand and practically implement the end-to-end lifecycle of a machine learning workflow. It abstracts the complexities of data ingestion, transformation, and model evaluation into an easy-to-use web interface.

## Key Features
* **Automated Data Ingestion**: Seamlessly upload and split raw datasets for training and testing.
* **Intelligent Data Transformation**: Handles missing values, scaling, and categorical encoding dynamically.
* **AutoML Training**: Trains and evaluates multiple models (Regression, Classification, Clustering) and automatically identifies the best performing one.
* **Interactive UI**: Built with Streamlit for a user-friendly and intuitive experience.
* **Comprehensive Logging and Exception Handling**: Robust tracking of pipeline actions for easy debugging.

## Tech Stack
* **Language:** Python
* **Libraries:** Pandas, NumPy, Scikit-Learn, ydata-profiling
* **Frontend:** Streamlit

## Setup Instructions
1. Clone the repository:
   ```bash
   git clone https://github.com/AkankshaMishra2/MLAutomatedPipeline.git
   cd MLAutomatedPipeline
   ```

2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On Mac/Linux:
   source venv/bin/activate
   ```

3. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## How to Run the Project
Start the Streamlit server to launch the dashboard:
```bash
streamlit run app.py
```
Open the provided local URL in your browser, upload a CSV dataset, select the problem type, and run the complete analysis pipeline.

## Example Workflow
1. **Upload**: Select your raw CSV file containing features and a target column.
2. **Configure**: Enter the task type (e.g., classification) and the target column name.
3. **Execute**: Click "Run Analysis Pipeline" to initiate the modular ML components.
4. **Insights**: Review the EDA report and see a comparison dataframe highlighting the best model.

## Future Improvements
* Integerate hyperparameter tuning using GridSearch or RandomSearch.
* Add support for deep learning evaluation models (TensorFlow/PyTorch).
* Expand cloud deployment integrations (AWS/GCP/Azure).
