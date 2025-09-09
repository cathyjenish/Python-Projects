import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime
from io import BytesIO
import sqlite3
import hashlib
import matplotlib.colors as mcolors


####### Database Setup ########

def init_db():
    conn = sqlite3.connect('user_data.db', check_same_thread=False)
    cursor = conn.cursor()
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE,
        password TEXT
    )
    ''')
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS expenses (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        date TEXT,
        description TEXT,
        category TEXT,
        amount REAL,
        payment_method TEXT
    )
    ''')
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS income (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        date TEXT,
        description TEXT,
        category TEXT,
        amount REAL,
        payment_method TEXT
    )
    ''')
    conn.commit()
    return conn, cursor

conn, cursor = init_db()

####### Authentication ########

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def register_user(username, password):
    try:
        cursor.execute("INSERT INTO users (username, password) VALUES (?, ?)", (username, hash_password(password)))
        conn.commit()
        return True
    except sqlite3.IntegrityError:
        return False

def verify_user(username, password):
    cursor.execute("SELECT password FROM users WHERE username = ?", (username,))
    record = cursor.fetchone()
    if record and hash_password(password) == record[0]:
        return True
    return False

def get_user_id(username):
    cursor.execute("SELECT id FROM users WHERE username = ?", (username,))
    record = cursor.fetchone()
    return record[0] if record else None

####### Load/Save Data ########

def load_user_expenses(user_id):
    cursor.execute("SELECT date, description, category, amount, payment_method FROM expenses WHERE user_id = ?", (user_id,))
    rows = cursor.fetchall()
    df = pd.DataFrame(rows, columns=['Date', 'Description', 'Category', 'Amount', 'Payment Method'])
    if not df.empty:
        df['Date'] = pd.to_datetime(df['Date'])
    return df

def load_user_income(user_id):
    cursor.execute("SELECT date, description, category, amount, payment_method FROM income WHERE user_id = ?", (user_id,))
    rows = cursor.fetchall()
    df = pd.DataFrame(rows, columns=['Date', 'Description', 'Category', 'Amount', 'Payment Method'])
    if not df.empty:
        df['Date'] = pd.to_datetime(df['Date'])
    return df

def save_expense(user_id, expense):
    cursor.execute('''INSERT INTO expenses (user_id, date, description, category, amount, payment_method)
                      VALUES (?, ?, ?, ?, ?, ?)''',
                   (user_id, expense['Date'], expense['Description'], expense['Category'], expense['Amount'], expense['Payment Method']))
    conn.commit()

def save_income(user_id, income):
    cursor.execute('''INSERT INTO income (user_id, date, description, category, amount, payment_method)
                      VALUES (?, ?, ?, ?, ?, ?)''',
                   (user_id, income['Date'], income['Description'], income['Category'], income['Amount'], income['Payment Method']))
    conn.commit()

####### Utility and Plot Functions ########

def clean_data(df):
    df = df.copy()
    if not df.empty:
        df['Date'] = pd.to_datetime(df['Date'])
        df['Amount'] = pd.to_numeric(df['Amount'], errors='coerce')
        df = df.dropna()
        df['Month'] = df['Date'].dt.to_period('M')
        df['Week'] = df['Date'].dt.to_period('W')
    return df

def create_combined_pie_chart(expense_df, income_df):
    expense_df = expense_df.copy()
    expense_df['Type'] = 'Expense'
    income_df = income_df.copy()
    income_df['Type'] = 'Income'
    combined_df = pd.concat([expense_df, income_df], ignore_index=True)

    grouped = combined_df.groupby(['Type', 'Category'])['Amount'].sum().reset_index()
    grouped['Label'] = grouped['Type'] + ': ' + grouped['Category']

    expenses_categories = grouped[grouped['Type'] == 'Expense']['Category'].unique()
    income_categories = grouped[grouped['Type'] == 'Income']['Category'].unique()

    reds = ['#E4572E', '#F58518', '#EFC050', '#5B5EA6', '#55B4B0', '#D62728', '#FF7F0E', '#2CA02C', '#9467BD', '#8C564B']
    greens = ['#4E944F', '#7DBA74', '#A2CFA5', '#C6E0B4', '#DFF0D8', '#228B22', '#32CD32', '#00FF00', '#ADFF2F', '#9ACD32']

    color_map = {}
    for cat, col in zip(expenses_categories, reds):
        color_map[('Expense', cat)] = col
    for cat, col in zip(income_categories, greens):
        color_map[('Income', cat)] = col

    colors = [color_map[(row['Type'], row['Category'])] for _, row in grouped.iterrows()]

    fig = px.pie(grouped, values='Amount', names='Label', title='Income & Expense by Category', hole=0.3)
    fig.update_traces(marker=dict(colors=colors), textposition='inside', textinfo='percent+label')
    return fig

def create_bar_chart(df, title, x_col='Date'):
    grouped = df.groupby(x_col)['Amount'].sum().reset_index()
    grouped[x_col + '_str'] = grouped[x_col].dt.strftime('%Y-%m-%d') if pd.api.types.is_datetime64_any_dtype(grouped[x_col]) else grouped[x_col].astype(str)

    fig = px.bar(grouped, x=x_col + '_str', y='Amount',
                 title=title,
                 animation_frame=x_col + '_str',
                 range_y=[0, grouped['Amount'].max() * 1.1],
                 labels={'Amount': 'Amount (₹)', x_col + '_str': x_col})
    fig.update_layout(xaxis_title=x_col, yaxis_title='Amount (₹)')
    return fig

def create_monthly_trend(df, title):
    monthly_expenses = df.groupby('Month')['Amount'].sum().reset_index()
    monthly_expenses['Month'] = monthly_expenses['Month'].astype(str)
    fig = px.bar(monthly_expenses, x='Month', y='Amount',
                 title=title,
                 animation_frame='Month',
                 range_y=[0, monthly_expenses['Amount'].max() * 1.1],
                 labels={'Amount': 'Amount (₹)', 'Month': 'Month'})
    fig.update_layout(xaxis_title='Month', yaxis_title='Amount (₹)')
    return fig

def create_income_vs_expense_chart(expense_df, income_df):
    expense_sum = expense_df.groupby('Date')['Amount'].sum().reset_index()
    income_sum = income_df.groupby('Date')['Amount'].sum().reset_index()

    combined = pd.merge(expense_sum, income_sum, on='Date', how='outer', suffixes=('_Expense', '_Income')).fillna(0)
    combined = combined.sort_values('Date')

    fig = go.Figure()
    fig.add_trace(go.Bar(name='Expense', x=combined['Date'].dt.strftime('%Y-%m-%d'), y=combined['Amount_Expense'], marker_color='indianred'))
    fig.add_trace(go.Bar(name='Income', x=combined['Date'].dt.strftime('%Y-%m-%d'), y=combined['Amount_Income'], marker_color='seagreen'))
    fig.update_layout(barmode='group', title='Income vs Expense Over Time',
                      xaxis_title='Date', yaxis_title='Amount (₹)')
    return fig

def export_to_excel(df):
    output = BytesIO()
    with pd.ExcelWriter(output, engine='openpyxl') as writer:
        df.to_excel(writer, sheet_name='Data', index=False)
        summary = df.groupby('Category').agg({
            'Amount': ['sum', 'count', 'mean']
        }).round(2)
        summary.columns = ['Total Amount', 'Transaction Count', 'Average Amount']
        summary.to_excel(writer, sheet_name='Summary')
    output.seek(0)
    return output

####### Main App Functions ########

def add_expense(date, description, category, amount, payment_method):
    expense = {
        'Date': date.strftime("%Y-%m-%d"),
        'Description': description,
        'Category': category,
        'Amount': amount,
        'Payment Method': payment_method
    }
    save_expense(st.session_state['user_id'], expense)
    st.session_state.expenses = load_user_expenses(st.session_state['user_id'])

def add_income(date, description, category, amount, payment_method):
    income = {
        'Date': date.strftime("%Y-%m-%d"),
        'Description': description,
        'Category': category,
        'Amount': amount,
        'Payment Method': payment_method
    }
    save_income(st.session_state['user_id'], income)
    st.session_state.income = load_user_income(st.session_state['user_id'])


def login_page():
    st.title("🔐 Login")
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        if verify_user(username, password):
            st.session_state['logged_in'] = True
            st.session_state['username'] = username
            st.session_state['user_id'] = get_user_id(username)
            st.session_state.expenses = load_user_expenses(st.session_state['user_id'])
            if st.session_state.expenses.empty:
                st.session_state.expenses = pd.DataFrame(columns=['Date', 'Description', 'Category', 'Amount', 'Payment Method'])
            st.session_state.income = load_user_income(st.session_state['user_id'])
            if st.session_state.income.empty:
                st.session_state.income = pd.DataFrame(columns=['Date', 'Description', 'Category', 'Amount', 'Payment Method'])
            st.rerun()
        else:
            st.error("Invalid username or password")

def register_page():
    st.title("📝 Register")
    username = st.text_input("Choose a username")
    password = st.text_input("Choose a password", type="password")
    confirm_password = st.text_input("Confirm password", type="password")

    if st.button("Register"):
        if password != confirm_password:
            st.error("Passwords do not match")
        elif register_user(username, password):
            st.success("Registration successful! Please log in.")
        else:
            st.error("Username already exists")

def main_app():
    st.sidebar.title(f"Welcome {st.session_state['username']}")
    if st.sidebar.button("Logout"):
        for key in ['logged_in', 'username', 'user_id', 'expenses', 'income']:
            if key in st.session_state:
                del st.session_state[key]
        st.rerun()

    CATEGORIES = [
        'Food & Dining', 'Transportation', 'Shopping', 'Entertainment',
        'Bills & Utilities', 'Healthcare', 'Education', 'Travel',
        'Personal Care', 'Other'
    ]
    INCOME_CATEGORIES = [
        'Salary', 'Business', 'Gifts', 'Investments', 'Other'
    ]
    PAYMENT_METHODS = ['Cash', 'Credit Card', 'Debit Card', 'UPI', 'Net Banking', 'Other']

    expenses_df = st.session_state.expenses.copy()
    income_df = st.session_state.income.copy()
    expenses_df = clean_data(expenses_df)
    income_df = clean_data(income_df)

    st.title("💰 Expense & Income Tracker Dashboard")
    st.markdown("Track your expenses and income, and visualize your financial patterns.")

    # Sidebar navigation
    page = st.sidebar.selectbox("Choose a page", ["Dashboard", "Add Expense", "Add Income", "View Data", "Reports", "Income Reports", "Settings"])

    # Budget settings
    st.sidebar.header("Budget Settings")
    budget_limits = {}
    for category in CATEGORIES:
        budget_limits[category] = st.sidebar.number_input(
            f"{category} Budget", min_value=0, value=500, step=50
        )
    # Load sample data
    if st.sidebar.button("Load Sample Data"):
        # Sample data insertion does not use DB because this is user app; instead reset current user data to sample
        st.session_state.expenses = pd.DataFrame({
            'Date': pd.date_range(start='2024-01-01', periods=30, freq='D'),
            'Description': [
                'Grocery shopping', 'Uber ride', 'Netflix subscription', 'Electricity bill',
                'Restaurant dinner', 'Gasoline', 'Online shopping', 'Movie tickets',
                'Phone bill', 'Pharmacy', 'Coffee shop', 'Taxi fare', 'Gym membership',
                'Books', 'Flight tickets', 'Hotel booking', 'Haircut', 'Groceries',
                'Internet bill', 'Concert tickets', 'Dinner with friends', 'Gas refill',
                'Clothing', 'Spa treatment', 'Online course', 'Train tickets',
                'Lunch at work', 'Medicines', 'Shopping mall', 'Coffee with colleagues'
            ],
            'Category': [
                'Food & Dining', 'Transportation', 'Entertainment', 'Bills & Utilities',
                'Food & Dining', 'Transportation', 'Shopping', 'Entertainment',
                'Bills & Utilities', 'Healthcare', 'Food & Dining', 'Transportation',
                'Personal Care', 'Education', 'Travel', 'Travel', 'Personal Care',
                'Food & Dining', 'Bills & Utilities', 'Entertainment', 'Food & Dining',
                'Transportation', 'Shopping', 'Personal Care', 'Education', 'Transportation',
                'Food & Dining', 'Healthcare', 'Shopping', 'Food & Dining'
            ],
            'Amount': [120, 25, 15, 80, 45, 40, 200, 30, 50, 25, 8, 20, 60, 45, 350, 200, 25, 85, 60, 75, 55, 35, 150, 80, 120, 45, 12, 30, 180, 18],
            'Payment Method': ['Credit Card', 'UPI', 'Credit Card', 'Net Banking', 'Debit Card', 'Cash', 'Credit Card', 'UPI', 'Net Banking', 'Cash', 'UPI', 'Cash', 'Credit Card', 'Debit Card', 'Credit Card', 'Credit Card', 'Cash', 'Debit Card', 'Net Banking', 'Credit Card', 'UPI', 'Cash', 'Credit Card', 'Debit Card', 'Net Banking', 'UPI', 'UPI', 'Cash', 'Credit Card', 'UPI']
        })
        st.session_state.income = pd.DataFrame({
            'Date': pd.date_range(start='2024-01-01', periods=15, freq='7D'),
            'Description': [
                'Salary January', 'Freelance Project', 'Investment Dividend', 'Gift from Family',
                'Salary February', 'Business Income', 'Salary March', 'Gift',
                'Investment Return', 'Salary April', 'Bonus', 'Freelance Project',
                'Salary May', 'Rental Income', 'Salary June'
            ],
            'Category': [
                'Salary', 'Business', 'Investments', 'Gifts',
                'Salary', 'Business', 'Salary', 'Gifts',
                'Investments', 'Salary', 'Business', 'Business',
                'Salary', 'Business', 'Salary'
            ],
            'Amount': [50000, 15000, 2000, 5000, 52000, 18000, 51000, 3000, 2200, 53000, 25000, 17000, 54000, 16000, 55000],
            'Payment Method': ['Net Banking'] * 15
        })
        st.success("Sample expense and income data loaded successfully!")

    if page == "Dashboard":
        st.header("📊 Dashboard Overview")

        col1, col2, col3, col4 = st.columns(4)
        with col1:
            total_expenses = expenses_df['Amount'].sum() if not expenses_df.empty else 0
            st.metric("Total Expenses", f"₹{total_expenses:.2f}")
        with col2:
            avg_daily_expense = expenses_df.groupby('Date')['Amount'].sum().mean() if not expenses_df.empty else 0
            st.metric("Avg Daily Expense", f"₹{avg_daily_expense:.2f}")
        with col3:
            total_income = income_df['Amount'].sum() if not income_df.empty else 0
            st.metric("Total Income", f"₹{total_income:.2f}")
        with col4:
            avg_daily_income = income_df.groupby('Date')['Amount'].sum().mean() if not income_df.empty else 0
            st.metric("Avg Daily Income", f"₹{avg_daily_income:.2f}")

        if not expenses_df.empty:
            alert_cat_spending = expenses_df.groupby('Category')['Amount'].sum()
            alerts = []
            for category, limit in budget_limits.items():
                if category in alert_cat_spending and alert_cat_spending[category] > limit:
                    alerts.append({
                        'category': category,
                        'spent': alert_cat_spending[category],
                        'limit': limit,
                        'overspent': alert_cat_spending[category] - limit
                    })
            if alerts:
                st.warning("⚠️ Budget Alerts!")
                for alert in alerts:
                    st.error(f"{alert['category']}: ₹{alert['spent']:.2f} spent (Limit: ₹{alert['limit']:.2f})")

        if not expenses_df.empty or not income_df.empty:
            st.plotly_chart(create_combined_pie_chart(expenses_df, income_df), use_container_width=True)
            if not expenses_df.empty:
                st.plotly_chart(create_bar_chart(expenses_df, "Daily Expenses Trend"), use_container_width=True)
            if not income_df.empty:
                st.plotly_chart(create_bar_chart(income_df, "Daily Income Trend"), use_container_width=True)
            if not expenses_df.empty:
                st.plotly_chart(create_monthly_trend(expenses_df, "Monthly Expense Trend"), use_container_width=True)
            if not income_df.empty:
                st.plotly_chart(create_monthly_trend(income_df, "Monthly Income Trend"), use_container_width=True)
            if not expenses_df.empty and not income_df.empty:
                st.plotly_chart(create_income_vs_expense_chart(expenses_df, income_df), use_container_width=True)

    elif page == "Add Expense":
        st.header("➕ Add New Expense")
        with st.form("add_expense_form"):
            col1, col2 = st.columns(2)
            with col1:
                date = st.date_input("Date", datetime.now())
                description = st.text_input("Description")
                amount = st.number_input("Amount", min_value=0.01, step=0.01)
            with col2:
                category = st.selectbox("Category", CATEGORIES)
                payment_method = st.selectbox("Payment Method", PAYMENT_METHODS)
            submitted = st.form_submit_button("Add Expense")
            if submitted and description:
                add_expense(date, description, category, amount, payment_method)
                st.success("Expense added successfully!")

    elif page == "Add Income":
        st.header("➕ Add New Income")
        with st.form("add_income_form"):
            col1, col2 = st.columns(2)
            with col1:
                date = st.date_input("Date", datetime.now())
                description = st.text_input("Description")
                amount = st.number_input("Amount", min_value=0.01, step=0.01)
            with col2:
                category = st.selectbox("Category", INCOME_CATEGORIES)
                payment_method = st.selectbox("Payment Method", PAYMENT_METHODS)
            submitted = st.form_submit_button("Add Income")
            if submitted and description:
                add_income(date, description, category, amount, payment_method)
                st.success("Income added successfully!")

    elif page == "View Data":
        st.header("📋 View Expenses and Income")

        st.subheader("Expense Data")
        if not expenses_df.empty:
            exp_col1, exp_col2, exp_col3 = st.columns(3)
            with exp_col1:
                exp_date_range = st.date_input("Expense Date Range", value=[expenses_df['Date'].min(), expenses_df['Date'].max()])
            with exp_col2:
                exp_category_filter = st.multiselect("Expense Categories", CATEGORIES, default=CATEGORIES)
            with exp_col3:
                exp_payment_filter = st.multiselect("Expense Payment Methods", PAYMENT_METHODS, default=PAYMENT_METHODS)
            exp_mask = (
                (expenses_df['Date'].dt.date >= exp_date_range[0]) &
                (expenses_df['Date'].dt.date <= exp_date_range[1]) &
                (expenses_df['Category'].isin(exp_category_filter)) &
                (expenses_df['Payment Method'].isin(exp_payment_filter))
            )
            filtered_expenses = expenses_df[exp_mask]
            st.dataframe(filtered_expenses, use_container_width=True)
            if st.button("Export Expenses to Excel"):
                excel_file = export_to_excel(filtered_expenses)
                st.download_button(
                    label="Download Expenses Excel",
                    data=excel_file,
                    file_name=f"expenses_{datetime.now().strftime('%Y%m%d')}.xlsx",
                    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
                )
        else:
            st.info("No expense data available.")

        st.markdown("---")

        st.subheader("Income Data")
        if not income_df.empty:
            inc_col1, inc_col2, inc_col3 = st.columns(3)
            with inc_col1:
                inc_date_range = st.date_input("Income Date Range", value=[income_df['Date'].min(), income_df['Date'].max()])
            with inc_col2:
                inc_category_filter = st.multiselect("Income Categories", INCOME_CATEGORIES, default=INCOME_CATEGORIES)
            with inc_col3:
                inc_payment_filter = st.multiselect("Income Payment Methods", PAYMENT_METHODS, default=PAYMENT_METHODS)
            inc_mask = (
                (income_df['Date'].dt.date >= inc_date_range[0]) &
                (income_df['Date'].dt.date <= inc_date_range[1]) &
                (income_df['Category'].isin(inc_category_filter)) &
                (income_df['Payment Method'].isin(inc_payment_filter))
            )
            filtered_income = income_df[inc_mask]
            st.dataframe(filtered_income, use_container_width=True)
            if st.button("Export Income to Excel"):
                excel_file = export_to_excel(filtered_income)
                st.download_button(
                    label="Download Income Excel",
                    data=excel_file,
                    file_name=f"income_{datetime.now().strftime('%Y%m%d')}.xlsx",
                    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
                )
        else:
            st.info("No income data available.")

    elif page == "Reports":
        st.header("📈 Expense Reports")
        if not expenses_df.empty:
            st.subheader("Category Analysis")
            cat_analysis = expenses_df.groupby('Category').agg({'Amount': ['sum', 'count', 'mean']}).round(2)
            cat_analysis.columns = ['Total Amount', 'Transaction Count', 'Average Amount']
            st.dataframe(cat_analysis)

            st.subheader("Payment Method Analysis")
            pay_analysis = expenses_df.groupby('Payment Method').agg({'Amount': ['sum', 'count']}).round(2)
            pay_analysis.columns = ['Total Amount', 'Transaction Count']
            st.dataframe(pay_analysis)

            st.subheader("Daily Spending Pattern")
            daily_pattern = expenses_df.groupby(expenses_df['Date'].dt.day_name())['Amount'].mean().round(2)
            st.bar_chart(daily_pattern)
        else:
            st.info("No expense data available for reports.")

    elif page == "Income Reports":
        st.header("📈 Income Reports")
        if not income_df.empty:
            total_income = income_df['Amount'].sum()
            avg_daily_income = income_df.groupby('Date')['Amount'].sum().mean()
            num_income_transactions = len(income_df)

            col1, col2, col3 = st.columns(3)
            col1.metric("Total Income", f"₹{total_income:.2f}")
            col2.metric("Avg Daily Income", f"₹{avg_daily_income:.2f}")
            col3.metric("Income Transactions", num_income_transactions)

            st.plotly_chart(create_combined_pie_chart(pd.DataFrame(columns=[]), income_df), use_container_width=True)
            st.plotly_chart(create_bar_chart(income_df, "Daily Income Trend"), use_container_width=True)
            st.plotly_chart(create_monthly_trend(income_df, "Monthly Income Trend"), use_container_width=True)

            if not expenses_df.empty:
                st.plotly_chart(create_income_vs_expense_chart(expenses_df, income_df), use_container_width=True)
        else:
            st.info("No income data available. Please add income entries.")

    elif page == "Settings":
        st.header("⚙️ Settings")
        st.subheader("Data Management")

        uploaded_file_exp = st.file_uploader("Upload Expense CSV file", type=['csv'])
        if uploaded_file_exp is not None:
            try:
                csv_data_exp = pd.read_csv(uploaded_file_exp)
                csv_data_exp = clean_data(csv_data_exp)
                for _, row in csv_data_exp.iterrows():
                    expense = {
                        'Date': row['Date'].strftime("%Y-%m-%d") if not pd.isna(row['Date']) else '',
                        'Description': row['Description'],
                        'Category': row['Category'],
                        'Amount': row['Amount'],
                        'Payment Method': row['Payment Method']
                    }
                    save_expense(st.session_state['user_id'], expense)
                st.session_state.expenses = load_user_expenses(st.session_state['user_id'])
                st.success("Expense CSV data uploaded successfully!")
            except Exception as e:
                st.error(f"Error uploading Expense CSV: {str(e)}")

        uploaded_file_inc = st.file_uploader("Upload Income CSV file", type=['csv'])
        if uploaded_file_inc is not None:
            try:
                csv_data_inc = pd.read_csv(uploaded_file_inc)
                csv_data_inc = clean_data(csv_data_inc)
                for _, row in csv_data_inc.iterrows():
                    income = {
                        'Date': row['Date'].strftime("%Y-%m-%d") if not pd.isna(row['Date']) else '',
                        'Description': row['Description'],
                        'Category': row['Category'],
                        'Amount': row['Amount'],
                        'Payment Method': row['Payment Method']
                    }
                    save_income(st.session_state['user_id'], income)
                st.session_state.income = load_user_income(st.session_state['user_id'])
                st.success("Income CSV data uploaded successfully!")
            except Exception as e:
                st.error(f"Error uploading Income CSV: {str(e)}")

        if not expenses_df.empty:
            csv_exp = expenses_df.to_csv(index=False)
            st.download_button(
                label="Download Current Expenses as CSV",
                data=csv_exp,
                file_name=f"expenses_{datetime.now().strftime('%Y%m%d')}.csv",
                mime="text/csv"
            )
        if not income_df.empty:
            csv_inc = income_df.to_csv(index=False)
            st.download_button(
                label="Download Current Income as CSV",
                data=csv_inc,
                file_name=f"income_{datetime.now().strftime('%Y%m%d')}.csv",
                mime="text/csv"
            )

####### Entrypoint ########
if 'logged_in' not in st.session_state or not st.session_state['logged_in']:
    choice = st.sidebar.selectbox("Select Option", ["Login", "Register"])
    if choice == "Login":
        login_page()
    else:
        register_page()
else:
    main_app()
