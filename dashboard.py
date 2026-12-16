import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
import streamlit as st

WORKBOOK_URL = (
    "https://raw.githubusercontent.com/Gutjuncar/Trends/main/"
    "PTSA_Statistical_Tables_2000_2025_cleaned%20(1).xlsx"
)

st.set_page_config(page_title="Philippine Inbound Tourism", layout="wide")
st.title("Philippine Inbound Tourism Expenditure")
st.caption("Tourism Satellite Accounts, Table 1. Expenditure is shown in millions of Philippine pesos.")


@st.cache_data(ttl=3600)
def load_expenditure():
    raw = pd.read_excel(WORKBOOK_URL, sheet_name="Tables 1", engine="openpyxl")
    columns = [str(value).strip() for value in raw.iloc[2]]
    columns[0] = "Tourism Characteristic Product"
    data = raw.iloc[3:].copy()
    data.columns = columns
    return data.dropna(how="all").reset_index(drop=True)


def render_chart(container):
    figure = plt.gcf()
    container.pyplot(figure)
    plt.close(figure)


try:
    df = load_expenditure()
except Exception as error:
    st.error(f"Could not load the tourism workbook: {error}")
    st.stop()

history_tab, classification_tab, regression_tab = st.tabs(
    ["Historical expenditure", "Classification models", "Regression models"]
)
comparisons, distributions = history_tab.columns(2)
comparisons.subheader("Expenditure comparisons")
comparison_tabs = comparisons.tabs(["2000 vs 2024", "2010 vs 2024", "2019 vs 2022"])
distributions.subheader("Expenditure distributions")
distribution_tabs = distributions.tabs(["2019", "2022", "2024"])

# Map columns to match exact values from the dataset
year_x = '2000'
year_y = '2024r'

# Ensure we have a clean copy of the subset for plotting
plot_data = df[['Tourism Characteristic Product', year_x, year_y]].copy()

# Strip any whitespace from product names and convert numerical values
plot_data['Tourism Characteristic Product'] = plot_data['Tourism Characteristic Product'].astype('string').str.strip()
plot_data[year_x] = pd.to_numeric(plot_data[year_x], errors='coerce')
plot_data[year_y] = pd.to_numeric(plot_data[year_y], errors='coerce')

# Drop rows with NaN in either product name or the selected years, and filter out summaries like 'Total'
plot_data = plot_data.dropna(subset=['Tourism Characteristic Product', year_x, year_y])
plot_data = plot_data[~plot_data['Tourism Characteristic Product'].str.lower().str.contains('total')]

# Create the scatter plot
plt.figure(figsize=(12, 8))
scatter = sns.scatterplot(
    data=plot_data,
    x=year_x,
    y=year_y,
    hue='Tourism Characteristic Product',
    s=150,
    alpha=0.9,
    edgecolor='w',
    linewidth=1.5
)

plt.title(f'Expenditure by product: {year_x} vs {year_y}', fontsize=14, pad=15, fontweight='bold')
plt.xlabel(f'Expenditure in {year_x} (Millions PhP)', fontsize=12)
plt.ylabel(f'Expenditure in {year_y} (Millions PhP)', fontsize=12)
plt.grid(True, linestyle='--', alpha=0.5)
plt.legend(bbox_to_anchor=(1.05, 1), loc='upper left', title='Tourism Products', borderaxespad=0.)
plt.tight_layout()
render_chart(comparison_tabs[0])

# Map columns to match different years for comparison
year_a = '2010'
year_b = '2024r'

# Prepare clean copy of the subset for plotting
plot_data2 = df[['Tourism Characteristic Product', year_a, year_b]].copy()

# Clean up names and numeric conversions
plot_data2['Tourism Characteristic Product'] = plot_data2['Tourism Characteristic Product'].astype('string').str.strip()
plot_data2[year_a] = pd.to_numeric(plot_data2[year_a], errors='coerce')
plot_data2[year_b] = pd.to_numeric(plot_data2[year_b], errors='coerce')

# Filter out NaN rows and total/summary rows
plot_data2 = plot_data2.dropna(subset=['Tourism Characteristic Product', year_a, year_b])
plot_data2 = plot_data2[~plot_data2['Tourism Characteristic Product'].str.lower().str.contains('total')]

# Create the second scatter plot
plt.figure(figsize=(12, 8))
sns.scatterplot(
    data=plot_data2,
    x=year_a,
    y=year_b,
    hue='Tourism Characteristic Product',
    s=150,
    alpha=0.9,
    edgecolor='w',
    linewidth=1.5
)

plt.title(f'Expenditure by product: {year_a} vs {year_b}', fontsize=14, pad=15, fontweight='bold')
plt.xlabel(f'Expenditure in {year_a} (Millions PhP)', fontsize=12)
plt.ylabel(f'Expenditure in {year_b} (Millions PhP)', fontsize=12)
plt.grid(True, linestyle='--', alpha=0.5)
plt.legend(bbox_to_anchor=(1.05, 1), loc='upper left', title='Tourism Products', borderaxespad=0.)
plt.tight_layout()
render_chart(comparison_tabs[1])

# Map columns to compare pre-pandemic (2019) with recovery (2022)
year_pre = '2019'
year_rec = '2022'

# Prepare clean copy of the subset for plotting
plot_data3 = df[['Tourism Characteristic Product', year_pre, year_rec]].copy()

# Clean up names and numeric conversions
plot_data3['Tourism Characteristic Product'] = plot_data3['Tourism Characteristic Product'].astype('string').str.strip()
plot_data3[year_pre] = pd.to_numeric(plot_data3[year_pre], errors='coerce')
plot_data3[year_rec] = pd.to_numeric(plot_data3[year_rec], errors='coerce')

# Filter out NaN rows and total/summary rows
plot_data3 = plot_data3.dropna(subset=['Tourism Characteristic Product', year_pre, year_rec])
plot_data3 = plot_data3[~plot_data3['Tourism Characteristic Product'].str.lower().str.contains('total')]

# Create the third scatter plot
plt.figure(figsize=(12, 8))
sns.scatterplot(
    data=plot_data3,
    x=year_pre,
    y=year_rec,
    hue='Tourism Characteristic Product',
    s=150,
    alpha=0.9,
    edgecolor='w',
    linewidth=1.5
)

plt.title(f'Expenditure by product: {year_pre} vs {year_rec}', fontsize=14, pad=15, fontweight='bold')
plt.xlabel(f'Expenditure in {year_pre} (Millions PhP)', fontsize=12)
plt.ylabel(f'Expenditure in {year_rec} (Millions PhP)', fontsize=12)
plt.grid(True, linestyle='--', alpha=0.5)
plt.legend(bbox_to_anchor=(1.05, 1), loc='upper left', title='Tourism Products', borderaxespad=0.)
plt.tight_layout()
render_chart(comparison_tabs[2])

# Prepare and clean data for 2019
year_hist = '2019'
hist_data = df[['Tourism Characteristic Product', year_hist]].copy()

# Convert to numeric and clean up strings
hist_data['Tourism Characteristic Product'] = hist_data['Tourism Characteristic Product'].astype('string').str.strip()
hist_data[year_hist] = pd.to_numeric(hist_data[year_hist], errors='coerce')

# Drop NaNs and remove 'Total' summary rows
hist_data = hist_data.dropna(subset=['Tourism Characteristic Product', year_hist])
hist_data = hist_data[~hist_data['Tourism Characteristic Product'].str.lower().str.contains('total')]

# Create the histogram
plt.figure(figsize=(12, 8))
sns.histplot(
    data=hist_data,
    x=year_hist,
    bins=10,
    kde=True,
    color='skyblue',
    edgecolor='black'
)

plt.title(f'Expenditure distribution in {year_hist}', fontsize=14, fontweight='bold', pad=15)
plt.xlabel(f'Expenditure (Millions PhP)', fontsize=12)
plt.ylabel('Frequency (Count of Products)', fontsize=12)
plt.grid(True, linestyle='--', alpha=0.5)
plt.tight_layout()
render_chart(distribution_tabs[0])

# Prepare and clean data for 2022
year_hist_2 = '2022'
hist_data_2 = df[['Tourism Characteristic Product', year_hist_2]].copy()

# Convert to numeric and clean up strings
hist_data_2['Tourism Characteristic Product'] = hist_data_2['Tourism Characteristic Product'].astype('string').str.strip()
hist_data_2[year_hist_2] = pd.to_numeric(hist_data_2[year_hist_2], errors='coerce')

# Drop NaNs and remove 'Total' summary rows
hist_data_2 = hist_data_2.dropna(subset=['Tourism Characteristic Product', year_hist_2])
hist_data_2 = hist_data_2[~hist_data_2['Tourism Characteristic Product'].str.lower().str.contains('total')]

# Create the second histogram
plt.figure(figsize=(12, 8))
sns.histplot(
    data=hist_data_2,
    x=year_hist_2,
    bins=10,
    kde=True,
    color='lightgreen',
    edgecolor='black'
)

plt.title(f'Expenditure distribution in {year_hist_2}', fontsize=14, fontweight='bold', pad=15)
plt.xlabel(f'Expenditure (Millions PhP)', fontsize=12)
plt.ylabel('Frequency (Count of Products)', fontsize=12)
plt.grid(True, linestyle='--', alpha=0.5)
plt.tight_layout()
render_chart(distribution_tabs[1])

# Prepare and clean data for 2024r
year_hist_3 = '2024r'
hist_data_3 = df[['Tourism Characteristic Product', year_hist_3]].copy()

# Convert to numeric and clean up strings
hist_data_3['Tourism Characteristic Product'] = hist_data_3['Tourism Characteristic Product'].astype('string').str.strip()
hist_data_3[year_hist_3] = pd.to_numeric(hist_data_3[year_hist_3], errors='coerce')

# Drop NaNs and remove 'Total' summary rows
hist_data_3 = hist_data_3.dropna(subset=['Tourism Characteristic Product', year_hist_3])
hist_data_3 = hist_data_3[~hist_data_3['Tourism Characteristic Product'].str.lower().str.contains('total')]

# Create the third histogram
plt.figure(figsize=(12, 8))
sns.histplot(
    data=hist_data_3,
    x=year_hist_3,
    bins=10,
    kde=True,
    color='orchid',
    edgecolor='black'
)

plt.title(f'Expenditure distribution in {year_hist_3}', fontsize=14, fontweight='bold', pad=15)
plt.xlabel(f'Expenditure (Millions PhP)', fontsize=12)
plt.ylabel('Frequency (Count of Products)', fontsize=12)
plt.grid(True, linestyle='--', alpha=0.5)
plt.tight_layout()
render_chart(distribution_tabs[2])

history_tab.subheader("Expenditure by product in 2024")

# Prepare and clean data for 2024r
year_analysis = '2024r'
df_clean = df[['Tourism Characteristic Product', year_analysis]].copy()
df_clean['Tourism Characteristic Product'] = df_clean['Tourism Characteristic Product'].astype('string').str.strip()
df_clean[year_analysis] = pd.to_numeric(df_clean[year_analysis], errors='coerce')

# Drop NaNs and remove 'Total' or summary rows to get individual product metrics
df_clean = df_clean.dropna(subset=['Tourism Characteristic Product', year_analysis])
df_clean = df_clean[~df_clean['Tourism Characteristic Product'].str.lower().str.contains('total')]

# Sort data by expenditure
df_clean = df_clean.sort_values(by=year_analysis, ascending=False)

# Create subplots (1 row, 2 columns)
fig, axes = plt.subplots(1, 2, figsize=(20, 8))

# 1. Horizontal Bar Chart
sns.barplot(
    x=year_analysis,
    y='Tourism Characteristic Product',
    data=df_clean,
    palette='viridis',
    ax=axes[0],
    hue='Tourism Characteristic Product',
    legend=False
)
axes[0].set_title(f'Inbound Tourism Expenditure by Product ({year_analysis})', fontsize=14, fontweight='bold')
axes[0].set_xlabel('Expenditure (Millions PhP)', fontsize=12)
axes[0].set_ylabel('Tourism Product', fontsize=12)
axes[0].grid(True, linestyle='--', alpha=0.5)

# 2. Pie Chart (using top categories and grouping the rest as 'Others' if too many)
top_n = 5
df_pie_top = df_clean.head(top_n).copy()
others_val = df_clean.iloc[top_n:][year_analysis].sum()

# Append 'Others' row
others_row = pd.DataFrame([{'Tourism Characteristic Product': 'Others', year_analysis: others_val}])
df_pie = pd.concat([df_pie_top, others_row], ignore_index=True)

axes[1].pie(
    df_pie[year_analysis],
    labels=df_pie['Tourism Characteristic Product'],
    autopct='%1.1f%%',
    startangle=140,
    colors=sns.color_palette('pastel', len(df_pie)),
    wedgeprops={'edgecolor': 'black', 'linewidth': 0.8}
)
axes[1].set_title(f'Share of Inbound Tourism Expenditure ({year_analysis})', fontsize=14, fontweight='bold')

plt.tight_layout()
render_chart(history_tab)

prediction_chart, regression_fit = regression_tab.columns([3, 2])
regression_fit.subheader("Regression scores")
regression_fit.caption("Scores use a random 80/20 split of historical records.")

import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import mean_squared_error, r2_score
from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Melt the DataFrame to create a long-format representation
years_cols = [col for col in df.columns if col != 'Tourism Characteristic Product']
long_df = df.melt(
    id_vars=['Tourism Characteristic Product'],
    value_vars=years_cols,
    var_name='Year',
    value_name='Expenditure'
)

# 2. Clean 'Year' values (e.g., '2024r' -> 2024, '2023r' -> 2023)
long_df['Year'] = long_df['Year'].astype(str).str.replace('r', '', case=False)
long_df['Year'] = pd.to_numeric(long_df['Year'], errors='coerce')

# 3. Clean 'Tourism Characteristic Product' and target 'Expenditure'
long_df['Tourism Characteristic Product'] = long_df['Tourism Characteristic Product'].astype(str).str.strip()
long_df['Expenditure'] = pd.to_numeric(long_df['Expenditure'], errors='coerce')

# Filter out total / summary rows and any missing values
long_df = long_df[~long_df['Tourism Characteristic Product'].str.lower().str.contains('total')]
long_df = long_df[~long_df['Tourism Characteristic Product'].str.lower().str.contains('nan')]
long_df = long_df.dropna(subset=['Year', 'Expenditure'])

# Encode the categorical 'Tourism Characteristic Product' column numerically
label_encoder = LabelEncoder()
long_df['Product_Encoded'] = label_encoder.fit_transform(long_df['Tourism Characteristic Product'])

# Define Features (X) and Target (y)
X = long_df[['Product_Encoded', 'Year']]
y = long_df['Expenditure']

# Split into Training and Testing Sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Initialize the models
models = {
    "Linear Regression": LinearRegression(),
    "Decision Tree": DecisionTreeRegressor(random_state=42, max_depth=5),
    "Random Forest": RandomForestRegressor(random_state=42, n_estimators=100, max_depth=5),
    "Gradient Boosting": GradientBoostingRegressor(random_state=42, n_estimators=100, max_depth=3)
}

# Dictionary to hold the evaluation metrics
results = {}
predictions = {}

# Train and evaluate
for name, model in models.items():
    # Fit model
    model.fit(X_train, y_train)

    # Predict
    y_pred = model.predict(X_test)
    predictions[name] = y_pred

    # Calculate metrics
    rmse = np.sqrt(mean_squared_error(y_test, y_pred))
    r2 = r2_score(y_test, y_pred)

    results[name] = {"RMSE": rmse, "R2 Score": r2}

# Convert results to DataFrame for display
results_df = pd.DataFrame(results).T
regression_fit.dataframe(results_df)

# 1. Visualize Metrics Comparison
fig, axes = plt.subplots(1, 2, figsize=(16, 6))

sns.barplot(x=results_df.index, y='RMSE', data=results_df, ax=axes[0], palette='Blues_r', hue=results_df.index, legend=False)
axes[0].set_title('Root Mean Squared Error (RMSE) - Lower is Better', fontweight='bold')
axes[0].set_ylabel('RMSE (Millions PhP)')
axes[0].set_xlabel('Model')
axes[0].grid(True, linestyle='--', alpha=0.5)

sns.barplot(x=results_df.index, y='R2 Score', data=results_df, ax=axes[1], palette='Greens_r', hue=results_df.index, legend=False)
axes[1].set_title('R² Score - Higher is Better', fontweight='bold')
axes[1].set_ylabel('R² Score')
axes[1].set_xlabel('Model')
axes[1].grid(True, linestyle='--', alpha=0.5)

plt.tight_layout()
render_chart(regression_tab)

# 2. Actual vs Predicted Plot for the Best Model
best_model_name = results_df['R2 Score'].idxmax()
best_preds = predictions[best_model_name]

plt.figure(figsize=(10, 6))
plt.scatter(y_test, best_preds, alpha=0.7, color='purple', edgecolors='w', s=80)
plt.plot([y_test.min(), y_test.max()], [y_test.min(), y_test.max()], 'r--', lw=2)
plt.xlabel('Actual Expenditure (Millions PhP)', fontsize=12)
plt.ylabel('Predicted Expenditure (Millions PhP)', fontsize=12)
plt.title(f'Actual vs Predicted Expenditure: {best_model_name} (Best Model)', fontsize=14, fontweight='bold')
plt.grid(True, linestyle='--', alpha=0.5)
render_chart(prediction_chart)

classification_tab.caption("High expenditure is defined as above the median of all historical records. Scores use a random 80/20 split.")

from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, confusion_matrix, ConfusionMatrixDisplay, roc_curve, auc

# 1. Define binary target based on median expenditure
median_val = y.median()
y_class = (y > median_val).astype(int)  # 1 for High, 0 for Low/Moderate

# 2. Split dataset for classification
X_train_c, X_test_c, y_train_c, y_test_c = train_test_split(
    X, y_class, test_size=0.2, random_state=42, stratify=y_class
)

# 3. Train a Random Forest Classifier
clf = RandomForestClassifier(random_state=42, n_estimators=100, max_depth=5)
clf.fit(X_train_c, y_train_c)

# 4. Predict probabilities and classes
y_pred_c = clf.predict(X_test_c)
y_prob_c = clf.predict_proba(X_test_c)[:, 1]

# Print evaluation metrics
report = classification_report(
    y_test_c, y_pred_c, target_names=["Low/Moderate", "High"], output_dict=True
)
classification_tab.subheader("Random forest classification")
classification_tab.caption(
    f"Historical median: ₱{median_val:,.2f} million | "
    f"Low/moderate: {(y_class == 0).sum()} records | High: {y_class.sum()} records"
)
classification_tab.dataframe(pd.DataFrame(report).T)

fig, axes = plt.subplots(1, 2, figsize=(16, 7))

# 1. Confusion Matrix
cm = confusion_matrix(y_test_c, y_pred_c)
cm_display = ConfusionMatrixDisplay(confusion_matrix=cm, display_labels=['Low/Moderate', 'High'])
cm_display.plot(ax=axes[0], cmap='Purples', values_format='d')
axes[0].set_title('Confusion Matrix', fontsize=14, fontweight='bold')
axes[0].grid(False)

# 2. ROC Curve
fpr, tpr, thresholds = roc_curve(y_test_c, y_prob_c)
roc_auc = auc(fpr, tpr)

axes[1].plot(fpr, tpr, color='darkorange', lw=3, label=f'ROC curve (AUC = {roc_auc:.2f})')
axes[1].plot([0, 1], [0, 1], color='navy', lw=2, linestyle='--')
axes[1].set_xlim([0.0, 1.0])
axes[1].set_ylim([0.0, 1.05])
axes[1].set_xlabel('False Positive Rate (1 - Specificity)', fontsize=12)
axes[1].set_ylabel('True Positive Rate (Sensitivity)', fontsize=12)
axes[1].set_title('Receiver Operating Characteristic (ROC) Curve', fontsize=14, fontweight='bold')
axes[1].legend(loc="lower right", fontsize=11)
axes[1].grid(True, linestyle='--', alpha=0.5)

plt.tight_layout()
render_chart(classification_tab)
