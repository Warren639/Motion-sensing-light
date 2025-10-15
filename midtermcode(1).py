# -- Step 1: Storing the new, more detailed data --
# Data for your custom-built (DIY) sensor
diy_distances_cm = [15, 30, 60, 90, 120, 150, 180, 220, 250, 300]
diy_voltages_v = [4.91, 4.78, 4.45, 3.92, 3.51, 3.15, 2.88, 2.43, 2.11, 1.75]
diy_motions = ['wave', 'wave', 'slow_walk', 'walk', 'walk', 'run', 'run', 'run', 'run', 'run']

# Data for the commercial sensor
comm_distances_cm = [15, 30, 60, 90, 120, 150, 180, 220, 250, 300]
comm_voltages_v = [4.98, 4.95, 4.89, 4.81, 4.73, 4.66, 4.57, 4.48, 4.39, 4.25]
comm_motions = ['wave', 'wave', 'slow_walk', 'walk', 'walk', 'run', 'run', 'run', 'run', 'run']


# -- Step 2: The Main Program Loop --
while True:
    print("\n--- Motion Sensor Analyzer ---")
    print("1. Show All Sensor Data")
    print("2. Compare Average Voltage")
    print("3. Graph Voltage vs. Distance")
    print("4. Exit")

    user_choice = input("Please enter an option (1-4): ")

    # -- Step 3: Decision Making --
    if user_choice == '1':
        print("\n--- DIY Sensor Data ---")
        for dist, volt, motion in zip(diy_distances_cm, diy_voltages_v, diy_motions):
            print(f"Distance: {dist} cm, Voltage: {volt} V, Motion: {motion}")

        print("\n--- Commercial Sensor Data ---")
        for dist, volt, motion in zip(comm_distances_cm, comm_voltages_v, comm_motions):
            print(f"Distance: {dist} cm, Voltage: {volt} V, Motion: {motion}")

    elif user_choice == '2':
        avg_diy_voltage = sum(diy_voltages_v) / len(diy_voltages_v)
        avg_comm_voltage = sum(comm_voltages_v) / len(comm_voltages_v)

        print("\n--- Average Voltage Comparison ---")
        print(f"DIY Sensor Average Voltage: {avg_diy_voltage:.2f} V")
        print(f"Commercial Sensor Average Voltage: {avg_comm_voltage:.2f} V")

        if avg_comm_voltage > avg_diy_voltage:
            print("Conclusion: The Commercial sensor maintains a higher average voltage.")
        else:
            print("Conclusion: The DIY sensor maintains a higher average voltage.")

    elif user_choice == '3':
        print("\n--- Graph of Voltage vs. Distance ---")
        print("(Each '*' represents approx 0.25 Volts)")

        print("\nDIY Sensor:")
        for i in range(len(diy_distances_cm)):
            voltage = diy_voltages_v[i]
            distance = diy_distances_cm[i]
            bar_length = int(voltage * 4)
            bar = '*' * bar_length
            print(f"{distance} cm:\t {bar}")

        print("\nCommercial Sensor:")
        for i in range(len(comm_distances_cm)):
            voltage = comm_voltages_v[i]
            distance = comm_distances_cm[i]
            bar_length = int(voltage * 4)
            bar = '*' * bar_length
            print(f"{distance} cm:\t {bar}")

    elif user_choice == '4':
        print("Exiting program.")
        break

    else:
        print("Invalid input. Please try again.")