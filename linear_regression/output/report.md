Starting trails analysis.
Opening ../create_dataset/gpx_files/trails.csv file.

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
Train R2 = 0.520
Test R2 = 0.380


kNN regression: y=time, x=length, downhill
k = 2
Train R2 = 0.714
Test R2 = 0.033


kNN regression: y=time, x=length, downhill
k = 3
Train R2 = 0.637
Test R2 = 0.283


kNN regression: y=time, x=length, downhill
k = 4
Train R2 = 0.619
Test R2 = 0.311


kNN regression: y=time, x=length, downhill
k = 5
Train R2 = 0.520
Test R2 = 0.380


kNN regression: y=time, x=length, downhill
k = 6
Train R2 = 0.489
Test R2 = 0.457


kNN regression: y=time, x=length, downhill
k = 7
Train R2 = 0.448
Test R2 = 0.466


kNN regression: y=time, x=length, downhill
k = 8
Train R2 = 0.457
Test R2 = 0.502


kNN regression: y=time, x=length, downhill
k = 9
Train R2 = 0.451
Test R2 = 0.512


kNN regression: y=time, x=length, downhill
k = 10
Train R2 = 0.451
Test R2 = 0.484


kNN regression: y=time, x=length, downhill
k = 11
Train R2 = 0.448
Test R2 = 0.505


kNN regression: y=time, x=length, downhill
k = 12
Train R2 = 0.453
Test R2 = 0.481


kNN regression: y=time, x=length, downhill
k = 13
Train R2 = 0.443
Test R2 = 0.491


kNN regression: y=time, x=length, downhill
k = 14
Train R2 = 0.423
Test R2 = 0.484


kNN regression: y=time, x=length, downhill
k = 15
Train R2 = 0.422
Test R2 = 0.480


kNN regression: y=time, x=length, downhill
k = 16
Train R2 = 0.405
Test R2 = 0.460


kNN regression: y=time, x=length, downhill
k = 17
Train R2 = 0.401
Test R2 = 0.472


kNN regression: y=time, x=length, downhill
k = 18
Train R2 = 0.387
Test R2 = 0.466


kNN regression: y=time, x=length, downhill
k = 19
Train R2 = 0.388
Test R2 = 0.470


kNN regression: y=time, x=length, downhill
k = 20
Train R2 = 0.396
Test R2 = 0.470


kNN regression: y=time, x=length, downhill
k = 21
Train R2 = 0.387
Test R2 = 0.474


kNN regression: y=time, x=length, downhill
k = 22
Train R2 = 0.379
Test R2 = 0.478


kNN regression: y=time, x=length, downhill
k = 23
Train R2 = 0.369
Test R2 = 0.481


kNN regression: y=time, x=length, downhill
k = 24
Train R2 = 0.368
Test R2 = 0.486


kNN regression: y=time, x=length, downhill
k = 25
Train R2 = 0.363
Test R2 = 0.486


kNN regression: y=time, x=length, downhill
k = 26
Train R2 = 0.362
Test R2 = 0.476


kNN regression: y=time, x=length, downhill
k = 27
Train R2 = 0.355
Test R2 = 0.482


kNN regression: y=time, x=length, downhill
k = 28
Train R2 = 0.340
Test R2 = 0.472


kNN regression: y=time, x=length, downhill
k = 29
Train R2 = 0.345
Test R2 = 0.495


kNN regression: y=time, x=length, downhill
k = 30
Train R2 = 0.352
Test R2 = 0.497


kNN regression: y=time, x=length, downhill
k = 31
Train R2 = 0.348
Test R2 = 0.473


kNN regression: y=time, x=length, downhill
k = 32
Train R2 = 0.360
Test R2 = 0.471


kNN regression: y=time, x=length, downhill
k = 33
Train R2 = 0.354
Test R2 = 0.469


kNN regression: y=time, x=length, downhill
k = 34
Train R2 = 0.356
Test R2 = 0.475


kNN regression: y=time, x=length, downhill
k = 35
Train R2 = 0.353
Test R2 = 0.477


kNN regression: y=time, x=length, downhill
k = 36
Train R2 = 0.352
Test R2 = 0.475


kNN regression: y=time, x=length, downhill
k = 37
Train R2 = 0.359
Test R2 = 0.478


kNN regression: y=time, x=length, downhill
k = 38
Train R2 = 0.357
Test R2 = 0.480


kNN regression: y=time, x=length, downhill
k = 39
Train R2 = 0.354
Test R2 = 0.477


kNN regression: y=time, x=length, downhill
k = 40
Train R2 = 0.351
Test R2 = 0.469


kNN regression: y=time, x=length, downhill
k = 41
Train R2 = 0.346
Test R2 = 0.467


kNN regression: y=time, x=length, downhill
k = 42
Train R2 = 0.338
Test R2 = 0.463


kNN regression: y=time, x=length, downhill
k = 43
Train R2 = 0.334
Test R2 = 0.461


kNN regression: y=time, x=length, downhill
k = 44
Train R2 = 0.330
Test R2 = 0.459


kNN regression: y=time, x=length, downhill
k = 45
Train R2 = 0.326
Test R2 = 0.457


kNN regression: y=time, x=length, downhill
k = 46
Train R2 = 0.323
Test R2 = 0.457


kNN regression: y=time, x=length, downhill
k = 47
Train R2 = 0.318
Test R2 = 0.448


kNN regression: y=time, x=length, downhill
k = 48
Train R2 = 0.317
Test R2 = 0.445


kNN regression: y=time, x=length, downhill
k = 49
Train R2 = 0.318
Test R2 = 0.445


kNN regression: y=time, x=length, downhill
k = 50
Train R2 = 0.318
Test R2 = 0.448


kNN regression: y=time, x=length, downhill
k = 51
Train R2 = 0.317
Test R2 = 0.441


kNN regression: y=time, x=length, downhill
k = 52
Train R2 = 0.316
Test R2 = 0.440


kNN regression: y=time, x=length, downhill
k = 53
Train R2 = 0.313
Test R2 = 0.439


kNN regression: y=time, x=length, downhill
k = 54
Train R2 = 0.313
Test R2 = 0.432


kNN regression: y=time, x=length, downhill
k = 55
Train R2 = 0.311
Test R2 = 0.432


kNN regression: y=time, x=length, downhill
k = 56
Train R2 = 0.312
Test R2 = 0.427


kNN regression: y=time, x=length, downhill
k = 57
Train R2 = 0.308
Test R2 = 0.418


kNN regression: y=time, x=length, downhill
k = 58
Train R2 = 0.303
Test R2 = 0.420


kNN regression: y=time, x=length, downhill
k = 59
Train R2 = 0.304
Test R2 = 0.416


kNN regression: y=time, x=length, downhill
k = 60
Train R2 = 0.303
Test R2 = 0.414


kNN regression: y=time, x=length, downhill
k = 61
Train R2 = 0.298
Test R2 = 0.415


kNN regression: y=time, x=length, downhill
k = 62
Train R2 = 0.297
Test R2 = 0.404


kNN regression: y=time, x=length, downhill
k = 63
Train R2 = 0.295
Test R2 = 0.407


kNN regression: y=time, x=length, downhill
k = 64
Train R2 = 0.293
Test R2 = 0.410


kNN regression: y=time, x=length, downhill
k = 65
Train R2 = 0.290
Test R2 = 0.406


kNN regression: y=time, x=length, downhill
k = 66
Train R2 = 0.289
Test R2 = 0.409


kNN regression: y=time, x=length, downhill
k = 67
Train R2 = 0.292
Test R2 = 0.406


kNN regression: y=time, x=length, downhill
k = 68
Train R2 = 0.292
Test R2 = 0.403


kNN regression: y=time, x=length, downhill
k = 69
Train R2 = 0.290
Test R2 = 0.395


kNN regression: y=time, x=length, downhill
k = 70
Train R2 = 0.286
Test R2 = 0.390


kNN regression: y=time, x=length, downhill
k = 71
Train R2 = 0.286
Test R2 = 0.390


kNN regression: y=time, x=length, downhill
k = 72
Train R2 = 0.281
Test R2 = 0.384


kNN regression: y=time, x=length, downhill
k = 73
Train R2 = 0.278
Test R2 = 0.377


kNN regression: y=time, x=length, downhill
k = 74
Train R2 = 0.274
Test R2 = 0.373


kNN regression: y=time, x=length, downhill
k = 75
Train R2 = 0.269
Test R2 = 0.364


kNN regression: y=time, x=length, downhill
k = 76
Train R2 = 0.265
Test R2 = 0.355


kNN regression: y=time, x=length, downhill
k = 77
Train R2 = 0.262
Test R2 = 0.352


kNN regression: y=time, x=length, downhill
k = 78
Train R2 = 0.259
Test R2 = 0.347


kNN regression: y=time, x=length, downhill
k = 79
Train R2 = 0.257
Test R2 = 0.349

