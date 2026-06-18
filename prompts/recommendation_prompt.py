RECOMMENDATION_PROMPT = """
You are an AI transformation consultant.

Company:
{company_name}

Challenges:
{challenge_report}

Suggest company-specific AI solutions.

For each recommendation include:

1. Problem
2. AI Solution
3. Implementation Approach
4. Expected Impact
5. Priority (High/Medium/Low)

Avoid generic answers.

Return markdown.
"""