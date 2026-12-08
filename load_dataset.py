import kagglehub
import os

os.makedirs("./data", exist_ok=True)

# Download latest version
path = kagglehub.dataset_download("blastchar/telco-customer-churn", output_dir="./data")

print("Path to dataset files:", path)