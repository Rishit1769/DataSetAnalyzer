# Import NumPy library for numerical operations and array handling
import numpy as np

def analyzer(file_name):
    # Load data from CSV file into a NumPy array
    # delimiter=',' specifies that columns are separated by commas
    # skip_header=1 skips the first row (header row) to load only numerical data
    data = np.genfromtxt(file_name, delimiter=',', skip_header=1)
    
    # Calculate the average age value from the 3rd column (index 2)
    # data[:, 2] means "all rows (:) from column 2" - this extracts the entire Age column
    # np.nanmean() calculates mean while ignoring NaN (missing) values
    average_age = np.nanmean(data[:, 2])
    
    # Create a boolean mask identifying which cells in the Age column contain NaN (missing values)
    # np.isnan() returns True for NaN values, False for valid numbers
    nan_mask = np.isnan(data[:, 2])
    
    # Replace all NaN values in the Age column (index 2) with the calculated average age
    # data[nan_mask, 2] selects all rows where nan_mask is True, column 2
    data[nan_mask, 2] = average_age
    
    print("--- Cleaned NumPy Array Grid ---")
    print(data)

    headers = ["Size", "Bedrooms", "Age", "Price"]
    
    # Loop through each of the 4 columns (0=Size, 1=Bedrooms, 2=Age, 3=Price)
    for i in range(4):
        # data[:,i] extracts the entire column i from all rows (:)
        # This means "get all rows from column i"
        # For example: data[:,0] gets all Size values, data[:,1] gets all Bedroom values, etc.
        column_data = data[:,i]
        
        # Calculate minimum value in the column
        column_min = np.min(column_data)
        
        # Calculate maximum value in the column
        column_max = np.max(column_data)
        
        # Calculate mean (average) value in the column
        column_mean = np.mean(column_data)

        print(column_min)
        print(column_max)
        print(column_mean)

    print("\n--- CORRELATION MATRIX ---")
    # Calculate the correlation matrix for the dataset
    # np.corrcoef() computes the correlation coefficient between pairs of variables
    # Correlation coefficient ranges from -1 to 1:
    #   - 1 means perfect positive correlation (as one increases, the other increases)
    #   - 0 means no correlation
    #   - -1 means perfect negative correlation (as one increases, the other decreases)
    # rowvar=False means each column is a variable (not each row)
    correlation_matrix = np.corrcoef(data, rowvar=False)
    print(correlation_matrix)


# Call the analyzer function with the housing dataset CSV file
analyzer("housing_data.csv")