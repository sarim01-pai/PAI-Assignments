import numpy as np

filename = "sensor_data.csv"  # Input CSV file name

data_list = []
with open(filename, 'r') as file:
    for line in file:
        values = line.strip().split(',')
        data_list.append(values)

sensor_data = np.array(data_list,dtype=float)

sensor_data[sensor_data == -999] = np.nan

sensor_data[(sensor_data < 0) | (sensor_data > 100)] = np.nan

mean_per_sensor = np.nanmean(sensor_data, axis=0)

median_per_hour = np.nanmedian(sensor_data, axis=1)

invalid_counts = np.sum(np.isnan(sensor_data), axis=0)
worst_sensor_index = np.argmax(invalid_counts)

print("\n===== DATA ANALYSIS RESULTS =====")
print("\nAverage moisture for each sensor (column-wise):")
print(mean_per_sensor)

print("\nMedian moisture for each hour (row-wise):")
print(median_per_hour)

print(f"\nSensor with the highest number of invalid readings: Column {worst_sensor_index}")
X_min = np.nanmin(sensor_data)
X_max = np.nanmax(sensor_data)

if X_max != X_min:
    sensor_data_normalized = (sensor_data - X_min) / (X_max - X_min)
else:
    sensor_data_normalized = np.zeros_like(sensor_data)


output_file = "sensor_data_normalized.csv"
np.savetxt(output_file, sensor_data_normalized, delimiter=',', fmt='%.4f')

print(f"\nCleaned and normalized data saved as '{output_file}' successfully.")
