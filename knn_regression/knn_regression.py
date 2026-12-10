from datetime import datetime

import numpy as np
import pandas as pd

import statsmodels .api as sm


import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler # scale data as preprocessing
from sklearn.preprocessing import MinMaxScaler   # scale data in 0-1 range
from sklearn.feature_selection import SequentialFeatureSelector

from sklearn.linear_model import LinearRegression
from sklearn.neighbors import KNeighborsRegressor
from sklearn.metrics import r2_score

from utilities.printing.print_info import print_to_file


def knn_regression(df, features, y_var, k, r_seed, fname, test_size=0.2):
    #Define x and y for the regression
    x = df[features].to_numpy()
    y = df[y_var].to_numpy()
    
    # split data into train and test datasets
    x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=test_size, random_state=r_seed)

    # define train df for later plotting
    df_train = pd.DataFrame(x_train, columns=features)
    df_train[y_var] = y_train
    x_const = sm.add_constant(df_train[features])

    knn_regressor = KNeighborsRegressor(n_neighbors=k)
    knn_regressor.fit(x_train, y_train)

    print_to_file(fname, '')
    print_to_file(fname, 'kNN regression: y=' + y_var + ', x=' + ', '.join(features))
    print_to_file(fname, 'k = {}'.format(k))

    # get prediction for train variables
    y_pred_train = knn_regressor.predict(x_train)

    # get predictions
    y_pred_test = knn_regressor.predict(x_test)
    y_pred_train = knn_regressor.predict(x_train)

    # knn_regressor accuracy
    r2_train = r2_score(y_train, y_pred_train)
    r2_test = r2_score(y_test, y_pred_test)

    print_to_file(fname, 'Train R2 = {:.3f}'.format(r2_train))
    print_to_file(fname, 'Test R2 = {:.3f}'.format(r2_test))
    print_to_file(fname, '')

    return [r2_train, r2_test]
