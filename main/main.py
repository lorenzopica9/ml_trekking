from datetime import datetime
import os

import numpy as np
import pandas as pd

import statsmodels .api as sm

from pathlib import Path

import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler # scale data as preprocessing
from sklearn.preprocessing import MinMaxScaler   # scale data in 0-1 range
from sklearn.feature_selection import SequentialFeatureSelector

from sklearn.linear_model import LinearRegression
from sklearn.neighbors import KNeighborsRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

from utilities.printing.plotting import plot_exploration_grid
from utilities.printing.print_info import print_to_file, printinfo
from linear_regression.linear_regression import linear_regression_1d, variables_selection, multiple_linear_regression
from knn_regression.knn_regression import knn_regression


#out_fname = f'report_{datetime.now():%Y-%m-%d_%H-%M}'
out_dir = f'./output/'
out_fname = out_dir+f'report.md'

os.makedirs(out_dir, exist_ok=True)
with open(out_fname, 'w', encoding='utf-8') as f:
    f.write('Starting trails analysis.\n')

# file to open containing data
# get file repo path
repo_root = Path(__file__).resolve().parents[1]
in_fname = repo_root / 'create_dataset/gpx_files/trails.csv'
df_trails = pd.read_csv(in_fname)

print_to_file(out_fname, 'Opening ' + str(in_fname) + ' file.')

#inspect dataset
print('Info on trails length:\n mean = {:.2f} m \n std = {:.2f} m \n min = {:.2f} m \n max = {:.2f} m'\
      .format(df_trails['length'].mean(), df_trails['length'].std(),\
              df_trails['length'].min(), df_trails['length'].max()))

print('Info on trails time:\n mean = {:.2f} m \n std = {:.2f} m \n min = {:.2f} m \n max = {:.2f} m'\
      .format(df_trails['time'].mean(), df_trails['time'].std(),\
              df_trails['time'].min(), df_trails['time'].max()))

print('Info on trails uphill:\n mean = {:.2f} m \n std = {:.2f} m \n min = {:.2f} m \n max = {:.2f} m'\
      .format(df_trails['uphill'].mean(), df_trails['uphill'].std(),\
              df_trails['uphill'].min(), df_trails['uphill'].max()))

print('Info on trails downhill:\n mean = {:.2f} m \n std = {:.2f} m \n min = {:.2f} m \n max = {:.2f} m'\
      .format(df_trails['downhill'].mean(), df_trails['downhill'].std(),\
              df_trails['downhill'].min(), df_trails['downhill'].max()))

# exploratory grid before any fit
plot_exploration_grid(df_trails, list(df_trails.columns.values))

# one-hot encoding of categorical features
df_trails = pd.get_dummies(df_trails, columns=['circular'], drop_first=True).astype(int)

#Cleanup dataset removing missing values
df_trails.dropna(inplace=True)

# fast check before proceeding with the regression
printinfo('Checking dataframe after cleanup, before regression.')
print(df_trails.info())  # Check column types and missing values
print(df_trails.describe())  # Get summary statistics
printinfo('')

# get list of variables after manipulation (get dummies changes name)
feature_list = list(df_trails.columns.values)
feature_list.remove('time')

# perform linear regression on each single feature
for feature in feature_list:
    linear_regression_1d(df_trails, feature, 'time', r_seed=42, fname=out_fname, test_size=0.2)

# choose variables to include in multiple linear regression
variables_selection(df_trails, feature_list, 'time', r_seed=42, fname=out_fname, sel_type='forward', test_size=0.2)
variables_selection(df_trails, feature_list, 'time', r_seed=42, fname=out_fname, sel_type='backward', test_size=0.2)

# multiple linear regression
#multiple_linear_regression(df_trails, ['length', 'uphill', 'downhill'], 'time', r_seed=42, fname=out_fname, test_size=0.2)
multiple_linear_regression(df_trails, ['length', 'downhill'], 'time', r_seed=42, fname=out_fname, test_size=0.2)

# use knn regression as a comparison
knn_regression(df_trails, ['length', 'downhill'], 'time', k=5, r_seed=42, fname=out_fname, test_size=0.2)

# check bias-variance tradeoff
r2_train_list = []
r2_test_list = []

k_min = 2
k_max = 80

for i in range(k_min, k_max):
    r2_train, r2_test = knn_regression(df_trails, ['length', 'downhill'], 'time', k=i, r_seed=42, fname=out_fname, test_size=0.2)
    r2_train_list.append(r2_train)
    r2_test_list.append(r2_test)


x_knn = np.linspace(k_min, k_max, k_max-k_min)

fig, ax = plt.subplots(figsize=(7, 5))
ax.plot(x_knn, r2_train_list, color="C0", linestyle="-", linewidth=2, label="Train R2")
ax.plot(x_knn, r2_test_list, color="C1", linestyle="--", linewidth=2, label="Test R2")
ax.set_xlabel("Number of neighbors")
ax.set_ylabel("R2")
ax.set_title("Variance-bias tradeoff with kNN")
ax.legend()
ax.grid(True, alpha=0.3)
#ax.set_xlim(0, 10)
#ax.set_ylim(-1.5, 1.5)
fig.tight_layout()
fig.savefig("knn_BV_tradeoff.png", dpi=200)
