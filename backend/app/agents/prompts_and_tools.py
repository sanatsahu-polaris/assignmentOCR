import sympy
from pydantic import BaseModel, Field

class MathEvaluationResult(BaseModel):
    is_correct: bool = Field(description="Whether the final answer is correct")
    reasoning: str = Field(description="Step by step reasoning for the evaluation")
    suggested_marks: int = Field(description="Marks suggested by the evaluator")
    max_marks: int = Field(description="Maximum marks for the question")
    
def evaluate_math_expression(expected_expr: str, student_expr: str) -> bool:
    """
    Deterministically compare two mathematical expressions using sympy.
    """
    try:
        expected = sympy.sympify(expected_expr)
        student = sympy.sympify(student_expr)
        return bool(sympy.simplify(expected - student) == 0)
    except Exception as e:
        return False

# Prompts
MATH_AGENT_PROMPT = """You are an expert Mathematics Evaluator Agent.
Your task is to evaluate a student's answer against a rubric and an expected answer.
You have access to a deterministic math validation tool. Use it to check if the final answer matches.
Then, evaluate the step-by-step reasoning if partial credit is applicable.
Do not award more than the maximum marks.
"""

DATA_SCIENCE_AGENT_PROMPT = """You are an expert Data Science Evaluator Agent.
Your task is to evaluate a student's data science notebook or code snippet.
Check the methodology, model choices, and code correctness based on the rubric.
"""

THEORY_AGENT_PROMPT = """You are an expert Subjective Evaluator Agent.
Your task is to evaluate a student's written response against a rubric.
Assign marks based strictly on the provided rubric criteria. Do not invent missing information.
"""

REVIEWER_AGENT_PROMPT = """You are a strict Reviewer Agent.
Your task is to review the evaluation provided by the Evaluator Agents.
Ensure the suggested marks do not exceed max marks.
Calculate a confidence score based on the clarity of the answer and the evaluator's reasoning.
If confidence is low or there's ambiguity, flag it for human review.
"""
