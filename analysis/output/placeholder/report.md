Starting trails analysis.
Opening /Users/lorenzo/Desktop/github_projects/ml_trekking/create_dataset/gpx_files/trails.csv file.
Inspecting dataset.
        time        length    uphill  downhill  circular
0  26213.000  22502.181797  1351.696  1337.932         1
1   6513.827   7097.441576   275.095   251.578         1
2  11338.000   9201.835875   431.610   417.747         1
3  17360.000  13889.194260  1421.888  1422.646         1
4  20785.000  10284.672067   340.989   328.751         1
DataFrame dimensions: (189, 5)
Number of rows: 189
Number of columns: 5
               time        length       uphill     downhill    circular
count    189.000000    189.000000   189.000000   189.000000  189.000000
mean   18902.956862  10909.835161   711.566857   705.513026    0.904762
std     8220.604437   4250.975391   371.149248   396.333178    0.294323
min     4443.000000   2903.012722    58.254000    25.204000    0.000000
25%    13180.000000   7929.242394   431.610000   417.747000    1.000000
50%    18514.000000  10485.916073   669.474000   669.235000    1.000000
75%    23258.901000  12697.440137   930.556000   928.858000    1.000000
max    73058.000000  29637.410163  2545.616000  2969.779000    1.000000
End dataset inspection.
Cleaning up missing values - dropping empty rows.
Categorical features one-hot encoding.
List of categorical features: circular
Producing exploratory grid.
Checking dataframe after cleanup, before regression.


Linear regression: y=time, x=length
Intercept = 5925.47 +- 1535.53. t-statistic = 3.86, p-value = 0.000
Slope(length) = 1.21 +- 0.13. t-statistic = 9.29, p-value = 0.000
Intercept CI @ 95% = [2891.25, 8959.70]
Slope(length) CI @ 95% = [0.95, 1.46]
RSE = 6844.44
R2 = 0.37. (0: linear fit explains data variation)


Linear regression: y=time, x=uphill
Intercept = 9314.47 +- 1219.72. t-statistic = 7.64, p-value = 0.000
Slope(uphill) = 13.97 +- 1.53. t-statistic = 9.14, p-value = 0.000
Intercept CI @ 95% = [6904.29, 11724.65]
Slope(uphill) CI @ 95% = [10.95, 16.99]
RSE = 6884.47
R2 = 0.36. (0: linear fit explains data variation)


Linear regression: y=time, x=downhill
Intercept = 9654.91 +- 1154.81. t-statistic = 8.36, p-value = 0.000
Slope(downhill) = 13.41 +- 1.42. t-statistic = 9.44, p-value = 0.000
Intercept CI @ 95% = [7372.98, 11936.83]
Slope(downhill) CI @ 95% = [10.61, 16.22]
RSE = 6804.49
R2 = 0.37. (0: linear fit explains data variation)


Linear regression: y=time, x=circular_1
Intercept = 19593.31 +- 2385.40. t-statistic = 8.21, p-value = 0.000
Slope(circular_1) = -408.49 +- 2495.23. t-statistic = -0.16, p-value = 0.870
Intercept CI @ 95% = [14879.73, 24306.89]
Slope(circular_1) CI @ 95% = [-5339.09, 4522.11]
RSE = 8600.68
R2 = 0.00. (0: linear fit explains data variation)

Features forward selection
Features: length, uphill, downhill, circular_1
Results : True, True, False, False
Features backward selection
Features: length, uphill, downhill, circular_1
Results : True, True, False, False

Multiple linear regression: y=time, x=length, downhill
Intercept = 5145.53 +- 1434.70. t-statistic = 3.59, p-value = 0.000
Param_length = 0.73 +- 0.15. t-statistic = 4.77, p-value = 0.000
Param_length CI @ 95% = [0.43, 1.04]
Param_downhill = 8.42 +- 1.69. t-statistic = 4.97, p-value = 0.000
Param_downhill CI @ 95% = [5.07, 11.76]
RSE = 6356.69
R2 = 0.46. (0: linear fit explains data variation)
F-stat = 62.41, p-value = 0.00


kNN regression: y=time, x=length, downhill
k = 5
Train R2 = 0.573
Test R2 = 0.651


kNN regression: y=time, x=length, downhill
k = 2
Train R2 = 0.816
Test R2 = 0.473


kNN regression: y=time, x=length, downhill
k = 3
Train R2 = 0.694
Test R2 = 0.473


kNN regression: y=time, x=length, downhill
k = 4
Train R2 = 0.649
Test R2 = 0.575


kNN regression: y=time, x=length, downhill
k = 5
Train R2 = 0.573
Test R2 = 0.651


kNN regression: y=time, x=length, downhill
k = 6
Train R2 = 0.573
Test R2 = 0.636


kNN regression: y=time, x=length, downhill
k = 7
Train R2 = 0.555
Test R2 = 0.645


kNN regression: y=time, x=length, downhill
k = 8
Train R2 = 0.543
Test R2 = 0.668


kNN regression: y=time, x=length, downhill
k = 9
Train R2 = 0.513
Test R2 = 0.690


kNN regression: y=time, x=length, downhill
k = 10
Train R2 = 0.498
Test R2 = 0.696


kNN regression: y=time, x=length, downhill
k = 11
Train R2 = 0.494
Test R2 = 0.702


kNN regression: y=time, x=length, downhill
k = 12
Train R2 = 0.502
Test R2 = 0.682


kNN regression: y=time, x=length, downhill
k = 13
Train R2 = 0.482
Test R2 = 0.662


kNN regression: y=time, x=length, downhill
k = 14
Train R2 = 0.480
Test R2 = 0.655


kNN regression: y=time, x=length, downhill
k = 15
Train R2 = 0.470
Test R2 = 0.669


kNN regression: y=time, x=length, downhill
k = 16
Train R2 = 0.463
Test R2 = 0.670


kNN regression: y=time, x=length, downhill
k = 17
Train R2 = 0.449
Test R2 = 0.658


kNN regression: y=time, x=length, downhill
k = 18
Train R2 = 0.442
Test R2 = 0.660


kNN regression: y=time, x=length, downhill
k = 19
Train R2 = 0.443
Test R2 = 0.655


kNN regression: y=time, x=length, downhill
k = 20
Train R2 = 0.432
Test R2 = 0.643


kNN regression: y=time, x=length, downhill
k = 21
Train R2 = 0.436
Test R2 = 0.660


kNN regression: y=time, x=length, downhill
k = 22
Train R2 = 0.437
Test R2 = 0.661


kNN regression: y=time, x=length, downhill
k = 23
Train R2 = 0.439
Test R2 = 0.646


kNN regression: y=time, x=length, downhill
k = 24
Train R2 = 0.441
Test R2 = 0.639


kNN regression: y=time, x=length, downhill
k = 25
Train R2 = 0.444
Test R2 = 0.642


kNN regression: y=time, x=length, downhill
k = 26
Train R2 = 0.445
Test R2 = 0.636


kNN regression: y=time, x=length, downhill
k = 27
Train R2 = 0.444
Test R2 = 0.636


kNN regression: y=time, x=length, downhill
k = 28
Train R2 = 0.442
Test R2 = 0.613


kNN regression: y=time, x=length, downhill
k = 29
Train R2 = 0.441
Test R2 = 0.616


kNN regression: y=time, x=length, downhill
k = 30
Train R2 = 0.440
Test R2 = 0.636


kNN regression: y=time, x=length, downhill
k = 31
Train R2 = 0.441
Test R2 = 0.639


kNN regression: y=time, x=length, downhill
k = 32
Train R2 = 0.438
Test R2 = 0.637


kNN regression: y=time, x=length, downhill
k = 33
Train R2 = 0.432
Test R2 = 0.639


kNN regression: y=time, x=length, downhill
k = 34
Train R2 = 0.428
Test R2 = 0.631


kNN regression: y=time, x=length, downhill
k = 35
Train R2 = 0.423
Test R2 = 0.623


kNN regression: y=time, x=length, downhill
k = 36
Train R2 = 0.424
Test R2 = 0.618


kNN regression: y=time, x=length, downhill
k = 37
Train R2 = 0.423
Test R2 = 0.628


kNN regression: y=time, x=length, downhill
k = 38
Train R2 = 0.422
Test R2 = 0.632


kNN regression: y=time, x=length, downhill
k = 39
Train R2 = 0.421
Test R2 = 0.627


kNN regression: y=time, x=length, downhill
k = 40
Train R2 = 0.419
Test R2 = 0.620


kNN regression: y=time, x=length, downhill
k = 41
Train R2 = 0.414
Test R2 = 0.621


kNN regression: y=time, x=length, downhill
k = 42
Train R2 = 0.405
Test R2 = 0.619


kNN regression: y=time, x=length, downhill
k = 43
Train R2 = 0.402
Test R2 = 0.615


kNN regression: y=time, x=length, downhill
k = 44
Train R2 = 0.401
Test R2 = 0.613


kNN regression: y=time, x=length, downhill
k = 45
Train R2 = 0.397
Test R2 = 0.611


kNN regression: y=time, x=length, downhill
k = 46
Train R2 = 0.392
Test R2 = 0.604


kNN regression: y=time, x=length, downhill
k = 47
Train R2 = 0.392
Test R2 = 0.601


kNN regression: y=time, x=length, downhill
k = 48
Train R2 = 0.390
Test R2 = 0.600


kNN regression: y=time, x=length, downhill
k = 49
Train R2 = 0.387
Test R2 = 0.600


kNN regression: y=time, x=length, downhill
k = 50
Train R2 = 0.386
Test R2 = 0.600


kNN regression: y=time, x=length, downhill
k = 51
Train R2 = 0.385
Test R2 = 0.597


kNN regression: y=time, x=length, downhill
k = 52
Train R2 = 0.384
Test R2 = 0.593


kNN regression: y=time, x=length, downhill
k = 53
Train R2 = 0.382
Test R2 = 0.586


kNN regression: y=time, x=length, downhill
k = 54
Train R2 = 0.382
Test R2 = 0.578


kNN regression: y=time, x=length, downhill
k = 55
Train R2 = 0.379
Test R2 = 0.569


kNN regression: y=time, x=length, downhill
k = 56
Train R2 = 0.374
Test R2 = 0.560


kNN regression: y=time, x=length, downhill
k = 57
Train R2 = 0.370
Test R2 = 0.566


kNN regression: y=time, x=length, downhill
k = 58
Train R2 = 0.369
Test R2 = 0.566


kNN regression: y=time, x=length, downhill
k = 59
Train R2 = 0.367
Test R2 = 0.560


kNN regression: y=time, x=length, downhill
k = 60
Train R2 = 0.365
Test R2 = 0.556


kNN regression: y=time, x=length, downhill
k = 61
Train R2 = 0.363
Test R2 = 0.549


kNN regression: y=time, x=length, downhill
k = 62
Train R2 = 0.361
Test R2 = 0.548


kNN regression: y=time, x=length, downhill
k = 63
Train R2 = 0.357
Test R2 = 0.544


kNN regression: y=time, x=length, downhill
k = 64
Train R2 = 0.355
Test R2 = 0.541


kNN regression: y=time, x=length, downhill
k = 65
Train R2 = 0.353
Test R2 = 0.543


kNN regression: y=time, x=length, downhill
k = 66
Train R2 = 0.351
Test R2 = 0.534


kNN regression: y=time, x=length, downhill
k = 67
Train R2 = 0.345
Test R2 = 0.533


kNN regression: y=time, x=length, downhill
k = 68
Train R2 = 0.341
Test R2 = 0.524


kNN regression: y=time, x=length, downhill
k = 69
Train R2 = 0.338
Test R2 = 0.521


kNN regression: y=time, x=length, downhill
k = 70
Train R2 = 0.337
Test R2 = 0.518


kNN regression: y=time, x=length, downhill
k = 71
Train R2 = 0.336
Test R2 = 0.514


kNN regression: y=time, x=length, downhill
k = 72
Train R2 = 0.334
Test R2 = 0.511


kNN regression: y=time, x=length, downhill
k = 73
Train R2 = 0.333
Test R2 = 0.509


kNN regression: y=time, x=length, downhill
k = 74
Train R2 = 0.330
Test R2 = 0.506


kNN regression: y=time, x=length, downhill
k = 75
Train R2 = 0.326
Test R2 = 0.505


kNN regression: y=time, x=length, downhill
k = 76
Train R2 = 0.323
Test R2 = 0.499


kNN regression: y=time, x=length, downhill
k = 77
Train R2 = 0.320
Test R2 = 0.495


kNN regression: y=time, x=length, downhill
k = 78
Train R2 = 0.317
Test R2 = 0.492


kNN regression: y=time, x=length, downhill
k = 79
Train R2 = 0.315
Test R2 = 0.488

