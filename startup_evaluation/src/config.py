"""
Configuration settings for Startup Proposal Evaluation.

Modify EXPERIMENT_TEMPERATURE and EXPERIMENT_EVALUATION_METHOD to run different experiments.
"""

import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# --- Temperature and Evaluation Method Configuration ---
TEMPERATURE_VALUES = [0.1, 0.3, 0.5, 0.7, 1.0]

EVALUATION_METHODS = {
    'simultaneous': 'Evaluate all 3 criteria in one API call (faster, potential halo effect)',
    'sequential': 'Evaluate each criterion separately in 3 calls (slower, reduces halo effect)'
}

# ===== USER CONFIGURATION SETTINGS =====
EXPERIMENT_TEMPERATURE = 1.0  # Choose from TEMPERATURE_VALUES: 0.1, 0.3, 0.5, 0.7, or 1.0
EXPERIMENT_EVALUATION_METHOD = 'sequential'  # Choose: 'simultaneous' or 'sequential'

# OpenAI Configuration
OPENAI_API_KEY = os.environ.get("OPENAI_API_KEY")
OPENAI_MODEL_NAME = "gpt-4o-mini"  # or "gpt-4o", etc.

# Few-shot example Solution IDs
CUSTOM_FEW_SHOT_EXAMPLES = {
    'high_scores': [97613],
    'medium_scores': [97530],
    'low_scores': [97882],
    'criteria1_low_score': [96399],
    'criteria2_low_score': [95014],
    'criteria3_low_score': [95356]
}

# Solution IDs to evaluate (set to None to evaluate all)
SPECIFIC_SOLUTION_IDS = [
    95105, 93186, 94339, 96129, 97666, 94606, 96399, 95356, 92944, 93842,
    95635, 94618, 94620, 93347, 95014, 97703, 93736, 93235, 93367, 93113,
    94267, 95296, 97613, 94030, 94674, 96722, 94548, 95958, 97882, 95709,
    95838, 93662, 94819, 98021, 96614, 95847, 94181, 95721, 95729, 96631,
    97530, 95227, 94972
]


def validate_experiment_config():
    """Validate configuration settings."""
    if EXPERIMENT_TEMPERATURE not in TEMPERATURE_VALUES:
        raise ValueError(f"Temperature must be one of {TEMPERATURE_VALUES}. Got: {EXPERIMENT_TEMPERATURE}")
    if EXPERIMENT_EVALUATION_METHOD not in EVALUATION_METHODS:
        raise ValueError(f"Evaluation method must be one of {list(EVALUATION_METHODS.keys())}. Got: {EXPERIMENT_EVALUATION_METHOD}")
    if not OPENAI_API_KEY:
        raise ValueError("OPENAI_API_KEY environment variable is not set. Please set it in .env file or environment.")
    return True


def get_experiment_config():
    """Return current experimental configuration as a dictionary."""
    return {
        'temperature': EXPERIMENT_TEMPERATURE,
        'evaluation_method': EXPERIMENT_EVALUATION_METHOD,
        'method_description': EVALUATION_METHODS.get(EXPERIMENT_EVALUATION_METHOD, 'Unknown'),
        'model': OPENAI_MODEL_NAME
    }


def print_experiment_config():
    """Print current configuration in a formatted way."""
    print("\n" + "=" * 50)
    print("EXPERIMENT CONFIGURATION")
    print("=" * 50)
    config = get_experiment_config()
    print(f"Temperature:        {config['temperature']}")
    print(f"Evaluation Method:  {config['evaluation_method']}")
    print(f"Description:        {config['method_description']}")
    print(f"Model:              {config['model']}")
    print("=" * 50 + "\n")
