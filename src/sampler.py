import pandas as pd
import random
from pathlib import Path, PurePath

_dataset_name_s = [
    "application_train.csv",
    "bureau.csv",
    "bureau_balance.csv",
    "credit_card_balance.csv",
    "installments_payments.csv",
    "POS_CASH_balance.csv",
    "previous_application.csv",
]

__ROOT_DIR = Path(__file__).resolve().parents[1]


_OUTPUT_DIR = PurePath(__ROOT_DIR / "tests/data")
_INPUT_ROOT = PurePath(__ROOT_DIR, "data/Home-credit-default-risk")
_CHUNK_SIZE = 500
_p = 0.01
# create test/data
Path(_OUTPUT_DIR).mkdir(parents=True, exist_ok=True)

for dataset_name in _dataset_name_s:
    header = True

    data_sample_chunks = pd.read_csv(
        PurePath(_INPUT_ROOT, dataset_name),
        chunksize=_CHUNK_SIZE,
        skiprows=lambda i: i > 0 and random.random() > _p,
    )

    for chunk in data_sample_chunks:
        chunk.to_csv(
            PurePath(_OUTPUT_DIR, dataset_name),
            mode="a",
            header=header,
            index=False,
        )

        header = False
