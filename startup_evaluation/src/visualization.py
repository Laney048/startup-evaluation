"""
Visualization and output functions for evaluation results.
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from tqdm import tqdm


def convert_scores_to_numeric(df_input):
    """
    Converts passing probability columns to numeric format.
    
    Args:
        df_input: DataFrame with evaluation results.
    
    Returns:
        pd.DataFrame: DataFrame with numeric score columns added.
    """
    df = df_input.copy()

    df['feasibility_passing_probability_numeric'] = pd.to_numeric(
        df['feasibility_passing_probability'], errors='coerce'
    )
    df['potential_of_impact_passing_probability_numeric'] = pd.to_numeric(
        df['potential_of_impact_passing_probability'], errors='coerce'
    )
    df['innovative_approach_passing_probability_numeric'] = pd.to_numeric(
        df['innovative_approach_passing_probability'], errors='coerce'
    )

    return df


def generate_heatmaps(df_input, form_name, output_dir="output"):
    """
    Generates and saves heatmap showing each proposal's scores across criteria.
    
    Args:
        df_input: DataFrame with numeric score columns.
        form_name: Name of the prompt form (used in filename).
        output_dir: Directory to save the heatmap.
    """
    import os
    os.makedirs(output_dir, exist_ok=True)
    
    df = df_input.copy()

    tqdm.write(f"\nGenerating Proposals vs. Criteria Scores Heatmap for '{form_name}'...")

    heatmap_data_columns = [
        'Solution ID',
        'feasibility_passing_probability_numeric',
        'potential_of_impact_passing_probability_numeric',
        'innovative_approach_passing_probability_numeric'
    ]
    
    actual_heatmap_cols = [col for col in heatmap_data_columns if col in df.columns]
    plot_scores_df = df[actual_heatmap_cols].copy()

    if plot_scores_df.empty:
        tqdm.write(f"Not enough data to generate heatmap for '{form_name}'.")
        return

    if 'Solution ID' in plot_scores_df.columns:
        numeric_score_cols = [col for col in plot_scores_df.columns if col != 'Solution ID']
        plot_scores_df = plot_scores_df.dropna(subset=numeric_score_cols)

        if plot_scores_df.empty:
            tqdm.write(f"Not enough valid numeric scores for heatmap '{form_name}'.")
            return

        plot_scores_df['Solution ID'] = plot_scores_df['Solution ID'].astype(str)
        plot_scores_df = plot_scores_df.set_index('Solution ID')

    plot_scores_df.columns = ['Feasibility', 'Impact', 'Innovative Approach']

    plt.figure(figsize=(12, max(6, len(plot_scores_df) * 0.4)))
    sns.heatmap(plot_scores_df, annot=True, cmap='viridis', fmt=".0f", 
                linewidths=.5, vmin=1, vmax=5)
    plt.title(f'Proposal Scores Across Criteria (Form: {form_name})')
    plt.xlabel('Evaluation Criteria')
    plt.ylabel('Proposal Solution ID')
    plt.tight_layout()

    output_path = f'{output_dir}/proposal_criteria_scores_heatmap_{form_name}.png'
    plt.savefig(output_path)
    plt.close()
    
    tqdm.write(f"Heatmap saved as '{output_path}'.")


def save_results(df, form_name, config, output_dir="output"):
    """
    Save evaluation results to CSV file.
    
    Args:
        df: DataFrame with evaluation results.
        form_name: Name of the prompt form.
        config: Experiment configuration dictionary.
        output_dir: Directory to save results.
    
    Returns:
        str: Path to the saved CSV file.
    """
    import os
    os.makedirs(output_dir, exist_ok=True)

    output_csv = (f"{output_dir}/startup_evaluations_results_"
                  f"{form_name}_"
                  f"temp{config['temperature']}_"
                  f"{config['evaluation_method']}.csv")

    # Add experiment configuration columns
    df['experiment_temperature'] = config['temperature']
    df['experiment_evaluation_method'] = config['evaluation_method']

    df.to_csv(output_csv, index=False)
    
    tqdm.write(f"\nResults saved to {output_csv}")
    tqdm.write(f"  Temperature: {config['temperature']}")
    tqdm.write(f"  Method: {config['evaluation_method']}")
    
    return output_csv


def print_summary(df, form_name):
    """
    Print summary statistics of the evaluation results.
    
    Args:
        df: DataFrame with evaluation results.
        form_name: Name of the prompt form.
    """
    print(f"\n{'='*60}")
    print(f"EVALUATION SUMMARY - {form_name}")
    print(f"{'='*60}")
    
    score_columns = [
        'feasibility_passing_probability_numeric',
        'potential_of_impact_passing_probability_numeric',
        'innovative_approach_passing_probability_numeric'
    ]
    
    for col in score_columns:
        if col in df.columns:
            criterion_name = col.replace('_passing_probability_numeric', '').replace('_', ' ').title()
            valid_scores = df[col].dropna()
            if len(valid_scores) > 0:
                print(f"\n{criterion_name}:")
                print(f"  Mean: {valid_scores.mean():.2f}")
                print(f"  Std:  {valid_scores.std():.2f}")
                print(f"  Min:  {valid_scores.min():.0f}")
                print(f"  Max:  {valid_scores.max():.0f}")
    
    print(f"\nTotal proposals evaluated: {len(df)}")
    print(f"{'='*60}\n")
