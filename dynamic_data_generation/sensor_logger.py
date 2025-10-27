import json
import os
import time
import random
from static_data_generation.FileToJsonConverter import FileToJsonConverter

class SensorDataLogger:
    """
    Handles high-speed, real-time logging of sensor data
    by appending each reading as a new JSON line.
    """
    
    def __init__(self, output_filepath):
        """
        Initializes the logger with a target file path.
        
        :param output_filepath: The path to the .jsonl file (e.g., 'sensor_data.jsonl')
        """
        self.output_filepath = output_filepath
        print(f"Logger initialized. Will write to: {self.output_filepath}")
        # Ensure directory exists
        os.makedirs(os.path.dirname(os.path.abspath(self.output_filepath)), exist_ok=True)


    def log_data(self, data_dict):
        """
        Takes a Python dictionary and appends it to the log
        file as a new JSON line.
        
        This is a very fast operation.
        
        :param data_dict: The sensor data to log (e.g., {'sensor_id': 5, 'temp': 22.5})
        """
        try:
            # 1. Convert the dictionary to a JSON string
            json_string = json.dumps(data_dict)
            
            # 2. Open the file in 'append' mode ('a') and write the new line
            with open(self.output_filepath, 'a', encoding='utf-8') as f:
                f.write(json_string + '\n') # Add a newline to separate JSON objects
                
        except Exception as e:
            print(f"Error logging data: {e}")
            
    def get_file_size(self):
        """Helper function to check the file size."""
        if os.path.exists(self.output_filepath):
            size_bytes = os.path.getsize(self.output_filepath)
            print(f"Current log file size: {size_bytes / 1024:.2f} KB")
        else:
            print("Log file does not exist yet.")
    
    def convert_to_standard_json(self, output_path):
        """
        Converts the logged JSONL file to a standard JSON file.
        
        :param output_path: The path to the desired output .json file.
        """
        converter = FileToJsonConverter()
        converter.convert_jsonl_to_json(self.output_filepath, output_path)


# --- Example: How to Use the Class ---

def simulate_sensor_stream(logger):
    """
    A simulation of a sensor sending data every half-second.
    """
    print("\n--- 🔴 Starting Sensor Simulation (Press Ctrl+C to stop) ---")
    sensor_id = "Sensor-A-100"
    reading_count = 0
    
    try:
        while True:
            reading_count += 1
            
            # 1. Generate dynamic data (simulating a sensor)
            dynamic_data = {
                'reading_id': reading_count,
                'sensor': sensor_id,
                'timestamp_ms': int(time.time() * 1000),
                'temperature_c': round(random.uniform(18.0, 25.0), 2),
                'humidity_pct': round(random.uniform(40.0, 65.0), 1)
            }
            
            # 2. Log the data (this is the fast part)
            print(f"Logging reading #{reading_count}: {dynamic_data['temperature_c']}°C")
            logger.log_data(dynamic_data)
            
            # Check file size every 10 readings
            if reading_count % 10 == 0:
                logger.get_file_size()

            # Wait for the next "sensor reading"
            time.sleep(0.5) 
            
    except KeyboardInterrupt:
        print("\n--- 🟢 Sensor Simulation Stopped ---")
        logger.get_file_size()
        print("\n--- Converting to standard JSON format ---")
        output_json_path = 'converted_sensor_data.json'
        logger.convert_to_standard_json(output_json_path)


if __name__ == "__main__":
    # 1. Set the output file path. '.jsonl' is the standard extension.
    log_file = 'live_sensor_data.jsonl'
    
    # 2. Initialize the logger class
    my_logger = SensorDataLogger(log_file)
    
    # 3. Start the simulation
    simulate_sensor_stream(my_logger)