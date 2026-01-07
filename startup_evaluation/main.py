#!/usr/bin/env python3
"""
Startup Proposal Evaluation Script (Enhanced with Temperature and Evaluation Method Controls)

This script evaluates startup proposals using three main criteria: 
Feasibility, Potential for Impact, and Innovative Approach.

Key Features:
- Evaluates proposals based on user-defined criteria and scoring scale.
- Supports different prompt forms for varied instructions and tones.
- Temperature control for controlled experiments.
- Two evaluation methods: 'simultaneous' and 'sequential'.
- Generates heatmaps to visualize proposal scores.

Usage:
    python main.py [--form FORM_NAME] [--data DATA_PATH] [--output OUTPUT_DIR]
    
    Or modify config.py for default settings.
"""

import argparse
import sys

from src.config import (
    validate_experiment_config,
    get_experiment_config,
    print_experiment_config,
    CUSTOM_FEW_SHOT_EXAMPLES
)
from src.prompts import PROMPT_CONTENT_CONFIG
from src.data_loader import load_and_preprocess_data, prepare_example_dict
from src.evaluator import evaluate_proposals_for_form
from src.visualization import (
    convert_scores_to_numeric,
    generate_heatmaps,
    save_results,
    print_summary
)


def main():
    parser = argparse.ArgumentParser(
        description="Evaluate startup proposals using OpenAI API."
    )
    parser.add_argument(
        "--form", 
        type=str, 
        default="no_harsh",
        choices=list(PROMPT_CONTENT_CONFIG.keys()),
        help="Prompt form to use for evaluation"
    )
    parser.add_argument(
        "--data", 
        type=str, 
        default="data/health.xlsx",
        help="Path to the Excel file containing proposals"
    )
    parser.add_argument(
        "--output", 
        type=str, 
        default="output",
        help="Directory to save output files"
    )
    parser.add_argument(
        "--all-solutions",
        action="store_true",
        help="Evaluate all solutions instead of the predefined list"
    )
    
    args = parser.parse_args()
    
    # Validate configuration
    try:
        validate_experiment_config()
        print("✓ Experiment configuration validated successfully")
        print_experiment_config()
    except ValueError as e:
        print(f"✗ Configuration Error: {e}")
        print("Please fix the configuration in src/config.py")
        sys.exit(1)
    
    selected_prompt_form_name = args.form
    print(f"\n{'='*60}")
    print(f"Starting Evaluation for Prompt Form: '{selected_prompt_form_name}'")
    print(f"{'='*60}")
    
    # Load and preprocess data
    solution_ids = [] if args.all_solutions else None
    df_processed_data = load_and_preprocess_data(args.data, solution_ids=solution_ids)
    
    if len(df_processed_data) == 0:
        print("No proposals to evaluate. Exiting.")
        sys.exit(1)
    
    # Prepare examples if the form uses them
    current_form_config = PROMPT_CONTENT_CONFIG.get(selected_prompt_form_name)
    example_dict = None
    if current_form_config and current_form_config.get("use_dynamic_few_shot_examples"):
        example_dict = prepare_example_dict(df_processed_data, CUSTOM_FEW_SHOT_EXAMPLES)
    
    # Execute evaluation
    final_df = evaluate_proposals_for_form(
        df_processed_data.copy(), 
        selected_prompt_form_name, 
        example_dict=example_dict
    )
    
    # Post-processing
    final_df = convert_scores_to_numeric(final_df)
    
    # Get experiment configuration
    config = get_experiment_config()
    
    # Save results
    save_results(final_df, selected_prompt_form_name, config, args.output)
    
    # Generate visualizations
    heatmap_suffix = f"{selected_prompt_form_name}_temp{config['temperature']}_{config['evaluation_method']}"
    generate_heatmaps(final_df, heatmap_suffix, args.output)
    
    # Print summary
    print_summary(final_df, selected_prompt_form_name)
    
    print(f"\n✓ Evaluation for '{selected_prompt_form_name}' complete!")
    print(f"  Output files saved to: {args.output}/")


if __name__ == "__main__":
    main()
