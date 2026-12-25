# Contributions

| Member | Main responsibilities |
|--------|-----------------------|
| Abdelrahman Mohamed Ahmed Abdelraouf | Full project (data loading, cleaning, EDA, modeling, evaluation, Streamlit app, and README) |

## Details

### Abdelrahman Mohamed Ahmed Abdelraouf
- Loaded `used_cars.csv` and explored missing values and duplicates.
- Cleaned `price`, `mileage`, and brand names, and removed extreme outliers above $1,000,000.
- Built plots to understand prices, mileage, model year, brands, and feature correlations.
- Compared Linear Regression, Decision Tree, Random Forest, and Gradient Boosting using the dataset features (`brand`, `model_year`, `mileage`, `fuel_type`, `accident`, `clean_title`).
- Tuned the Random Forest model using `GridSearchCV` and saved the model and helper files with `joblib`.
- Built and connected the Streamlit app (`app.py`, `model/predict.py`) and updated `README.md`.
