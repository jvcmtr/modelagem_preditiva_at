import kagglehub
from constants import DATA_DIR

# Download latest version
path = kagglehub.dataset_download("blastchar/telco-customer-churn", output_dir=DATA_DIR)

print("Path to dataset files:", path)