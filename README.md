# Used Car Price Prediction

A simple Machine Learning project that predicts the price of a used car from its brand, model year, mileage, fuel type, accident history, and clean title.

Route AI/ML Final Projects - Project 3.2 (Car Price Prediction).

![App screenshot](docs/app_screenshot.png)

## What this project does

1. **Data Cleaning:** Converts `price` and `mileage` to numbers, fixes short brand names (`Land` -> `Land Rover`, `Alfa` -> `Alfa Romeo`, `Aston` -> `Aston Martin`), fills missing text values with `"Unknown"`, and removes 3 extreme cars priced above $1,000,000.
2. **Preprocessing:** Uses the ready-made columns (`brand`, `model_year`, `mileage`, `fuel_type`, `accident`, `clean_title`), splits the data into train (80%) and test (20%), fills missing numbers with the **training median**, and converts categorical columns to numbers using `pd.get_dummies()`.
3. **Models Compared:** Linear Regression, Decision Tree, Random Forest, and Gradient Boosting (trained on `log(1 + price)` so the price distribution is less skewed).
4. **Saving & Deployment:** Saves the trained model and helper files in `model/` using `joblib`, then loads them in a simple Streamlit web app (`app.py`).

## Project Structure

```
.
├── app.py                          # Streamlit web app
├── Car_Price_Prediction.ipynb      # Main notebook (EDA, cleaning, models, saving)
├── used_cars.csv                   # Dataset (4,009 cars)
├── model/
│   ├── __init__.py
│   └── predict.py                  # Loads saved files and predicts price
├── docs/app_screenshot.png
├── requirements.txt
├── CONTRIBUTIONS.md
└── README.md
```

## How to Run

### 1. Install libraries
```bash
pip install -r requirements.txt
```

### 2. Run the notebook first (important!)
Open `Car_Price_Prediction.ipynb` in Jupyter Notebook or VS Code and click **Run All**.  
This will train the model and create the saved `.pkl` files inside the `model/` folder:
- `model/car_price_model.pkl`
- `model/model_columns.pkl`
- `model/medians.pkl`
- `model/car_options.pkl`
- `model/metrics.pkl`

### 3. Run the Streamlit app
```bash
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`.

## Dataset

**Used Car Price Prediction Dataset** (Kaggle, by Taeef Najib): 4,009 used-car listings from cars.com.  
https://www.kaggle.com/datasets/taeefnajib/used-car-price-prediction-dataset

## Author

See [CONTRIBUTIONS.md](CONTRIBUTIONS.md).
