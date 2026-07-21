import pandas as pd
import os

_dataset_name_ = [
    "application_train.csv",
    "bureau.csv",
    "bureau_balance.csv",
    "credit_card_balance.csv",
    "installments_payments.csv",
    "POS_CASH_balance.csv",
    "previous_application.csv",
]

_ROOT = "../data/Homer-credit-default-risk"
_SAMPLING_SIZE = 500

for dataset_name in _dataset_name_:
    data_sample = pd.read_csv(
        os.path.join(_ROOT, "data", dataset_name),
    )
