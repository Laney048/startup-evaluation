# Startup Proposal Evaluation Script

A Python tool for evaluating startup proposals using OpenAI's GPT models. Originally designed for MIT Solve 2025 Global Health Challenge evaluation.

## Features

- **Multi-criteria evaluation**: Evaluates proposals on Feasibility, Potential for Impact, and Innovative Approach
- **Multiple prompt forms**: Supports different evaluation styles (`default`, `no_harsh`, `no_rubric`, `no_examples`, `without_everything`)
- **Temperature control**: Configurable temperature values (0.1, 0.3, 0.5, 0.7, 1.0) for controlled experiments
- **Two evaluation methods**:
  - `simultaneous`: All 3 criteria evaluated in one API call (faster, potential halo effect)
  - `sequential`: Each criterion evaluated separately (slower, reduces halo effect)
- **Few-shot learning**: Optional dynamic examples for improved scoring consistency
- **Visualizations**: Generates heatmaps to visualize proposal scores

## Project Structure

```
startup_evaluation/
├── main.py                 # Main entry point
├── requirements.txt        # Python dependencies
├── .env.example           # Example environment variables
├── .gitignore
├── README.md
├── src/
│   ├── __init__.py
│   ├── config.py          # Configuration settings
│   ├── prompts.py         # Prompt templates and configurations
│   ├── data_loader.py     # Data loading and preprocessing
│   ├── evaluator.py       # OpenAI API evaluation logic
│   └── visualization.py   # Output and visualization functions
├── data/                  # Place your data files here
│   └── health.xlsx        # (Your proposal data)
└── output/                # Generated output files
```

## Installation

1. Clone the repository:
```bash
git clone https://github.com/yourusername/startup-evaluation.git
cd startup-evaluation
```

2. Create a virtual environment (recommended):
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Set up environment variables:
```bash
cp .env.example .env
# Edit .env and add your OpenAI API key
```

## Configuration

Edit `src/config.py` to customize:

```python
# Experiment settings
EXPERIMENT_TEMPERATURE = 1.0    # 0.1, 0.3, 0.5, 0.7, or 1.0
EXPERIMENT_EVALUATION_METHOD = 'sequential'  # 'simultaneous' or 'sequential'

# OpenAI model
OPENAI_MODEL_NAME = "gpt-4o-mini"  # or "gpt-4o", etc.

# Solution IDs to evaluate (set to None for all)
SPECIFIC_SOLUTION_IDS = [95105, 93186, ...]

# Few-shot examples
CUSTOM_FEW_SHOT_EXAMPLES = {
    'high_scores': [97613],
    'low_scores': [97882],
    ...
}
```

## Usage

### Basic Usage

```bash
python main.py
```

### With Arguments

```bash
# Specify prompt form
python main.py --form default

# Use custom data file
python main.py --data path/to/your/data.xlsx

# Custom output directory
python main.py --output results/

# Evaluate all solutions (ignore SPECIFIC_SOLUTION_IDS)
python main.py --all-solutions

# Combine options
python main.py --form no_harsh --data data/health.xlsx --output output/
```

### Available Prompt Forms

| Form | Description |
|------|-------------|
| `default` | Full instructions with harsh scoring guidance |
| `no_harsh` | Same as default but without harsh scoring language |
| `no_rubric` | Without detailed rubric guidance |
| `no_examples` | Without few-shot examples |
| `without_everything` | Minimal instructions |

## Data Format

Your Excel file should contain the following columns:
- `Solution ID` (required)
- `Problem`
- `Solution`
- `Description`
- `Team`
- And any other relevant columns

## Output Files

The script generates:
- `startup_evaluations_results_{form}_{temp}_{method}.csv` - Full evaluation results
- `proposal_criteria_scores_heatmap_{form}_{temp}_{method}.png` - Score visualization

## License

MIT License

## Acknowledgments

Originally developed for MIT Solve 2025 Global Health Challenge evaluation.
