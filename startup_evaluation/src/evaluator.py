"""
Evaluation functions for startup proposals using OpenAI API.
"""

import re
import json
import time
from concurrent.futures import ThreadPoolExecutor
from tqdm import tqdm
from openai import OpenAI, RateLimitError, APIConnectionError, APIStatusError

from .config import (
    OPENAI_API_KEY, OPENAI_MODEL_NAME, 
    EXPERIMENT_TEMPERATURE, EXPERIMENT_EVALUATION_METHOD, EVALUATION_METHODS
)
from .prompts import (
    get_prompts_for_form, build_single_criterion_prompt, PROMPT_CONTENT_CONFIG,
    BASE_CRITERIA_IMPACT_DEFINITION_CORE, BASE_CRITERIA_FEASIBILITY_DEFINITION_CORE,
    BASE_CRITERIA_INNOVATIVE_APPROACH_DEFINITION_CORE
)


# Initialize OpenAI client
_openai_client = None


def get_openai_client():
    """Get or initialize the OpenAI client."""
    global _openai_client
    if _openai_client is None and OPENAI_API_KEY:
        _openai_client = OpenAI(api_key=OPENAI_API_KEY)
    return _openai_client


def perform_openai_api_call(combined_text, prompt_form_name, example_dict=None):
    """
    Executes a single API call to OpenAI for evaluation (simultaneous method).
    All forms attempt a single unified API call expecting JSON.
    
    Args:
        combined_text: The combined proposal text to evaluate.
        prompt_form_name: The prompt form to use.
        example_dict: Optional dictionary with few-shot examples.
    
    Returns:
        dict: Evaluation results with feasibility, potential_of_impact, 
              innovative_approach, and raw_response_content.
    """
    client = get_openai_client()
    if client is None:
        tqdm.write(f"Skipping OpenAI API call for {prompt_form_name}. API client not initialized.")
        return _create_error_response("API skipped due to no client.")

    # Retrieve prompt components
    system_prompt, user_prompt_template, _ = get_prompts_for_form(prompt_form_name, example_dict=example_dict)
    full_user_prompt = user_prompt_template.format(combined_proposal_text=combined_text)

    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": full_user_prompt}
    ]

    # Extract Solution ID for logging
    solution_id_match = re.search(r'Solution ID: (\d+)', combined_text)
    solution_id_for_log = solution_id_match.group(1) if solution_id_match else "N/A"
    tqdm.write(f"Making OpenAI API call for proposal ID {solution_id_for_log} (Form: {prompt_form_name})...")

    # API Call with Retry Logic
    max_retries = 5
    base_delay = 1

    for attempt in range(max_retries):
        try:
            completion_args = {
                "model": OPENAI_MODEL_NAME,
                "messages": messages,
                "temperature": EXPERIMENT_TEMPERATURE,
                "response_format": {"type": "json_object"}
            }

            response = client.chat.completions.create(**completion_args)
            total_tokens = response.usage.total_tokens if response.usage else 0
            tqdm.write(f"API call for {solution_id_for_log} used {total_tokens} tokens.")

            response_content = response.choices[0].message.content if response.choices and response.choices[0].message else ""

            try:
                parsed_response = json.loads(response_content)
                return {
                    "feasibility": parsed_response.get('feasibility', {}),
                    "potential_of_impact": parsed_response.get('potential_of_impact', {}),
                    "innovative_approach": parsed_response.get('innovative_approach', {}),
                    "raw_response_content": response_content
                }
            except json.JSONDecodeError as json_e:
                tqdm.write(f"JSONDecodeError for proposal ID {solution_id_for_log}. Error: {json_e}")
                return _parse_fallback_response(response_content)

        except (RateLimitError, APIConnectionError, APIStatusError) as e:
            if attempt < max_retries - 1:
                wait_time = base_delay * (2 ** attempt)
                tqdm.write(f"API error for {solution_id_for_log}, attempt {attempt + 1}/{max_retries}. Retrying in {wait_time}s...")
                time.sleep(wait_time)
                continue
            else:
                tqdm.write(f"Max retries reached for proposal ID {solution_id_for_log}.")
                return _create_error_response(f"API call failed after retries: {e}")

        except Exception as e:
            tqdm.write(f"Unexpected error for proposal ID {solution_id_for_log}: {e}")
            return _create_error_response(f"API call failed: {e}")


def perform_sequential_api_call_single_criterion(combined_text, criterion_name, prompt_form_name, 
                                                   all_criteria_definitions, example_dict=None):
    """
    Make an API call to evaluate a SINGLE criterion.
    Part of sequential evaluation method.
    """
    client = get_openai_client()
    if client is None:
        tqdm.write(f"Skipping API call for {criterion_name}. API client not initialized.")
        return {"detailed_reasoning": "API skipped.", "summary_rationale": "API skipped.", "passing_probability": None}

    # Build the prompt
    system_message, user_message = build_single_criterion_prompt(
        criterion_name, combined_text, prompt_form_name, all_criteria_definitions, example_dict
    )

    messages = [
        {"role": "system", "content": system_message},
        {"role": "user", "content": user_message}
    ]

    # Extract Solution ID for logging
    solution_id_match = re.search(r'Solution ID: (\d+)', combined_text)
    solution_id_for_log = solution_id_match.group(1) if solution_id_match else "N/A"

    examples_info = " (with examples)" if example_dict and any(example_dict.values()) else " (no examples)"
    tqdm.write(f"  └─ Evaluating {criterion_name} for proposal ID {solution_id_for_log}{examples_info}...")

    # API Call with retry logic
    max_retries = 5
    base_delay = 1

    for attempt in range(max_retries):
        try:
            completion_args = {
                "model": OPENAI_MODEL_NAME,
                "messages": messages,
                "temperature": EXPERIMENT_TEMPERATURE,
                "response_format": {"type": "json_object"}
            }

            response = client.chat.completions.create(**completion_args)
            total_tokens = response.usage.total_tokens if response.usage else 0
            tqdm.write(f"    └─ {criterion_name} evaluation used {total_tokens} tokens")

            response_content = response.choices[0].message.content if response.choices and response.choices[0].message else ""

            try:
                parsed_response = json.loads(response_content)
                return parsed_response
            except json.JSONDecodeError as json_e:
                tqdm.write(f"JSONDecodeError for {criterion_name} in proposal ID {solution_id_for_log}. Error: {json_e}")
                return {
                    "detailed_reasoning": f"JSON parse error: {response_content}",
                    "summary_rationale": f"JSON parse error: {response_content[:200]}...",
                    "passing_probability": None
                }

        except (RateLimitError, APIConnectionError, APIStatusError) as e:
            if attempt < max_retries - 1:
                wait_time = base_delay * (2 ** attempt)
                tqdm.write(f"API error for {criterion_name}, retrying in {wait_time}s...")
                time.sleep(wait_time)
                continue
            else:
                tqdm.write(f"Max retries reached for {criterion_name}")
                return {
                    "detailed_reasoning": f"API error after retries: {e}",
                    "summary_rationale": f"API error: {e}",
                    "passing_probability": None
                }

        except Exception as e:
            tqdm.write(f"Unexpected error for {criterion_name}: {e}")
            return {
                "detailed_reasoning": f"API error: {e}",
                "summary_rationale": f"API error: {e}",
                "passing_probability": None
            }


def perform_sequential_evaluation(combined_text, prompt_form_name, example_dict=None):
    """
    Perform sequential evaluation: Make 3 separate API calls, one for each criterion.
    
    Each API call uses the EXACT SAME prompt content as simultaneous evaluation
    but explicitly asks the AI to evaluate only ONE criterion.
    """
    solution_id_match = re.search(r'Solution ID: (\d+)', combined_text)
    solution_id_for_log = solution_id_match.group(1) if solution_id_match else "N/A"

    examples_info = " (with examples)" if example_dict and any(example_dict.values()) else " (no examples)"
    tqdm.write(f"Making SEQUENTIAL evaluation for proposal ID {solution_id_for_log}{examples_info}...")

    # Get ALL criteria definitions from config
    config = PROMPT_CONTENT_CONFIG.get(prompt_form_name, {})
    all_criteria_definitions = {
        'potential_of_impact': config.get('criteria_impact_definition', BASE_CRITERIA_IMPACT_DEFINITION_CORE),
        'feasibility': config.get('criteria_feasibility_definition', BASE_CRITERIA_FEASIBILITY_DEFINITION_CORE),
        'innovative_approach': config.get('criteria_innovative_approach_definition', BASE_CRITERIA_INNOVATIVE_APPROACH_DEFINITION_CORE)
    }

    results = {}
    raw_responses = []
    criteria_order = ['potential_of_impact', 'feasibility', 'innovative_approach']

    for criterion_name in criteria_order:
        tqdm.write(f"  → Requesting evaluation of: {criterion_name}")
        result = perform_sequential_api_call_single_criterion(
            combined_text,
            criterion_name,
            prompt_form_name,
            all_criteria_definitions,
            example_dict
        )
        results[criterion_name] = result
        raw_responses.append(f"{criterion_name}: {json.dumps(result)}")

    results['raw_response_content'] = "\n\n".join(raw_responses)

    tqdm.write(f"  Completed sequential evaluation for proposal ID {solution_id_for_log}")
    return results


def evaluate_proposals_for_form(df_processed_data, form_name, example_dict=None):
    """
    Orchestrates the evaluation process for a single specified prompt form across all proposals.
    
    Args:
        df_processed_data: DataFrame with preprocessed proposal data.
        form_name: The prompt form to use for evaluation.
        example_dict: Optional dictionary with few-shot examples.
    
    Returns:
        pd.DataFrame: DataFrame with evaluation results.
    """
    output_df = df_processed_data.copy()
    eval_method = EXPERIMENT_EVALUATION_METHOD

    tqdm.write(f"\n--- Starting Evaluation for Prompt Form: '{form_name}' ---")
    tqdm.write(f"--- Evaluation Method: {eval_method.upper()} ({EVALUATION_METHODS[eval_method]}) ---")
    tqdm.write(f"--- Temperature: {EXPERIMENT_TEMPERATURE} ---\n")

    # Adjust max_workers based on evaluation method
    if eval_method == 'sequential':
        max_workers = 2
        tqdm.write(f"Note: Using max_workers={max_workers} for sequential evaluation (3 API calls per proposal)")
    else:
        max_workers = 5

    futures_list = []
    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        for index, row in tqdm(output_df.iterrows(), total=len(output_df), 
                               desc=f"Submitting tasks for {form_name}"):
            combined_text = row['Combined']

            if eval_method == 'simultaneous':
                future_evaluation = executor.submit(
                    perform_openai_api_call,
                    combined_text,
                    form_name,
                    example_dict=example_dict
                )
            else:  # sequential
                future_evaluation = executor.submit(
                    perform_sequential_evaluation,
                    combined_text,
                    form_name,
                    example_dict=example_dict
                )

            futures_list.append((index, future_evaluation, combined_text))

        results_from_api_calls = []
        for item in tqdm(futures_list, desc=f"Collecting results for {form_name}"):
            index = item[0]
            row_results = {
                'original_index': index,
                'Combined': item[2]
            }

            future_evaluation = item[1]
            try:
                unified_result = future_evaluation.result()
                row_results['feasibility'] = unified_result.get('feasibility', {})
                row_results['potential_of_impact'] = unified_result.get('potential_of_impact', {})
                row_results['innovative_approach'] = unified_result.get('innovative_approach', {})
                row_results['raw_response_content_unified'] = unified_result.get('raw_response_content')
            except Exception as exc:
                tqdm.write(f"Task for row {index} generated an exception: {exc}")
                row_results['feasibility'] = {"detailed_reasoning": f"API error: {exc}", "passing_probability": None}
                row_results['potential_of_impact'] = {"detailed_reasoning": f"API error: {exc}", "passing_probability": None}
                row_results['innovative_approach'] = {"detailed_reasoning": f"API error: {exc}", "passing_probability": None}
                row_results['raw_response_content_unified'] = f"API call failed: {exc}"

            results_from_api_calls.append(row_results)

    tqdm.write(f"API calls complete for '{form_name}'. Populating DataFrame...")

    # Initialize columns
    for col in ['feasibility_detailed_reasoning', 'feasibility_summary_rationale', 
                'feasibility_passing_probability', 'potential_of_impact_detailed_reasoning',
                'potential_of_impact_summary_rationale', 'potential_of_impact_passing_probability',
                'innovative_approach_detailed_reasoning', 'innovative_approach_summary_rationale',
                'innovative_approach_passing_probability', 'unified_raw_response_content']:
        output_df[col] = None

    for r in results_from_api_calls:
        idx = r['original_index']

        output_df.loc[idx, 'feasibility_detailed_reasoning'] = r['feasibility'].get('detailed_reasoning')
        output_df.loc[idx, 'feasibility_summary_rationale'] = r['feasibility'].get('summary_rationale')
        output_df.loc[idx, 'feasibility_passing_probability'] = r['feasibility'].get('passing_probability')

        output_df.loc[idx, 'potential_of_impact_detailed_reasoning'] = r['potential_of_impact'].get('detailed_reasoning')
        output_df.loc[idx, 'potential_of_impact_summary_rationale'] = r['potential_of_impact'].get('summary_rationale')
        output_df.loc[idx, 'potential_of_impact_passing_probability'] = r['potential_of_impact'].get('passing_probability')

        output_df.loc[idx, 'innovative_approach_detailed_reasoning'] = r['innovative_approach'].get('detailed_reasoning')
        output_df.loc[idx, 'innovative_approach_summary_rationale'] = r['innovative_approach'].get('summary_rationale')
        output_df.loc[idx, 'innovative_approach_passing_probability'] = r['innovative_approach'].get('passing_probability')

        output_df.loc[idx, 'unified_raw_response_content'] = r.get('raw_response_content_unified')

    # Create overall holistic rationale
    output_df['overall_holistic_rationale'] = output_df.apply(
        lambda row: f"Feasibility Summary: {row.get('feasibility_summary_rationale', 'N/A')}\n"
                    f"Impact Summary: {row.get('potential_of_impact_summary_rationale', 'N/A')}\n"
                    f"Innovative Approach Summary: {row.get('innovative_approach_summary_rationale', 'N/A')}",
        axis=1
    )
    output_df['overall_passing_probability'] = None

    return output_df


def _create_error_response(error_message):
    """Create a standardized error response structure."""
    return {
        "feasibility": {"detailed_reasoning": error_message, "summary_rationale": error_message, "passing_probability": None},
        "potential_of_impact": {"detailed_reasoning": error_message, "summary_rationale": error_message, "passing_probability": None},
        "innovative_approach": {"detailed_reasoning": error_message, "summary_rationale": error_message, "passing_probability": None},
        "raw_response_content": error_message
    }


def _parse_fallback_response(response_content):
    """Attempt to extract scores from malformed JSON response."""
    impact_score = None
    feasibility_score = None
    innovative_score = None

    impact_match = re.search(r'(?:Impact|potential of impact)(?:\s*(?:score|passing probability))?:\s*(\d(?:\.\d)?)', 
                            response_content, re.IGNORECASE)
    feasibility_match = re.search(r'(?:Feasibility|feasibility)(?:\s*(?:score|passing probability))?:\s*(\d(?:\.\d)?)', 
                                  response_content, re.IGNORECASE)
    innovative_match = re.search(r'(?:Innovative Approach|innovative approach)(?:\s*(?:score|passing probability))?:\s*(\d(?:\.\d)?)', 
                                 response_content, re.IGNORECASE)

    try:
        if impact_match:
            impact_score = float(impact_match.group(1))
        if feasibility_match:
            feasibility_score = float(feasibility_match.group(1))
        if innovative_match:
            innovative_score = float(innovative_match.group(1))
    except ValueError:
        pass

    return {
        "feasibility": {"detailed_reasoning": f"JSON parse error: {response_content}", 
                       "summary_rationale": f"JSON parse error", "passing_probability": feasibility_score},
        "potential_of_impact": {"detailed_reasoning": f"JSON parse error: {response_content}", 
                               "summary_rationale": f"JSON parse error", "passing_probability": impact_score},
        "innovative_approach": {"detailed_reasoning": f"JSON parse error: {response_content}", 
                               "summary_rationale": f"JSON parse error", "passing_probability": innovative_score},
        "raw_response_content": response_content
    }
