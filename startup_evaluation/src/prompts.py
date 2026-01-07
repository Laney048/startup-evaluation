"""
Prompt templates and configurations for Startup Proposal Evaluation.
"""

# --- Universal Scoring Scale ---
SCORING_SCALE_TEXT = """
Passing Probability Scale (use these exact values or scores between them):
- 1: Strongly Disagree - The submission clearly fails on this dimension.
- 2: Somewhat Disagree - Significant weaknesses outweigh strengths.
- 3: Neither Agree nor Disagree - Mixed evidence; meets only minimum expectations.
- 4: Somewhat Agree - Strong overall, with minor limitations.
- 5: Strongly Agree - Excellent across this dimension with negligible gaps.

Important:
• Use these exact values.
• Most good—but not exceptional—answers will earn 3 ("Neither Agree nor Disagree").
• Reserve 5 for *clear* excellence with no substantial weaknesses.
• Use half-steps sparingly (e.g., 4 = "Somewhat Agree") when the solution
  almost—but not fully—reaches the next level.
• Give low scores to solutions that could be significantly improved
• If information needed to assess a point is absent, assume it is weak and
  score downward.
• A solution that fails to provide detailed and comprehensive answers to all required elements and demonstrates aspirational rather than evidence-based claims should receive low scores.
• When unsure, err on the side of the lower score.
• If any substantial part of the application is not in English, it should be immediately given low scores.
"""

# --- JSON Output Formats ---
JSON_OUTPUT_FORMAT_PROMPT_SNIPPET = """
Your response MUST be in a single JSON object. Do not include any text, explanation, or markdown before or after the JSON. The JSON should have the following top-level keys: "potential_of_impact", "feasibility", and "innovative_approach".

Here is the expected JSON structure with definitions for each criterion:
{{
  "potential_of_impact": {{
    "detailed_reasoning": "Your highly detailed step-by-step reasoning and assessment for Potential for Impact. Evaluate thoroughly.",
    "summary_rationale": "Summary reasoning in less than 200 words. Be helpful, clear, and highly informative. Provide specific supported evidence from the solution that an external reviewer could check to verify your assessment. Describe both sides if an equal case can be made for both pass or fail.",
    "passing_probability": "Integer between 1-5 using the passing probability scale"
  }},
  "feasibility": {{
    "detailed_reasoning": "Your highly detailed step-by-step reasoning and assessment for Feasibility. Evaluate thoroughly.",
    "summary_rationale": "Summary reasoning in less than 200 words. Be helpful, clear, and extremely informative. Provide specific supported evidence from the solution that an external reviewer could check to verify your assessment. Describe both sides if an equal case can be made for both pass or fail.",
    "passing_probability": "Integer between 1-5 using the passing probability scale"
  }},
  "innovative_approach": {{
    "detailed_reasoning": "Your highly detailed step-by-step reasoning and assessment for Innovative Approach. Evaluate thoroughly.",
    "summary_rationale": "Summary reasoning in less than 200 words. Be helpful, clear, and highly informative. Provide specific supported evidence from the solution that an external reviewer could check to verify your assessment. Describe both sides if an equal case can be made for both pass or fail.",
    "passing_probability": "Integer between 1-5 representing the overall score for Innovative Approach, averaging any relevant sub-scores if applicable."
  }}
}}
"""

JSON_OUTPUT_FORMAT_SEQUENTIAL_SINGLE = """
Your response MUST be in a single JSON object for the ONE criterion being evaluated.

CRITICAL INSTRUCTIONS:
- You have been shown all three criteria for context
- You must evaluate and score ONLY the ONE criterion specified above
- Do NOT provide scores, reasoning, or rationale for the other two criteria
- Do NOT include the other criteria names in your JSON response
- Your JSON should contain ONLY the evaluation for the requested criterion

Do not include any text, explanation, or markdown before or after the JSON.

Here is the expected JSON structure:
{{
  "detailed_reasoning": "Your highly detailed step-by-step reasoning and assessment for THIS SPECIFIC criterion only. Evaluate thoroughly but focus only on the requested criterion.",
  "summary_rationale": "Summary reasoning in less than 200 words for this criterion only. Be helpful, clear, and highly informative. Provide specific supported evidence from the solution.",
  "passing_probability": "Integer between 1-5 using the passing probability scale for this criterion only"
}}

Remember: Evaluate ONLY the one criterion specified. Ignore the others.
"""

# --- Base System Message Components ---
BASE_SYSTEM_MESSAGE_CORE = """
You are a finalist selection evaluator for MIT Solve 2025 Global Health Challenge.
Your role is to assess each solution against the three official judging criteria described below.
Assess each aspect according to the criterion specified.

You will receive:
- the instructions,
- the challenge description,
- the criterion to evaluate,
- one solution example that gets high scores,
- one solution example that gets low scores,
- the solution that you are going to evaluate,
- the required format of your answer output.

Your primary responsibility is to identify the best solutions for the finalists.
"""

HARSH_SYSTEM_MESSAGE_PART = """
Many solutions (>50%) should get low scores. Your default assumption should be that a solution will not get high scores unless it clearly demonstrates excellence.

CRITICAL INSTRUCTION: You must evaluate each criterion INDEPENDENTLY, STRICTLY, CRITICALLY,FAIRLY, and be DEMANDING in your assessments.
"""

# --- Base Instruction ---
BASE_INSTRUCTION_CORE = """
Your task:
Overall, you are evaluating solutions to a highly competitive global challenge. Most solutions will have significant weaknesses. Only truly exceptional solutions that thoroughly meet all criteria should be selected. When unsure, err on the side of the lower score.

1. Carefully read the criterion and understand what it's asking for.
2. Analyze the proposed solution in light of this criterion.
3. Determine whether the proposed solution meets the criterion based on its own merits.
4. Provide your evaluation, explaining your reasoning step-by-step clearly. You will identify strengths and critically list all the ways in which the solution can be improved with regards to the criterion, including weaknesses, limitations, gaps, or risks. Avoid generic praise.
Each application must meet all the elements of the established criterion. A solution needs to provide detailed and comprehensive answers to all required elements and demonstrates evidence-based claims.
The application must be entirely in English — this is a strict requirement. The only exception is for cities and locations or potentially relevant information that is not in English. Use your best judgment.
5. Provide a grade between 1-5 using the grading scale that will be provided.

IMPORTANT EVALUATION INSTRUCTIONS:
1. Assess each criterion completely separately from the others
2. Do not let strengths in one criterion influence your evaluation of other criteria
"""

# --- Challenge Description ---
BASE_CHALLENGE_DESCRIPTION = """
Challenge Description: Every person deserves to experience good health and well-being. While there has been some progress towards these goals over the last two decades, much of that progress has now slowed or reversed. Currently, half the world lacks access to comprehensive health services. Two billion people face financial hardship due to out-of-pocket healthcare costs. Inequalities are increasing worldwide, particularly in low- and middle-income countries.

Technology and innovation have an important role to play in improving health and well-being for all. New technologies can improve health outcomes and access when deployed effectively. Innovation provides the business models, decreased costs, and community-focused design necessary for lasting change and efficient scale. These changes can appear across healthcare systems and affect many areas of care including primary care, mental health, or infectious diseases.

MIT Solve seeks exceptional solutions that leverage technology to increase access to good health and healthcare with a particular interest for 2025 in solutions that address one or more of the following or more generally relate to health equity:
- Ensure health-related data is collected ethically and effectively and that AI and other insights are accurate, targeted, and actionable in the real world.
- Increase capacity and resilience of health systems, including workforce, supply chains, and other infrastructure.
- Increase access to and quality of health services for all communities.
"""

# --- Criteria Definitions ---
BASE_CRITERIA_IMPACT_DEFINITION_CORE = """
Criterion to assess: Potential for Impact

The planned solution implementation has the potential to impact the intended population.

Consider whether the solution has the potential to impact the intended population. Is the description of how the team expects the solution to impact the problem (the theory of change) logical? Has the team tested the assumptions underlying it? Is there evidence from other contexts that strongly suggests that the solution, in its proposed form, can have the intended impact?

Some solution teams that have fully launched their solution may provide evidence from an evaluation of their solution. In these cases, the potential for impact is likely to be high, but note that solutions that haven't yet been launched or evaluated may also score highly on this criterion.
"""

BASE_CRITERIA_FEASIBILITY_DEFINITION_CORE = """
Criterion to assess: Feasibility

The team has a realistic, practical plan for implementing the solution, and it is feasible in the given context.

Consider whether it is feasible to implement the solution in the given context. Does the team have a realistic, practical plan for implementation that takes into account the political, economic, geographic, and cultural realities in the context? Assuming the necessary funding is acquired, do the necessary conditions exist for the team to carry out their plan? Since many solutions are early-stage, we know that plans will change, so consider whether the team has what it takes - in terms of grit, determination, and expertise - to succeed. This criterion is not about whether the team can attract the funding they need to scale, but rather about the practicalities of implementing the solution.
"""

BASE_CRITERIA_INNOVATIVE_APPROACH_DEFINITION_CORE = """
Criterion to assess: Innovative Approach

The solution includes a new technology, a new application of technology, a new business model, or a new process for solving the Challenge.

Consider whether the team is proposing a new or significantly improved approach to address the Challenge. Is the solution leveraging a new technology, a new application of an existing technology, or a new business model or process? If it leverages an existing technology or business model, does it involve novel context-specific modifications or methods? Is it sufficiently different from what competitors in the market are offering? Does the team convincingly explain how the solution could change the market or enable broader positive impacts from others in this space?

Even if a technology already exists in one environment (e.g. urban areas), we consider the expansion and appropriate adaptation of an existing technology in a new environment (e.g. rural areas) to be innovative.
"""

# --- Rubric Parts ---
RUBRIC_CRITERIA_PART_IMPACT = """
A solution should score lower on Potential for Impact if the theory of how it could change lives does not make logical sense, or if there is existing evidence that it will not work.

A solution should score higher on Potential for Impact if the theory of how it could change the lives of the intended population makes sense and the applicant provides evidence that it is likely to have the intended impact (either from evaluations of the solution itself or from an existing body of evidence about similar interventions).
"""

RUBRIC_CRITERIA_PART_FEASIBILITY = """
A solution should score lower on Feasibility if the team does not have a realistic plan for implementation, or if the plan is unlikely to succeed (even if funding is acquired).

A solution should score higher on Feasibility if the team has a realistic plan for implementation that accounts for the political, economic, geographic, and cultural context, and the team has the necessary skills to implement that plan.
"""

RUBRIC_CRITERIA_PART_INNOVATIVE_APPROACH = """
A solution should score lower on Innovative Approach if it is an implementation of an existing approach without any context-specific modifications.

A solution should score higher on Innovative Approach if it is a truly novel approach, or a novel, context-appropriate application of an existing approach
"""

# --- Focus Suffixes ---
BASE_CRITERIA_FOCUS_SUFFIX_IMPACT = """
Focus on these aspects of the solution in your evaluation:
- What specific problem are you solving?
- What is your solution?
- Who does your solution serve, and in what ways will the solution impact their lives? OR Which Indigenous community(s) does your solution benefit? In what ways will your solution benefit this community?
- Describe in simple terms how and why you expect your solution to have an impact on the problem.
"""

BASE_CRITERIA_FOCUS_SUFFIX_FEASIBILITY = """
Focus on these aspects of the solution in your evaluation:
- What type of organization is your solution team?
- How are you and your team well-positioned to deliver this solution?
- What are your impact goals for your solution and how are you measuring your progress towards them?
- In which countries do you currently operate? OR In which parts of the US and/or Canada do you currently operate?
- Which, if any, additional countries will you be operating in within the next year? OR Which, if any, additional parts of the US or Canada will you be operating in within the next year?
- What is your business model?
"""

BASE_CRITERIA_FOCUS_SUFFIX_INNOVATIVE_APPROACH = """
Focus on these aspects of the solution in your evaluation:
- Which of the following categories best describes your solution?
- What makes your solution innovative?
- Describe the core technology that powers your solution.
"""

# --- Prompt Content Configuration ---
PROMPT_CONTENT_CONFIG = {
    "default": {
        "system_message": BASE_SYSTEM_MESSAGE_CORE + HARSH_SYSTEM_MESSAGE_PART,
        "instruction": BASE_INSTRUCTION_CORE,
        "challenge_description": BASE_CHALLENGE_DESCRIPTION,
        "criteria_impact_definition": BASE_CRITERIA_IMPACT_DEFINITION_CORE + RUBRIC_CRITERIA_PART_IMPACT + BASE_CRITERIA_FOCUS_SUFFIX_IMPACT,
        "criteria_feasibility_definition": BASE_CRITERIA_FEASIBILITY_DEFINITION_CORE + RUBRIC_CRITERIA_PART_FEASIBILITY + BASE_CRITERIA_FOCUS_SUFFIX_FEASIBILITY,
        "criteria_innovative_approach_definition": BASE_CRITERIA_INNOVATIVE_APPROACH_DEFINITION_CORE + RUBRIC_CRITERIA_PART_INNOVATIVE_APPROACH + BASE_CRITERIA_FOCUS_SUFFIX_INNOVATIVE_APPROACH,
        "use_dynamic_few_shot_examples": True
    },
    "no_harsh": {
        "system_message": BASE_SYSTEM_MESSAGE_CORE,
        "instruction": BASE_INSTRUCTION_CORE,
        "challenge_description": BASE_CHALLENGE_DESCRIPTION,
        "criteria_impact_definition": BASE_CRITERIA_IMPACT_DEFINITION_CORE + RUBRIC_CRITERIA_PART_IMPACT + BASE_CRITERIA_FOCUS_SUFFIX_IMPACT,
        "criteria_feasibility_definition": BASE_CRITERIA_FEASIBILITY_DEFINITION_CORE + RUBRIC_CRITERIA_PART_FEASIBILITY + BASE_CRITERIA_FOCUS_SUFFIX_FEASIBILITY,
        "criteria_innovative_approach_definition": BASE_CRITERIA_INNOVATIVE_APPROACH_DEFINITION_CORE + RUBRIC_CRITERIA_PART_INNOVATIVE_APPROACH + BASE_CRITERIA_FOCUS_SUFFIX_INNOVATIVE_APPROACH,
        "use_dynamic_few_shot_examples": True
    },
    "no_rubric": {
        "system_message": BASE_SYSTEM_MESSAGE_CORE + HARSH_SYSTEM_MESSAGE_PART,
        "instruction": BASE_INSTRUCTION_CORE,
        "challenge_description": BASE_CHALLENGE_DESCRIPTION,
        "criteria_impact_definition": BASE_CRITERIA_IMPACT_DEFINITION_CORE + BASE_CRITERIA_FOCUS_SUFFIX_IMPACT,
        "criteria_feasibility_definition": BASE_CRITERIA_FEASIBILITY_DEFINITION_CORE + BASE_CRITERIA_FOCUS_SUFFIX_FEASIBILITY,
        "criteria_innovative_approach_definition": BASE_CRITERIA_INNOVATIVE_APPROACH_DEFINITION_CORE + BASE_CRITERIA_FOCUS_SUFFIX_INNOVATIVE_APPROACH,
        "use_dynamic_few_shot_examples": True
    },
    "no_examples": {
        "system_message": BASE_SYSTEM_MESSAGE_CORE + HARSH_SYSTEM_MESSAGE_PART,
        "instruction": BASE_INSTRUCTION_CORE,
        "challenge_description": BASE_CHALLENGE_DESCRIPTION,
        "criteria_impact_definition": BASE_CRITERIA_IMPACT_DEFINITION_CORE + RUBRIC_CRITERIA_PART_IMPACT + BASE_CRITERIA_FOCUS_SUFFIX_IMPACT,
        "criteria_feasibility_definition": BASE_CRITERIA_FEASIBILITY_DEFINITION_CORE + RUBRIC_CRITERIA_PART_FEASIBILITY + BASE_CRITERIA_FOCUS_SUFFIX_FEASIBILITY,
        "criteria_innovative_approach_definition": BASE_CRITERIA_INNOVATIVE_APPROACH_DEFINITION_CORE + RUBRIC_CRITERIA_PART_INNOVATIVE_APPROACH + BASE_CRITERIA_FOCUS_SUFFIX_INNOVATIVE_APPROACH,
        "use_dynamic_few_shot_examples": False
    },
    "without_everything": {
        "system_message": BASE_SYSTEM_MESSAGE_CORE,
        "instruction": BASE_INSTRUCTION_CORE,
        "challenge_description": BASE_CHALLENGE_DESCRIPTION,
        "criteria_impact_definition": BASE_CRITERIA_IMPACT_DEFINITION_CORE + BASE_CRITERIA_FOCUS_SUFFIX_IMPACT,
        "criteria_feasibility_definition": BASE_CRITERIA_FEASIBILITY_DEFINITION_CORE + BASE_CRITERIA_FOCUS_SUFFIX_FEASIBILITY,
        "criteria_innovative_approach_definition": BASE_CRITERIA_INNOVATIVE_APPROACH_DEFINITION_CORE + BASE_CRITERIA_FOCUS_SUFFIX_INNOVATIVE_APPROACH,
        "use_dynamic_few_shot_examples": False
    }
}


def get_prompts_for_form(prompt_form_name, example_dict=None):
    """
    Retrieves and constructs system and user prompts based on the specified prompt form.
    
    Args:
        prompt_form_name: The name of the prompt form.
        example_dict: Dictionary containing example solution texts keyed by type.
    
    Returns:
        tuple: (system_prompt_content, user_prompt_template_content, response_is_json_expected)
    """
    config = PROMPT_CONTENT_CONFIG.get(prompt_form_name)
    if not config:
        raise ValueError(f"Prompt form '{prompt_form_name}' not found in PROMPT_CONTENT_CONFIG.")

    system_msg = config["system_message"]
    instruction_txt = config["instruction"]
    challenge_desc = config["challenge_description"]
    use_dynamic_examples = config["use_dynamic_few_shot_examples"]

    COMMON_USER_PROMPT_ALL_CRITERIA_TEMPLATE = """
Evaluate the following startup proposal against all three criteria (Potential for Impact, Feasibility, and Innovative Approach).
Provide your comprehensive evaluation in the specified JSON format.

Startup Proposal:
{combined_proposal_text}

---
{criteria_impact_def}
---
{criteria_feasibility_def}
---
{criteria_innovative_approach_def}
"""

    # Constructing System Prompt
    system_prompt_content = f"""
{system_msg}
{instruction_txt}
{SCORING_SCALE_TEXT}
{challenge_desc}
"""

    # Dynamically add few-shot examples if required and provided
    if use_dynamic_examples and example_dict and any(example_dict.values()):
        examples_section = "\n--- Examples for Reference ---\nIMPORTANT: The following examples are for reference only. Do not directly compare the proposed solution to these examples. Instead, use them to understand the criteria and how they should be applied.\n\n"

        if 'high_scores' in example_dict and example_dict['high_scores']:
            for sol_id, sol_text in example_dict['high_scores']:
                examples_section += f"Example of high-scoring solution (ID: {sol_id}) - typically scores 5 across criteria: \n{sol_text}\n\n"

        if 'medium_scores' in example_dict and example_dict['medium_scores']:
            for sol_id, sol_text in example_dict['medium_scores']:
                examples_section += f"Example of medium-scoring solution (ID: {sol_id}) - typically scores 3 across criteria: \n{sol_text}\n\n"

        if 'low_scores' in example_dict and example_dict['low_scores']:
            for sol_id, sol_text in example_dict['low_scores']:
                examples_section += f"Example of low-scoring solution overall (ID: {sol_id}) - typically scores 2 across multiple criteria: \n{sol_text}\n\n"

        criterion_keys_in_examples = {
            "potential_of_impact": "criteria1_low_score",
            "feasibility": "criteria2_low_score",
            "innovative_approach": "criteria3_low_score"
        }
        for criterion_name, example_key in criterion_keys_in_examples.items():
            if example_key in example_dict and example_dict[example_key]:
                for sol_id, sol_text in example_dict[example_key]:
                    examples_section += f"Example with low score on {criterion_name} (ID: {sol_id}) - typically scores 1-2 on this criterion: \n{sol_text}\n\n"

        examples_reminder = """REMINDER: The above examples are provided to clarify the extreme ends of the 5-point scoring scale and illustrate the type of proposals that receive very high or very low scores. Specifically:
- Solutions marked as 'high_scores' are genuinely excellent proposals that meet all criteria exceptionally well. These proposals should serve as the benchmark for a score of 5.
- Solutions marked as 'low_scores' or 'criteria_low_score' are genuinely weak proposals with significant, demonstrable flaws on a specific criterion or across the board. These proposals should serve as the benchmark for scores of 1 or 2.
Your evaluation must be based solely on the merits of the proposed solution you are currently assessing. Do not assign high scores unless the solution is truly outstanding and clearly meets the high-scoring criteria demonstrated by the examples. Conversely, you MUST be prepared to assign low scores (1s and 2s) if the solution is weak, as illustrated in the examples.
You must use the full 1-5 scoring scale: 1 (Strongly Disagree), 2 (Somewhat Disagree), 3 (Neither Agree nor Disagree), 4 (Somewhat Agree), 5 (Strongly Agree). Evaluate each criterion independently and assign scores based on the solution's actual merits. Do not be generous with your scoring.
"""
        system_prompt_content += examples_section + examples_reminder

    # Add JSON output snippet
    system_prompt_content += JSON_OUTPUT_FORMAT_PROMPT_SNIPPET

    # Add form-specific final instruction
    if prompt_form_name == "default":
        system_prompt_content += "Remember the IMPORTANT EVALUATION INSTRUCTIONS. Be critical, rigorous, and demanding in your assessments.\n"
    elif prompt_form_name == "no_harsh":
        system_prompt_content += "Remember the IMPORTANT EVALUATION INSTRUCTIONS. (Note: This version is less harsh in its tone compared to 'default' in some aspects, but still rigorous.)\n"
    elif prompt_form_name == "no_rubric":
        system_prompt_content += "You are an evaluator for startup proposals. Provide your assessment for all three criteria in the specified JSON format.\n"
    elif prompt_form_name == "no_examples":
        system_prompt_content += "You are an evaluator for startup proposals. Focus solely on the provided instructions and challenge description. Do not generate examples.\nProvide your assessment in the specified JSON format.\n"
    elif prompt_form_name == "without_everything":
        system_prompt_content += "Provide your assessment in the specified JSON format."

    # Constructing User Prompt
    user_prompt_template_content = COMMON_USER_PROMPT_ALL_CRITERIA_TEMPLATE.format(
        combined_proposal_text="{combined_proposal_text}",
        criteria_impact_def=config["criteria_impact_definition"],
        criteria_feasibility_def=config["criteria_feasibility_definition"],
        criteria_innovative_approach_def=config["criteria_innovative_approach_definition"]
    )

    return system_prompt_content, user_prompt_template_content, True


def build_single_criterion_prompt(criterion_name, combined_text, prompt_form_name, all_criteria_definitions, example_dict=None):
    """
    Build a prompt for evaluating a SINGLE criterion independently.
    Uses the EXACT SAME prompt as simultaneous evaluation but explicitly instructs
    the AI to evaluate ONLY ONE specific criterion.
    """
    config = PROMPT_CONTENT_CONFIG.get(prompt_form_name)
    if not config:
        raise ValueError(f"Prompt form '{prompt_form_name}' not found in PROMPT_CONTENT_CONFIG.")

    system_msg = config["system_message"]
    instruction_txt = config["instruction"]
    challenge_desc = config["challenge_description"]
    use_dynamic_examples = config["use_dynamic_few_shot_examples"]

    SINGLE_CRITERION_USER_PROMPT_TEMPLATE = """
Evaluate the following startup proposal against all three criteria (Potential for Impact, Feasibility, and Innovative Approach).
Provide your comprehensive evaluation in the specified JSON format.

Startup Proposal:
{combined_proposal_text}

---
{criteria_impact_def}
---
{criteria_feasibility_def}
---
{criteria_innovative_approach_def}
"""

    # Constructing System Message
    system_message = f"""
{system_msg}
{instruction_txt}
{SCORING_SCALE_TEXT}
{challenge_desc}
"""

    # Dynamically add few-shot examples
    if use_dynamic_examples and example_dict and any(example_dict.values()):
        examples_section = "\n--- Examples for Reference ---\nIMPORTANT: The following examples are for reference only. Do not directly compare the proposed solution to these examples. Instead, use them to understand the criteria and how they should be applied.\n\n"

        if 'high_scores' in example_dict and example_dict['high_scores']:
            for sol_id, sol_text in example_dict['high_scores']:
                examples_section += f"Example of high-scoring solution (ID: {sol_id}) - typically scores 5 across criteria: \n{sol_text}\n\n"

        if 'medium_scores' in example_dict and example_dict['medium_scores']:
            for sol_id, sol_text in example_dict['medium_scores']:
                examples_section += f"Example of medium-scoring solution (ID: {sol_id}) - typically scores 3 across criteria: \n{sol_text}\n\n"

        if 'low_scores' in example_dict and example_dict['low_scores']:
            for sol_id, sol_text in example_dict['low_scores']:
                examples_section += f"Example of low-scoring solution overall (ID: {sol_id}) - typically scores 2 across multiple criteria: \n{sol_text}\n\n"

        criterion_keys_in_examples = {
            "potential_of_impact": "criteria1_low_score",
            "feasibility": "criteria2_low_score",
            "innovative_approach": "criteria3_low_score"
        }
        for crit_name, example_key in criterion_keys_in_examples.items():
            if example_key in example_dict and example_dict[example_key]:
                for sol_id, sol_text in example_dict[example_key]:
                    examples_section += f"Example with low score on {crit_name} (ID: {sol_id}) - typically scores 1-2 on this criterion: \n{sol_text}\n\n"

        examples_reminder = """REMINDER: The above examples are provided to clarify the extreme ends of the 5-point scoring scale and illustrate the type of proposals that receive very high or very low scores.
Your evaluation must be based solely on the merits of the proposed solution you are currently assessing.
You must use the full 1-5 scoring scale. Evaluate each criterion independently and assign scores based on the solution's actual merits.
"""
        system_message += examples_section + examples_reminder

    # Add CRITICAL INSTRUCTION for sequential evaluation
    system_message += f"\n\n### CRITICAL INSTRUCTION FOR THIS EVALUATION ###"
    system_message += f"\nYou will see ALL THREE criteria below, but you must evaluate ONLY: {criterion_name.upper().replace('_', ' ')}"
    system_message += f"\nIgnore the other two criteria completely. Do not score them. Do not mention them."
    system_message += f"\nFocus exclusively on {criterion_name.upper().replace('_', ' ')}, but be aware of the full context.\n"

    # Add JSON output snippet for single criterion
    system_message += JSON_OUTPUT_FORMAT_SEQUENTIAL_SINGLE

    # Add form-specific final instruction
    if prompt_form_name == "default":
        system_message += "Remember the IMPORTANT EVALUATION INSTRUCTIONS. Be critical, rigorous, and demanding in your assessments.\n"
    elif prompt_form_name == "no_harsh":
        system_message += "Remember the IMPORTANT EVALUATION INSTRUCTIONS. (Note: This version is less harsh in its tone compared to 'default' in some aspects, but still rigorous.)\n"
    elif prompt_form_name == "no_rubric":
        system_message += "You are an evaluator for startup proposals. Provide your assessment in the specified JSON format.\n"
    elif prompt_form_name == "no_examples":
        system_message += "You are an evaluator for startup proposals. Focus solely on the provided instructions and challenge description. Do not generate examples.\nProvide your assessment in the specified JSON format.\n"
    elif prompt_form_name == "without_everything":
        system_message += "Provide your assessment in the specified JSON format."

    # Constructing User Message
    user_message = SINGLE_CRITERION_USER_PROMPT_TEMPLATE.format(
        combined_proposal_text=combined_text,
        criteria_impact_def=all_criteria_definitions['potential_of_impact'],
        criteria_feasibility_def=all_criteria_definitions['feasibility'],
        criteria_innovative_approach_def=all_criteria_definitions['innovative_approach']
    )

    # Add emphasis on which ONE to evaluate
    user_message += f"\n### YOUR TASK: EVALUATE ONLY {criterion_name.upper().replace('_', ' ')} ###\n\n"
    user_message += f"While you have seen all three criteria above for context, you must ONLY evaluate and provide a score for:\n"
    user_message += f"**{criterion_name.upper().replace('_', ' ')}**\n\n"
    user_message += "Do NOT provide scores or detailed reasoning for the other two criteria.\n\n"

    return system_message, user_message
