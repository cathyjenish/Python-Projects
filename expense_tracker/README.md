# 💰 Personal Expense & Income Tracker

A comprehensive web-based financial management application built with Streamlit and Python. Track your expenses and income, visualize spending patterns, set budget limits, and gain insights into your financial habits through interactive dashboards and detailed reports.

## 🎥 Demo

![Expense Tracker with Visuals Demo](demo.gif)

## ✨ Features

### 🔐 User Authentication
- Secure user registration and login system
- Password hashing for data security
- SQLite database for user data storage

### 📊 Financial Tracking
- **Expense Tracking**: Record expenses with categories, descriptions, amounts, and payment methods
- **Income Tracking**: Track various income sources with detailed categorization
- **Date-based Recording**: All transactions are timestamped for accurate tracking

### 🎯 Budget Management
- Set budget limits for different expense categories
- Real-time budget alerts when spending exceeds limits
- Visual indicators for overspending categories

### 📈 Interactive Visualizations
- **Combined Pie Charts**: Income vs Expense distribution by category
- **Bar Charts**: Daily spending and income trends
- **Monthly Trends**: Long-term spending patterns analysis
- **Income vs Expense Comparison**: Side-by-side analysis over time

### 📋 Data Management
- **Data Filtering**: Filter transactions by date range, category, and payment method
- **Export Options**: Export data to Excel (.xlsx) and CSV formats
- **CSV Upload**: Import expense and income data from CSV files
- **Sample Data**: Load pre-configured sample data for demonstration

### 📊 Comprehensive Reports
- **Expense Reports**: Category analysis, payment method breakdown, daily spending patterns
- **Income Reports**: Income source analysis and trends
- **Summary Statistics**: Total amounts, averages, and transaction counts

## 🛠️ Technologies Used

- **Python 3.8+**
- **Streamlit 1.28.1** - Web application framework
- **Pandas 2.1.3** - Data manipulation and analysis
- **Plotly 5.17.0** - Interactive data visualizations
- **SQLite** - Database management
- **OpenPyXL 3.1.2** - Excel file handling
- **Matplotlib 3.8.1** - Additional plotting capabilities
- **Seaborn 0.13.0** - Statistical data visualization
- **NumPy 1.26.2** - Numerical computing

## 📦 Installation

1. **Clone the repository:**
   ```bash
   git clone <repository-url>
   cd expense_tracker
   ```

2. **Create and activate a virtual environment (recommended):**
   ```bash
   python -m venv venv
   # On Windows:
   venv/Scripts/activate
   # On macOS/Linux:
   source venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

## 🚀 Usage

1. **Start the application:**
   ```bash
   streamlit run expense_tracker.py
   ```

2. **Access the app:**
   - Open the local URL provided by Streamlit (typically `http://localhost:8501`)
   - Register a new account or login with existing credentials

3. **Navigate through the app:**
   - **Dashboard**: Overview of financial metrics and visualizations
   - **Add Expense/Income**: Record new transactions
   - **View Data**: Browse and filter transaction history
   - **Reports**: Detailed analysis and insights
   - **Settings**: Data import/export and management

## 📁 Project Structure

```
expense_tracker/
├── expense_tracker.py      # Main application script
├── requirements.txt        # Python dependencies
├── README.md              # Project documentation
└── user_data.db           # SQLite database (created automatically)
```

## 🎯 Key Functionalities

### Dashboard Features
- **Financial Metrics**: Total expenses, average daily spending, total income, average daily income
- **Budget Alerts**: Real-time notifications for categories exceeding budget limits
- **Interactive Charts**: Multiple visualization types for comprehensive financial analysis

### Transaction Management
- **Expense Categories**: Food & Dining, Transportation, Shopping, Entertainment, Bills & Utilities, Healthcare, Education, Travel, Personal Care, Other
- **Income Categories**: Salary, Business, Gifts, Investments, Other
- **Payment Methods**: Cash, Credit Card, Debit Card, UPI, Net Banking, Other

### Data Operations
- **Filtering**: Date range, category, and payment method filters
- **Export**: Excel and CSV export with summary sheets
- **Import**: CSV file upload for bulk data entry
- **Sample Data**: One-click loading of demonstration data

## 🔧 Configuration

### Budget Settings
- Configure budget limits for each expense category in the sidebar
- Default budget limit: ₹500 per category
- Real-time alerts when spending exceeds limits

### Data Management
- Upload CSV files with columns: Date, Description, Category, Amount, Payment Method
- Download current data as CSV for backup
- Automatic data validation and cleaning

## 📊 Sample Data

The application includes sample data featuring:
- 30 expense entries across various categories
- 15 income entries from different sources
- Realistic transaction amounts and payment methods
- Data spanning multiple months for trend analysis

## 🔒 Security Features

- **Password Hashing**: SHA-256 hashing for secure password storage
- **User Isolation**: Each user has separate data storage
- **Session Management**: Secure login sessions with Streamlit

## 📈 Future Enhancements

- Advanced budgeting and forecasting features
- Multi-currency support
- Cloud synchronization and backup
- Mobile-responsive design improvements
- Integration with financial APIs
- Advanced reporting and analytics

