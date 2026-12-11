import gpxpy
import pandas as pd
import os
import math

def compute_distance(lat1, lon1, lat2, lon2):
    R = 6378.137; #Radius of earth in KM
    dLat = lat2 * math.pi / 180. - lat1 * math.pi / 180.
    dLon = lon2 * math.pi / 180. - lon1 * math.pi / 180.
    a = math.sin(dLat/2) * math.sin(dLat/2) +\
        math.cos(lat1 * math.pi / 180.) * math.cos(lat2 * math.pi / 180.) *\
        math.sin(dLon/2) * math.sin(dLon/2)
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1-a))
    d = R * c

    return d * 1000; #meters

gpx_list = []
gpx_path = "./gpx_files/"
filelist = os.listdir(gpx_path)
for i in filelist:
    if i.endswith(".gpx"):
        with open(gpx_path + i, 'r') as f:
            gpx_list.append(gpxpy.parse(f))

# Convert to a dataframe one point at a time.
trails = []

for gpx_i in gpx_list:
    points = []
    for segment in gpx_i.tracks[0].segments:
        for p in segment.points:
            points.append({
                'time': p.time,
                'latitude': p.latitude,
                'longitude': p.longitude,
                'elevation': p.elevation,
            })
    df = pd.DataFrame.from_records(points)

    #extract info about trail from datapoints:
    #time
    total_time = df['time'][df.index[-1]] - df['time'][df.index[0]]

    # length
    lat1 = lon1 = lat2 = lon2 = 0.
    length = 0.

    for p in range(0, len(df.index)-1):
        lat1 = df['latitude'][p]
        lon1 = df['longitude'][p]
        lat2 = df['latitude'][p+1]
        lon2 = df['longitude'][p+1]

        length += compute_distance(lat1, lon1, lat2, lon2)

    #uphill, downhill
    up = down = 0.
    for p in range(0, len(df.index)-1):
        elev1 = df['elevation'][p]
        elev2 = df['elevation'][p+1]

        diff = elev2 - elev1

        if diff >=0:
            up += diff
        else:
            down += diff

    # average slope
    diff_up = dist_up = 0.
    diff_down = dist_down = 0.
    max_slope_up = max_slope_down = 0.
    n_points = 1
    
    for p in range(0, len(df.index)-1):
        elev1 = df['elevation'][p]
        elev2 = df['elevation'][p+1]

        lat1 = df['latitude'][p]
        lon1 = df['longitude'][p]
        lat2 = df['latitude'][p+1]
        lon2 = df['longitude'][p+1]

        diff = elev2 - elev1
        dist = compute_distance(lat1, lon1, lat2, lon2)

        if diff >=0:
            diff_up += diff
            dist_up += dist
            if diff/dist > max_slope_up:
                max_slope_up = diff/dist
        else:
            diff_down += diff
            dist_down += dist
            if diff/dist < max_slope_down:
                max_slope_down = diff/dist

        #print(f"Point {p}: diff = {diff}, dist = {dist}, dist_up = {dist_up}, dist_down = {dist_down}, diff_up = {diff_up}, diff_down = {diff_down}, max_slope_up = {max_slope_up}, max_slope_down = {max_slope_down}")
        n_points += 1

    # compute average elevatio for uphill and downhill parts of trail
    slope_up = diff_up/dist_up
    slope_down = diff_down/dist_down

    # determine if circular path
    # distance between startind and final points
    print(len(df.index))
    dist_s_f = compute_distance(df['latitude'][0], df['longitude'][0], df['latitude'][len(df.index)-1], df['longitude'][len(df.index)-1])
    
    # assume a tolerance of 5% of total length
    if(dist_s_f <= 0.05*length):
        bool_circ = 1
    else:
        bool_circ = 0

    trails.append({
        'time': total_time,
        'length': length,
        'uphill': up,
        'downhill': -1*down,
        'avg_slope_up': slope_up,
        'avg_slope_down': slope_down,
        'max_slope_up': max_slope_up,
        'max_slope_down': max_slope_down,
        'circular': bool_circ
    })


df_trails = pd.DataFrame.from_records(trails)
#Convert timestamp to seconds
df_trails['time'] = df_trails['time'].dt.total_seconds()

print(df_trails)

#convert to csv for further analysis
df_trails.to_csv("./gpx_files/trails.csv", index=False)
