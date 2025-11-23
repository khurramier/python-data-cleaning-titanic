# Titanic Dataset - Data Cleaning & Inspection

A Python project for cleaning and inspecting the famous Titanic dataset, handling missing values, data type conversions, and preparing the data for analysis.

## 📁 Project Structure

```
python-data-cleaning-titanic/
│
├── data/
│   ├── raw/
│   │   └── titanic.csv
│   └── clean/
│       └── titanic_cleaned.csv
│
├── images/
│   ├── heatmap.png
│   └── matrix.png
│
├── notebooks/
│   ├── Cols_with_missing_vals.py
│   ├── data_cleaning.py
│   └── data_inspection.py
│
├── venv/
├── .gitignore
└── README.md
```

## 🎯 Project Overview

This project demonstrates data cleaning techniques on the Titanic dataset, including:
- Identifying and handling missing values
- Data type conversions
- Duplicate detection and removal

## 🔍 Data Inspection (`data_inspection.py`)

The inspection script analyzes the raw dataset to identify:
- Dataset shape and structure
- Data types and non-null counts
- Missing value patterns
- Statistical summaries

### Key Findings:
- **Age**: 177 missing values (filled with mean)
- **Cabin**: 687 missing values (column dropped)
- **Embarked**: 2 missing values (rows dropped)

## 🧹 Data Cleaning Process (`data_cleaning.py`)

### Steps Performed:

1. **Duplicate Detection**: Check and remove duplicate rows
2. **Data Type Conversion**: 
   - Categorical variables: `Pclass`, `Sex`, `Embarked`
   - Numeric variables: `PassengerId`, `Survived`, `Age`, `SibSp`, `Parch`
   
3. **Missing Value Handling**:
   - **Age**: Filled with mean value (29.7 years)
   - **Cabin**: Dropped (77% missing)
   - **Embarked**: Dropped rows (only 2 missing)

4. **Output**: Clean dataset saved to `data/clean/titanic_cleaned.csv`

## 📊 Visualization

Missing value patterns visualized using:
- `missingno` matrix plot
- Correlation heatmap

## 🛠️ Technologies Used

- **Python 3.x**
- **pandas**: Data manipulation
- **missingno**: Missing data visualization
- **matplotlib**: Plotting

## 📦 Installation

1. Clone the repository:
```bash
git clone https://github.com/yourusername/python-data-cleaning-titanic.git
cd python-data-cleaning-titanic
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install required packages:
```bash
pip install pandas missingno matplotlib
```

## 🚀 Usage

1. **Inspect the data**:
```bash
python notebooks/data_inspection.py
```

2. **View columns with missing values**:
```bash
python notebooks/Cols_with_missing_vals.py
```

3. **Clean the dataset**:
```bash
python notebooks/data_cleaning.py
```

The cleaned dataset will be saved to `data/clean/titanic_cleaned.csv`

## 📈 Results

**Before Cleaning:**
- Rows: 891
- Missing values: Age (177), Cabin (687), Embarked (2)

**After Cleaning:**
- Rows: 889
- Missing values: 0
- Dropped columns: Cabin

## 🤝 Contributing

Feel free to fork this project and submit pull requests for improvements!

## 📝 License

This project is open source and available under the MIT License.

## 👤 Author

Dr. Khurram Guzlar
- GitHub: [@yourusername](https://github.com/khurramier)
- DataCamp: https://www.datacamp.com/portfolio/oec5tek3w 

## 🙏 Acknowledgments

- Dataset source: [Kaggle Titanic Dataset](https://www.kaggle.com/c/titanic)
- Inspired by data cleaning best practices