# Telecom Customer Churn Prediction

## Overview

This project analyzes customer churn in the Indian telecom sector using machine learning techniques. The analysis combines demographic data and usage patterns from four major telecom providers (Airtel, Reliance Jio, Vodafone, and BSNL) to predict customer churn and provide actionable insights for retention strategies.

## Business Context

The Indian telecommunications industry is highly competitive, with frequent customer switching between providers. This predictive model helps telecom companies:

- Identify customers at risk of churning proactively
- Develop targeted retention campaigns
- Optimize resource allocation for customer service
- Improve overall customer satisfaction and reduce revenue loss

## Dataset

The analysis uses two datasets from [Kaggle](https://www.kaggle.com/datasets/abdelazizsami/assessing-customer-churn-using-machine-learning):

- **Demographics**: Customer information including telecom partner, gender, state, city, and registration details
- **Usage**: Call and data usage patterns

The datasets are automatically downloaded using the provided script.

## Methodology

### Exploratory Analysis
- Data loading and initial exploration
- Churn distribution analysis
- Feature visualization (boxplots, correlation heatmap)
- Categorical feature analysis (churn rates by partner, gender, state)

### Data Preparation
- Categorical encoding using one-hot encoding
- Feature scaling with StandardScaler
- Train-test split (80-20)

### Modeling
Two machine learning models are implemented and compared:

1. **Logistic Regression** - Baseline linear model
2. **XGBoost** - Tree-based ensemble model with hyperparameter tuning

### Evaluation Metrics
- Accuracy, Precision, Recall, F1-Score
- ROC-AUC and Precision-Recall AUC (particularly suitable for imbalanced data)

## Key Findings

- **Churn Rate**: Approximately 20% of customers churn
- **Best Model**: XGBoost outperforms Logistic Regression with ROC-AUC of ~0.88
- **Important Features**:
  - Usage patterns (data consumption, call minutes)
  - Demographic factors (state, telecom partner)
  - Gender and registration events

## Installation

1. Clone this repository:
```bash
git clone https://github.com/your-username/telecom-churn-prediction.git
cd telecom-churn-prediction
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Download the datasets:
```bash
python download_data.py
```

## Usage

1. Open the Jupyter notebook:
```bash
jupyter notebook notebook.ipynb
```

2. Run all cells to reproduce the analysis

## Project Structure

```
.
├── notebook.ipynb              # Main analysis notebook
├── requirements.txt            # Python dependencies
├── data/                       # Dataset files (created by download_data.py)
│   ├── download_data.py        # Script to download datasets
│   ├── telecom_demographics.csv
│   └── telecom_usage.csv
├── README.md                   # Project documentation
└── assets/                     # Additional resources
```

## Results Interpretation

The XGBoost model demonstrates superior performance for churn prediction, particularly effective for imbalanced classification tasks. Feature importance analysis reveals that usage patterns are the strongest predictors of churn, suggesting that heavy users may be more price-sensitive or seeking better value propositions.

## Strategic Recommendations

1. **Implement Predictive Retention System**: Deploy the XGBoost model for real-time churn scoring
2. **Targeted Retention Campaigns**: Focus on heavy data users and high-churn regions
3. **Operational Improvements**: Monitor usage patterns and establish customer feedback loops

## Limitations and Future Work

- Analysis limited to available features; additional data could enhance accuracy
- Model assumes static relationships; time-series analysis could capture evolving behaviors
- External factors like market competition and economic conditions not captured

## License

This project is licensed under the MIT License - see the LICENSE file for details.