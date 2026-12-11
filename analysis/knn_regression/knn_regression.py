import numpy as np
import pandas as pd

import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler # scale data as preprocessing

from sklearn.neighbors import KNeighborsRegressor
from sklearn.metrics import r2_score

from sklearn.model_selection import KFold

from utilities.printing.print_info import print_to_file


def knn_regression(df, features, y_var, k, r_seed, fname, test_size=0.2):
    #Define x and y for the regression
    x = df[features].to_numpy()
    y = df[y_var].to_numpy()
    
    # split data into train and test datasets
    x_train_unscaled, x_test_unscaled, y_train, y_test = train_test_split(x, y, test_size=test_size, random_state=r_seed)

    # define train df for later plotting
    df_train = pd.DataFrame(x_train_unscaled, columns=features)
    df_train[y_var] = y_train

    scaler = StandardScaler()
    x_train = scaler.fit_transform(x_train_unscaled)
    x_test = scaler.transform(x_test_unscaled)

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
    rse_train = np.sqrt(np.mean((y_train - y_pred_train) ** 2))
    mae_train = np.mean(np.abs(y_train - y_pred_train))
    mse_train = np.mean((y_train - y_pred_train) ** 2)

    r2_test = r2_score(y_test, y_pred_test)
    rse_test = np.sqrt(np.mean((y_test - y_pred_test) ** 2))
    mae_test = np.mean(np.abs(y_test - y_pred_test))
    mse_test = np.mean((y_test - y_pred_test) ** 2)

    print_to_file(fname, 'Train R2 = {:.3f}'.format(r2_train))
    print_to_file(fname, 'Train RSE = {:.3f}'.format(rse_train))
    print_to_file(fname, 'Train MAE = {:.3f}'.format(mae_train))
    print_to_file(fname, 'Train MSE = {:.3f}'.format(mse_train))
    
    print_to_file(fname, 'Test R2 = {:.3f}'.format(r2_test))
    print_to_file(fname, 'Test RSE = {:.3f}'.format(rse_test))
    print_to_file(fname, 'Test MAE = {:.3f}'.format(mae_test))
    print_to_file(fname, 'Test MSE = {:.3f}'.format(mse_test))
    print_to_file(fname, '')

    # perform k-fold cross-validation
    kf = KFold(n_splits=5, shuffle=True, random_state=r_seed)
    kf_avg_r2 = []
    kf_avg_rse = []
    kf_avg_mae = []
    kf_avg_mse = []

    for train_index, test_index in kf.split(x):
        x_train_kf, x_test_kf = x[train_index], x[test_index]
        y_train_kf, y_test_kf = y[train_index], y[test_index]

        # scale data
        scaler = StandardScaler()
        x_train_kf_scaled = scaler.fit_transform(x_train_kf)
        x_test_kf_scaled = scaler.transform(x_test_kf)

        knn_regressor.fit(x_train_kf_scaled, y_train_kf)
        y_pred_kf = knn_regressor.predict(x_test_kf_scaled)

        r2_kf = r2_score(y_test_kf, y_pred_kf)
        mae_kf = np.mean(np.abs(y_test_kf - y_pred_kf))
        mse_kf = np.mean((y_test_kf - y_pred_kf) ** 2)

        kf_avg_r2.append(r2_kf)
        kf_avg_rse.append(np.sqrt(mse_kf))
        kf_avg_mae.append(mae_kf)
        kf_avg_mse.append(mse_kf)

    print_to_file(fname, 'kNN K-fold cross-validation results:')
    print_to_file(fname, 'Average test R2 = {:.3f}'.format(np.mean(kf_avg_r2)))
    print_to_file(fname, 'Average test RSE = {:.3f}'.format(np.mean(kf_avg_rse)))
    print_to_file(fname, 'Average test MAE = {:.3f}'.format(np.mean(kf_avg_mae)))
    print_to_file(fname, 'Average test MSE = {:.3f}'.format(np.mean(kf_avg_mse)))
    print_to_file(fname, '')

    return [r2_train, r2_test]


def knn_bias_variance_tradeoff(df, out_dir, features, y_var, k_min, k_max, r_seed, fname, test_size=0.2):
    r2_train_list = []
    r2_test_list = []

    for i in range(k_min, k_max):
        r2_train, r2_test = knn_regression(df, features, y_var, k=i, r_seed=r_seed, fname=fname, test_size=test_size)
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
    fig.savefig(out_dir / 'figs' / "knn_BV_tradeoff.png", dpi=200)

    return [r2_train_list, r2_test_list]