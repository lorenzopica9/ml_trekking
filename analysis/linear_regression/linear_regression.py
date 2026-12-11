from datetime import datetime
import os

import numpy as np
import pandas as pd

import statsmodels .api as sm

import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler # scale data as preprocessing
from sklearn.feature_selection import SequentialFeatureSelector

from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

from utilities.printing.print_info import print_to_file

from sklearn.model_selection import KFold

def linear_regression_1d(df, out_dir, feature, y_var, r_seed, fname, test_size=0.2):
    #Define x and y for the regression
    x = df[[feature]].to_numpy()
    y = df[y_var].to_numpy()

    # split train-test datasets
    x_train_unscaled, x_test_unscaled, y_train, y_test = train_test_split(x, y, test_size=test_size, random_state=r_seed)

    # scale data - fair comparison with knn regression, which is sensitive to scale
    scaler = StandardScaler()
    x_train = scaler.fit_transform(x_train_unscaled)
    x_test = scaler.transform(x_test_unscaled)

    # start regression
    x_const = sm.add_constant(x_train)
    model = sm.OLS(y_train, x_const)
    results = model.fit()

    print_to_file(fname, '')
    print_to_file(fname, 'Linear regression: y=' + y_var + ', x=' + feature)

    # compute and print values, uncertainties, t-statistics and p-values
    print_to_file(fname, 'Intercept = {:.2f} +- {:.2f}. t-statistic = {:.2f}, p-value = {:.3f}'.format(results.params[0], results.bse[0], results.tvalues[0], results.pvalues[0]))
    print_to_file(fname, 'Slope('+feature+') = {:.2f} +- {:.2f}. t-statistic = {:.2f}, p-value = {:.3f}'.format(results.params[1], results.bse[1], results.tvalues[1], results.pvalues[1]))
    
    # confidence intervals
    conf_int = results.conf_int(alpha=0.05)
    print_to_file(fname, 'Intercept CI @ 95% = [{:.2f}, {:.2f}]'.format(conf_int[0, 0], conf_int[0, 1]))
    print_to_file(fname, 'Slope('+feature+') CI @ 95% = [{:.2f}, {:.2f}]'.format(conf_int[1, 0], conf_int[1,1]))

    # model accuracy on train data
    rse = np.sqrt(results.scale)
    mse = mean_squared_error(y_train, results.predict(x_const))
    r2 = results.rsquared
    mae = mean_absolute_error(y_train, results.predict(x_const))

    # print train accuracy metrics
    print_to_file(fname, 'Train R2 = {:.2f}. (0: linear fit explains data variation)'.format(r2))
    print_to_file(fname, 'Train RSE = {:.2f}'.format(rse))
    print_to_file(fname, 'Train MSE = {:.2f}'.format(mse))
    print_to_file(fname, 'Train MAE = {:.2f}'.format(mae))

    # compute predictions on test data
    x_test_const = sm.add_constant(x_test)
    y_pred_test = results.predict(x_test_const)

    # evaluate model on test data and print to file
    r2_test = r2_score(y_test, y_pred_test)
    test_rse = np.sqrt(np.mean((y_test - y_pred_test) ** 2))
    test_mse = mean_squared_error(y_test, y_pred_test)
    mae_test = mean_absolute_error(y_test, y_pred_test)

    # print test accuracy metrics
    print_to_file(fname, f"Test R2 = {r2_test:.3f}")
    print_to_file(fname, f"Test RSE = {test_rse:.3f}")
    print_to_file(fname, f"Test MSE = {test_mse:.3f}")
    print_to_file(fname, f"Test MAE = {mae_test:.3f}")
    print_to_file(fname, '')

    # plot results
    x_grid = np.linspace(x_train.min(), x_train.max(), 200)
    # get prediction for each point in the grid
    pred = results.get_prediction(sm.add_constant(x_grid))
    sf = pred.summary_frame(alpha=0.05)

    fig, (ax, ax_res) = plt.subplots(
        2, 1, figsize=(7, 7),
        sharex=True,                          
        gridspec_kw={'height_ratios': [3, 1]}
    )
    ax.scatter(x_train, y_train, s=20, label='Data')
    ax.plot(x_grid, sf['mean'], color='C1', label='Fit')
    ax.fill_between(x_grid, sf['mean_ci_lower'], sf['mean_ci_upper'], color='C1', alpha=0.3, label='CI @ 95%')
    ax.set_xlabel(feature)

    ax.set_ylabel('time')
    ax.legend()

    # add residuals
    ax_res.scatter(x_train, results.resid, s=20, color='C0')
    ax_res.axhline(0, color='k', lw=1)
    ax_res.set_xlabel(feature)
    ax_res.set_ylabel('Residui')

    fig.tight_layout()

    out_dir_fig = out_dir / 'figs/'
    os.makedirs(out_dir_fig, exist_ok=True)
    fig.savefig(out_dir_fig / f'fit_{feature}.png', dpi=200)

    # add k-fold cross-validation
    kf = KFold(n_splits=5, shuffle=True, random_state=r_seed)
    kf_avg_r2 = []
    kf_avg_rse = []
    kf_avg_mse = []
    kf_avg_mae = []

    for train_index, test_index in kf.split(x):
        x_train_kf, x_test_kf = x[train_index], x[test_index]
        y_train_kf, y_test_kf = y[train_index], y[test_index]

        # scale data
        scaler_kf = StandardScaler()
        x_train_kf_scaled = scaler_kf.fit_transform(x_train_kf)
        x_test_kf_scaled = scaler_kf.transform(x_test_kf)

        # fit model
        model_kf = LinearRegression()
        model_kf.fit(x_train_kf_scaled, y_train_kf)

        # predict and evaluate on test set
        y_pred_kf = model_kf.predict(x_test_kf_scaled)
        r2_kf = r2_score(y_test_kf, y_pred_kf)
        mae_kf = np.mean(np.abs(y_test_kf - y_pred_kf))
        mse_kf = np.mean((y_test_kf - y_pred_kf) ** 2)
        kf_avg_r2.append(r2_kf)
        kf_avg_rse.append(np.sqrt(mse_kf))
        kf_avg_mse.append(mse_kf)
        kf_avg_mae.append(mae_kf)

    print_to_file(fname, 'K-fold cross-validation results:')
    print_to_file(fname, 'Average test R2 = {:.3f}'.format(np.mean(kf_avg_r2)))
    print_to_file(fname, 'Average test RSE = {:.3f}'.format(np.mean(kf_avg_rse)))
    print_to_file(fname, 'Average test MSE = {:.3f}'.format(np.mean(kf_avg_mse)))
    print_to_file(fname, 'Average test MAE = {:.3f}'.format(np.mean(kf_avg_mae)))

def variables_selection(df, features, y_var, r_seed, fname, sel_type, test_size=0.2):
    x = df[features].to_numpy()
    y = df[y_var].to_numpy()

    x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=test_size, random_state=r_seed)

    # Define model
    model = LinearRegression()

    # run selection
    sfs = SequentialFeatureSelector(model, n_features_to_select=2, direction=sel_type)
    sfs.fit(x_train, y_train)
    result = sfs.get_support()
    print_to_file(fname, 'Features '+sel_type+' selection')
    print_to_file(fname, 'Features: ' + ', '.join(features))
    print_to_file(fname, 'Results : ' + ', '.join(str(r) for r in result))
    


def multiple_linear_regression(df, out_dir, features, y_var, r_seed, fname, test_size=0.2):
    #Define x and y for the regression
    x = df[features].to_numpy()
    y = df[y_var].to_numpy()

    # create output directory for figures
    out_dir_fig = out_dir / 'figs/'
    os.makedirs(out_dir_fig, exist_ok=True)
    
    # split data into train and test datasets
    x_train_unscaled, x_test_unscaled, y_train, y_test = train_test_split(x, y, test_size=test_size, random_state=r_seed)

    # scale data before regression - fair comparison with knn regression, which is sensitive to scale
    scaler = StandardScaler()
    x_train = scaler.fit_transform(x_train_unscaled)
    x_test = scaler.transform(x_test_unscaled)

    # define train df for later plotting
    df_train = pd.DataFrame(x_train, columns=features)
    df_train[y_var] = y_train
    x_const = sm.add_constant(df_train[features])

    model = sm.OLS(y_train, x_const)
    results = model.fit()

    print_to_file(fname, '')
    print_to_file(fname, 'Multiple linear regression: y=' + y_var + ', x=' + ', '.join(features))

    # get confidence intervals
    conf_int = results.conf_int(alpha=0.05)

    # print results for intercept
    print_to_file(fname, 'Intercept = {:.2f} +- {:.2f}. t-statistic = {:.2f}, p-value = {:.3f}'.format(results.params['const'], results.bse['const'], results.tvalues['const'], results.pvalues['const']))

    # print results for features
    for feat in features:
        print_to_file(fname, 'Param_'+feat+' = {:.2f} +- {:.2f}. t-statistic = {:.2f}, p-value = {:.3f}'.format(results.params[feat], results.bse[feat], results.tvalues[feat], results.pvalues[feat]))
        # confidence intervals
        print_to_file(fname, 'Param_'+feat+' CI @ 95% = [{:.2f}, {:.2f}]'.format(conf_int.loc[feat, 0], conf_int.loc[feat, 1]))

    # model accuracy on train data
    rse = np.sqrt(results.scale)
    r2 = results.rsquared
    mae = mean_absolute_error(y_train, results.predict(x_const))
    mse = mean_squared_error(y_train, results.predict(x_const))
    f_stat = results.fvalue
    f_stat_pv = results.f_pvalue

    # print train accuracy metrics
    print_to_file(fname, 'Train R2 = {:.2f}. (0: linear fit explains data variation)'.format(r2))
    print_to_file(fname, 'Train RSE = {:.2f}'.format(rse))
    print_to_file(fname, 'Train MSE = {:.2f}'.format(mse))
    print_to_file(fname, 'Train MAE = {:.2f}'.format(mae))
    print_to_file(fname, 'Train F-stat = {:.2f}, p-value = {:.2f}'.format(f_stat, f_stat_pv))

    # evaluate model on test data and print to file
    x_test_const = sm.add_constant(x_test)
    y_pred_test = results.predict(x_test_const)
    r2_test = r2_score(y_test, y_pred_test)
    rse_test = np.sqrt(np.mean((y_test - y_pred_test) ** 2))
    mse_test = mean_squared_error(y_test, y_pred_test)
    mae_test = mean_absolute_error(y_test, y_pred_test)

    # print test accuracy metrics
    print_to_file(fname, f"Test R2 = {r2_test:.3f}")
    print_to_file(fname, f"Test RSE = {rse_test:.3f}")
    print_to_file(fname, f"Test MSE = {mse_test:.3f}")
    print_to_file(fname, f"Test MAE = {mae_test:.3f}")
    print_to_file(fname, '')

    
    if(len(features) == 2):
        n_grid=30

        # 2D grid on plane (x_train, y_train)
        # linspace of each feature, on interval observed on data
        x_range = np.linspace(df_train[features[0]].min(), df_train[features[0]].max(), n_grid)
        y_range = np.linspace(df_train[features[1]].min(), df_train[features[1]].max(), n_grid)

        # get 2D matrices from 1D vectors
        # xx[i,j], yy[i,j] are (i,j) 2D coordinates of grid
        xx, yy = np.meshgrid(x_range, y_range)

        # build df for prediction - 1D vector from 2D grid as get_prediction takes a vector
        X_pred = pd.DataFrame({
            features[0]: xx.ravel(),
            features[1]: yy.ravel(),
        })

        # has_constant='add' to add the intercept column
        pred = results.get_prediction(sm.add_constant(X_pred, has_constant='add'))

        # convert predicted_mean (1D) to 2D matrix in order to plot the fit
        zz = pred.predicted_mean.reshape(xx.shape)

        # 3D fig
        fig = plt.figure(figsize=(8, 6))
        ax = fig.add_subplot(111, projection='3d')

        # observed points: uno scatter in 3D, un punto per riga del DataFrame
        ax.scatter(df_train[features[0]], df_train[features[1]], df_train[y_var], s=20, color='C0', label='Dati')

        # superficie di fit: il piano (o superficie) previsto dal modello
        ax.plot_surface(xx, yy, zz, color='C1', alpha=0.4)

        ax.set_xlabel(features[0])
        ax.set_ylabel(features[1])
        ax.set_zlabel(y_var)
        fig.tight_layout()

        out_fig_name = f'{out_dir_fig / f"fit3d_{features[0]}_{features[1]}.png"}'
        fig.savefig(out_fig_name, dpi=200)
        plt.close(fig)

    # plot projection on each feature to estimate fit quality
    fig_proj = plt.figure(figsize=(12, 8))
    sm.graphics.plot_partregress_grid(results, fig=fig_proj)
    fig_proj.tight_layout()
    out_fig_name = f'{out_dir_fig / f"fit3d_partial_regression_grid.png"}'
    fig_proj.savefig(out_fig_name, dpi=200)

    # add k-fold cross-validation
    kf = KFold(n_splits=5, shuffle=True, random_state=r_seed)
    kf_avg_r2 = []
    kf_avg_rse = []
    kf_avg_mse = []
    kf_avg_mae = []

    for train_index, test_index in kf.split(x):
        x_train_kf, x_test_kf = x[train_index], x[test_index]
        y_train_kf, y_test_kf = y[train_index], y[test_index]

        # scale data
        scaler_kf = StandardScaler()
        x_train_kf_scaled = scaler_kf.fit_transform(x_train_kf)
        x_test_kf_scaled = scaler_kf.transform(x_test_kf)

        # fit model
        model_kf = LinearRegression()
        model_kf.fit(x_train_kf_scaled, y_train_kf)

        # predict and evaluate on test set
        y_pred_kf = model_kf.predict(x_test_kf_scaled)
        r2_kf = r2_score(y_test_kf, y_pred_kf)
        mae_kf = np.mean(np.abs(y_test_kf - y_pred_kf))
        mse_kf = np.mean((y_test_kf - y_pred_kf) ** 2)
        kf_avg_r2.append(r2_kf)
        kf_avg_rse.append(np.sqrt(mse_kf))
        kf_avg_mse.append(mse_kf)
        kf_avg_mae.append(mae_kf)


    print_to_file(fname, 'K-fold cross-validation results:')
    print_to_file(fname, 'Average test R2 = {:.3f}'.format(np.mean(kf_avg_r2)))
    print_to_file(fname, 'Average test RSE = {:.3f}'.format(np.mean(kf_avg_rse)))
    print_to_file(fname, 'Average test MSE = {:.3f}'.format(np.mean(kf_avg_mse)))
    print_to_file(fname, 'Average test MAE = {:.3f}'.format(np.mean(kf_avg_mae)))
