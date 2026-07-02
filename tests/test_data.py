import pytest
import pandas as pd
import numpy as np
from src.data import clean_missing_values

@pytest.fixture
def dirty_dataframe():
    data = {
        "satisfaction": [4.0, 2.0, np.nan, 5.0],
        "statut": ["Resté", "Parti", "Resté", np.nan]
    }
    return pd.DataFrame(data)

def test_clean_missing_values(dirty_dataframe):
    cleaned_df = clean_missing_values(dirty_dataframe)
    
    # Assertions
    assert len(cleaned_df) == 3
    assert cleaned_df["satisfaction"].iloc[2] == 3.0
    assert cleaned_df.isna().sum().sum() == 0