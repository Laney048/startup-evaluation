"""
Data loading and preprocessing functions.
"""

import re
import pandas as pd
from tqdm import tqdm

from .config import SPECIFIC_SOLUTION_IDS


def load_and_preprocess_data(data_path="data/health.xlsx", solution_ids=None):
    """
    Loads data from Excel file, optionally filters for specific Solution IDs,
    and preprocesses the data for LLM input.
    
    Args:
        data_path: Path to the Excel file containing proposals.
        solution_ids: List of Solution IDs to include. If None, uses SPECIFIC_SOLUTION_IDS from config.
                     If empty list, includes all solutions.
    
    Returns:
        pd.DataFrame: Processed DataFrame with 'Combined' column.
    """
    if solution_ids is None:
        solution_ids = SPECIFIC_SOLUTION_IDS
    
    try:
        df = pd.read_excel(data_path)
        tqdm.write(f"Successfully loaded {data_path}")
        
        # Filter the DataFrame if specific Solution IDs are provided
        if solution_ids:
            df_filtered = df[df['Solution ID'].isin(solution_ids)].copy()
            tqdm.write(f"Filtered to include {len(solution_ids)} specific Solution IDs")
            tqdm.write(f"Number of proposals after filtering: {len(df_filtered)}")
        else:
            df_filtered = df.copy()
            tqdm.write(f"Using all {len(df_filtered)} proposals")
            
    except FileNotFoundError:
        tqdm.write(f"{data_path} not found. Using dummy sample data for demonstration.")
        df_filtered = _create_sample_data()

    df_processed = df_filtered.copy()
    
    # Drop unnecessary columns
    dropped_cols = [
        'Created', 'Updated', 'User / Team', 'Name',
        'Team Leader', 'Team Leader Email', 'Status', 
        'Submitted At', 'Title', 'Terms Accepted'
    ]
    existing_dropped_cols = [col for col in dropped_cols if col in df_processed.columns]
    df_processed = df_processed.drop(columns=existing_dropped_cols, axis=1, errors='ignore')

    # Combine all columns into a single text field
    def combine_columns(row):
        parts = []
        if "Solution ID" in row.index:
            parts.append(f"Solution ID: {row['Solution ID']}")

        for col in row.index:
            if col != "Solution ID":
                parts.append(f"{col}: {row[col]}")

        return '\n '.join(parts)

    df_processed['Combined'] = df_processed.apply(combine_columns, axis=1)
    # Remove HTML tags
    df_processed["Combined"] = df_processed["Combined"].apply(lambda x: re.sub('<.*?>', '', str(x)))
    
    return df_processed


def _create_sample_data():
    """Create sample data for demonstration purposes."""
    sample_data = {
        'Solution ID': [1, 2, 3, 4, 5],
        'Problem': [
            'Lack of clean water', 
            'Poor education access', 
            'Food waste', 
            'Mental health stigma', 
            'Lack of digital literacy'
        ],
        'Solution': [
            'Solar water purifier for rural areas', 
            'Interactive online learning platform', 
            'AI-powered food distribution system', 
            'Community-based mental health support', 
            'Free coding bootcamps for youth'
        ],
        'Description': [
            'Our solar water purifier uses advanced filtration to provide clean drinking water to remote villages. It is low-cost, easy to maintain, but requires initial funding for widespread deployment.',
            'An adaptive online platform that uses gamification and personalized learning paths to improve educational outcomes for underserved communities. Needs strong internet infrastructure.',
            'This system uses machine learning to predict food surplus and efficiently redistribute it to food banks, reducing waste and feeding the needy. Requires partnerships with food producers and retailers.',
            'A peer-support network combined with accessible therapy sessions to combat mental health stigma and provide immediate support. Relies heavily on volunteer commitment and community trust.',
            'Intensive bootcamps teaching essential coding skills to unemployed youth, preparing them for tech jobs in a rapidly evolving economy.'
        ],
        'Team': ['Aqua Innovators', 'EdTech Pioneers', 'ZeroWaste Solutions', 'Mindful Minds', 'CodeUp']
    }
    return pd.DataFrame(sample_data)


def prepare_example_dict(df, example_solution_ids):
    """
    Prepare example dictionary for few-shot learning.
    
    Args:
        df: DataFrame with proposal data.
        example_solution_ids: Dictionary mapping example types to Solution IDs.
    
    Returns:
        dict: Dictionary mapping example types to (solution_id, solution_text) tuples.
    """
    if not example_solution_ids:
        return {}
    
    example_dict = {}
    for example_type, solution_ids in example_solution_ids.items():
        example_dict[example_type] = []
        for sol_id in solution_ids:
            if sol_id in df["Solution ID"].values:
                solution_text = df[df["Solution ID"] == sol_id].iloc[0]["Combined"]
                example_dict[example_type].append((sol_id, solution_text))
            else:
                tqdm.write(f"Warning: Example Solution ID {sol_id} not found for '{example_type}'.")
    
    return example_dict
