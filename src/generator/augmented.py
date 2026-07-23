import pandas as pd
import os

from tqdm import tqdm
from typing import List
from pathlib import PurePath, Path

_offsets_ = [
    0,
    100_000_000,
    200_000_000,
    # 300_000_000,
]

_ratios_ = [0.2, 0.3, 0.4]

_dataset_name_s = [
    "application_train.csv",
    "bureau.csv",
    "bureau_balance.csv",
    "credit_card_balance.csv",
    "installments_payments.csv",
    "POS_CASH_balance.csv",
    "previous_application.csv",
]

# _root_ = "./data/home-credit-default-risk/"
__ROOT = Path(__file__).resolve().parents[2]
__INPUT_ROOT = PurePath(__ROOT, "data/home-credit-default-risk")
__OUTPUT_ROOT = PurePath(__ROOT, "data/home-credit-default-risk-augmented")
print("input root:", __INPUT_ROOT)

_chunk_size = 200_0000

Path(__OUTPUT_ROOT).mkdir(parents=True, exist_ok=True)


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
    input_root: PurePath,
    output_root: PurePath,
    offsets: List[int],
    ratios: List[float],
    chunksize: int,
):
    """increase all dataframe"""
    header = True

    for offset, ratio in zip(offsets, ratios):
        df_chunks = pd.read_csv(
            PurePath(input_root, df_name),
            chunksize=chunksize,
            low_memory=False,
        )
        for i, chunk in enumerate(tqdm(df_chunks)):
            chunk_augmented = augmented_dataframe_chunk(
                chunk, offset=offset, ratio=ratio
            )
            chunk_augmented.to_csv(
                os.path.join(output_root, df_name), header=header, mode="a", index=False
            )
            # print(f"Chunk No {i} done !")
            header = False

        print("Offset:", offset)


# process all files
for dataset_name in _dataset_name_s:
    augmented_dataset(
        df_name=dataset_name,
        input_root=__INPUT_ROOT,
        output_root=__OUTPUT_ROOT,
        offsets=_offsets_,
        ratios=_ratios_,
        chunksize=_chunk_size,
    )
