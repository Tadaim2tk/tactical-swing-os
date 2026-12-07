"""blank_fill.py – 欠損を空文字にした表を作る（表全体への `df.fillna("")` の置き換え）。

`df.fillna("")` は、数値の列（float64）に欠損があると、その列を黙って object に広げてから "" を入れていた。
pandas 3.1 はここで警告（Pandas4Warning）を出し、pandas 4 では例外にする。`pd.read_csv` は、空欄のある数値の列を
欠損のある float64 にするので、CSV を読んでそのまま `fillna("")` する処理は、空欄が1つでもあればこれに当たる。

2026-12-01、夜の定期実行のログで実際に警告を出していたのは、日次レポート（build_report.py）と Sheets への同期
（sync_to_sheets.py）の2か所だった。経緯は docs/operations_runbook.md §1k。
"""
from __future__ import annotations

import numpy as np
import pandas as pd


def fill_blank(df: pd.DataFrame) -> pd.DataFrame:
    """`df.fillna("")` と同じ表を返す（列の順・各列の型・1つ1つの値まで同じ）。渡された表は書き換えない。

    pandas が中でやっていた「欠損のある float の列を object に広げる」を、先に自分でやるだけ。
    ほかの列（欠損の無い数値・文字・真偽）には触らず、そのまま `fillna("")` に渡す。
    表全体を `astype(object)` にはしない: 整数や日付の列まで object になり、あとで文字にしたときの形が変わりうる。
    """
    widen = [
        position
        for position, dtype in enumerate(df.dtypes)
        if isinstance(dtype, np.dtype) and dtype.kind == "f" and df.iloc[:, position].isna().any()
    ]
    if widen:
        df = df.copy()
        for position in widen:
            df.isetitem(position, df.iloc[:, position].astype(object))
    return df.fillna("")
