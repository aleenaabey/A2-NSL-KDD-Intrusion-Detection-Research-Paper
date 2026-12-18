
from pathlib import Path
import pandas as pd

# Dataset column names
columns = [
    "duration", "protocol_type", "service", "flag",
    "src_bytes", "dst_bytes", "land", "wrong_fragment",
    "urgent", "hot", "num_failed_logins", "logged_in",
    "num_compromised", "root_shell", "su_attempted",
    "num_root", "num_file_creations", "num_shells",
    "num_access_files", "num_outbound_cmds",
    "is_host_login", "is_guest_login", "count",
    "srv_count", "serror_rate", "srv_serror_rate",
    "rerror_rate", "srv_rerror_rate", "same_srv_rate",
    "diff_srv_rate", "srv_diff_host_rate",
    "dst_host_count", "dst_host_srv_count",
    "dst_host_same_srv_rate", "dst_host_diff_srv_rate",
    "dst_host_same_src_port_rate",
    "dst_host_srv_diff_host_rate",
    "dst_host_serror_rate", "dst_host_srv_serror_rate",
    "dst_host_rerror_rate", "dst_host_srv_rerror_rate",
    "label", "difficulty"
]

# Locate dataset files
main_folder = Path(__file__).resolve().parents[2]

train_path = main_folder / "KDDTrain+.txt"
test_path = main_folder / "KDDTest+.txt"

# Load datasets with column names
train_data = pd.read_csv(train_path, header=None, names=columns)
test_data = pd.read_csv(test_path, header=None, names=columns)

# Convert labels into binary categories
train_data["label"] = train_data["label"].apply(
    lambda x: "Normal" if x == "normal" else "Attack"
)

test_data["label"] = test_data["label"].apply(
    lambda x: "Normal" if x == "normal" else "Attack"
)

# Separate features and target
X_train = train_data.drop(columns=["label", "difficulty"])
y_train = train_data["label"]

X_test = test_data.drop(columns=["label", "difficulty"])
y_test = test_data["label"]

# Display information
print("DATA PREPARATION SUMMARY")

print("\nTraining features:", X_train.shape)
print("Testing features:", X_test.shape)

print("\nTraining class distribution:")
print(y_train.value_counts())

print("\nTesting class distribution:")
print(y_test.value_counts())

# Encode categorical features
X_train = pd.get_dummies(X_train)
X_test = pd.get_dummies(X_test)

# Align training and testing columns
X_train, X_test = X_train.align(
    X_test, join="outer", axis=1, fill_value=0
)

print("\nAfter encoding:")
print("Training features:", X_train.shape)
print("Testing features:", X_test.shape)

print("\nDataset preparation completed!")
