class EPBPropagation:
    def __init__(self, start_times, speeds):
        """
        Initialize with known EPB start times and propagation speeds.

        :param start_times: List of EPB start times
        :param speeds: Corresponding propagation speeds
        """
        self.start_times = start_times
        self.speeds = speeds

    def calculate_direction(self, early_time_index, late_time_index):
        """
        Calculate the propagation direction from early to late time stations.

        :param early_time_index: Index of the early time station
        :param late_time_index: Index of the late time station
        :return: Propagation direction in degrees
        """
        if early_time_index < 0 or late_time_index >= len(self.start_times) or early_time_index >= late_time_index:
            raise ValueError("Invalid indices for early and late time stations.")

        early_time = self.start_times[early_time_index]
        late_time = self.start_times[late_time_index]
        speed = self.speeds[early_time_index]

        # Calculate the propagation time difference
        time_diff = late_time - early_time

        # Determine the direction based on speed and time difference
        direction = (speed * time_diff) % 360  # Ensuring direction is within 0-360 degrees
        return direction

    def analyze_propagation(self):
        """
        Analyze all known EPB start time data to determine propagation direction and speed.
        """
        for early_index in range(len(self.start_times)):
            for late_index in range(early_index + 1, len(self.start_times)):
                direction = self.calculate_direction(early_index, late_index)
                print(f"Propagation from {self.start_times[early_index]} to {self.start_times[late_index]}: "
                      f"Direction = {direction} degrees")


# Example usage
if __name__ == "__main__":
    epb_start_times = [0, 5, 10, 15]  # Example start times
    epb_speeds = [30, 60, 45, 75]      # Example speeds
    epb = EPBPropagation(epb_start_times, epb_speeds)
    epb.analyze_propagation()