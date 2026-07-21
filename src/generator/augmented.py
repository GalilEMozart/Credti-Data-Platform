import pandas as pd
import os

from tqdm import tqdm
from typing import List

_offsets_ = [
    100_000_000,
    200_000_000,
    300_000_000,
]

_ratios_ = [0.2, 0.3, 0.4]

_dataset_name_ = [
    "application_train.csv",
    "bureau.csv",
    "bureau_balance.csv",
    "credit_card_balance.csv",
    "installments_payments.csv",
    "POS_CASH_balance.csv",
    "previous_application.csv",
]

_root_ = "../data/home-credit-default-risk/"
_chunk_size = 200_0000


def augmented_dataframe_chunk(
    df: pd.DataFrame, offset: int = 100_000_000, ratio: float = 0.2
):
    """increase one chunk dataframe"""

    df = df.copy()
    key_column = [
        column_name for column_name in df.columns if column_name.startswith("SK_ID")
    ]
    if key_column:
        df[key_column] = df[key_column] + offset

    amount_column = [
        column_name for column_name in df.columns if column_name.startswith("AMT_")
    ]
    if amount_column:
        df[amount_column] += df[amount_column] * ratio

    return df


def augmented_dataset(
    df_name: str,
    root: str,
    offsets: List[int],
    ratios: List[int],
    chunksize: int,
    output_dir: str = "home-credit-default-risk-augmented",
):
    """increase all dataframe"""
    header = True

    for offset, ratio in zip(offsets, ratios):
        df_chunks = pd.read_csv(
            os.path.join(root, df_name),
            chunksize=chunksize,
            low_memory=False,
        )
        for i, chunk in enumerate(tqdm(df_chunks)):
            chunk_augmented = augmented_dataframe_chunk(
                chunk, offset=offset, ratio=ratio
            )
            chunk_augmented.to_csv(
                os.path.join(output_dir, df_name), header=header, mode="a", index=False
            )
            # print(f"Chunk No {i} done !")
            header = False

        print("Offset:", offset)


# process all files
for dataset_name in _dataset_name_:
    augmented_dataset(
        df_name=dataset_name,
        root=_root_,
        offsets=_offsets_,
        ratios=_ratios_,
        chunksize=_chunk_size,
    )
