import operator
import os
from typing import Annotated, TypedDict, List
from langgraph.graph import StateGraph, START, END
from langchain_google_genai import ChatGoogleGenerativeAI
from pydantic import BaseModel, Field

from app.agents.prompts_and_tools import (
    evaluate_math_expression,
    MATH_AGENT_PROMPT,
    DATA_SCIENCE_AGENT_PROMPT,
    THEORY_AGENT_PROMPT,
    REVIEWER_AGENT_PROMPT
)

# --- State Definition ---
class EvaluationState(TypedDict):
    submission_id: str
    question_type: str
    student_answer_text: str
    expected_answer_text: str
    max_marks: int
    rubric: dict
    suggested_marks: int
    confidence_score: float
    flags: List[str]
    status: str
    feedback: str

# --- LLM Schemas ---
class EvaluatorOutput(BaseModel):
    suggested_marks: int = Field(description="The number of marks awarded based on the rubric.")
    feedback: str = Field(description="Constructive feedback for the student.")
    reasoning: str = Field(description="Internal reasoning for why these marks were awarded.")

class ReviewerOutput(BaseModel):
    confidence_score: float = Field(description="A score between 0.0 and 1.0 indicating confidence in the automated grading.")
    flags: List[str] = Field(description="List of issues found, e.g., 'LOW_CONFIDENCE', 'EXCEEDS_MAX_MARKS', 'AMBIGUOUS_ANSWER'. Empty if all is good.")
    approved: bool = Field(description="True if the marks are approved, False if it needs mentor review.")

# --- LLM Setup ---
# This assumes GEMINI_API_KEY is set in the environment
# For a robust MVP, you might want to handle missing keys gracefully
def get_llm():
    return ChatGoogleGenerativeAI(model="gemini-3.8-flash", temperature=0)

# --- Nodes ---
def ocr_node(state: EvaluationState):
    # For now, we mock Document AI extraction. 
    # In production, this would call google.cloud.documentai
    print(f"Running OCR for submission {state['submission_id']}")
    # Simulate finding the answer in the document
    if not state.get("student_answer_text"):
        state["student_answer_text"] = "Simulated extracted student text based on OCR."
    return {"student_answer_text": state["student_answer_text"], "status": "OCR_COMPLETE"}

def router_node(state: EvaluationState):
    print(f"Routing question of type {state['question_type']}")
    return state

def math_evaluator_node(state: EvaluationState):
    print("Evaluating Math")
    # Deterministic check first
    is_exact_match = evaluate_math_expression(state["expected_answer_text"], state["student_answer_text"])
    
    # LLM evaluation for partial credit or reasoning validation
    llm = get_llm().with_structured_output(EvaluatorOutput)
    
    prompt = f"""{MATH_AGENT_PROMPT}
    
    Max Marks: {state['max_marks']}
    Expected Answer: {state['expected_answer_text']}
    Student Answer: {state['student_answer_text']}
    Rubric: {state['rubric']}
    Deterministic Exact Match: {is_exact_match}
    """
    
    try:
        result = llm.invoke(prompt)
        return {"suggested_marks": result.suggested_marks, "feedback": result.feedback, "status": "EVALUATED"}
    except Exception as e:
        print(f"LLM Error: {e}")
        return {"suggested_marks": 0, "feedback": "Evaluation failed due to LLM error.", "status": "FAILED"}

def ds_evaluator_node(state: EvaluationState):
    print("Evaluating Data Science")
    llm = get_llm().with_structured_output(EvaluatorOutput)
    prompt = f"""{DATA_SCIENCE_AGENT_PROMPT}
    
    Max Marks: {state['max_marks']}
    Expected Answer: {state['expected_answer_text']}
    Student Answer (Code/Notebook Snippet): {state['student_answer_text']}
    Rubric: {state['rubric']}
    """
    try:
        result = llm.invoke(prompt)
        return {"suggested_marks": result.suggested_marks, "feedback": result.feedback, "status": "EVALUATED"}
    except Exception as e:
        return {"suggested_marks": 0, "feedback": "Evaluation failed due to LLM error.", "status": "FAILED"}

def theory_evaluator_node(state: EvaluationState):
    print("Evaluating Theory")
    llm = get_llm().with_structured_output(EvaluatorOutput)
    prompt = f"""{THEORY_AGENT_PROMPT}
    
    Max Marks: {state['max_marks']}
    Expected Answer Context: {state['expected_answer_text']}
    Student Answer: {state['student_answer_text']}
    Rubric: {state['rubric']}
    """
    try:
        result = llm.invoke(prompt)
        return {"suggested_marks": result.suggested_marks, "feedback": result.feedback, "status": "EVALUATED"}
    except Exception as e:
        return {"suggested_marks": 0, "feedback": "Evaluation failed due to LLM error.", "status": "FAILED"}

def reviewer_node(state: EvaluationState):
    print("Reviewing Evaluation")
    llm = get_llm().with_structured_output(ReviewerOutput)
    
    prompt = f"""{REVIEWER_AGENT_PROMPT}
    
    Max Marks: {state['max_marks']}
    Suggested Marks: {state['suggested_marks']}
    Student Answer: {state['student_answer_text']}
    Evaluator Feedback: {state['feedback']}
    """
    
    try:
        result = llm.invoke(prompt)
        
        status = "APPROVED" if result.approved else "NEEDS_REVIEW"
        if state['suggested_marks'] > state['max_marks']:
            result.flags.append("EXCEEDS_MAX_MARKS")
            status = "NEEDS_REVIEW"
            
        return {"confidence_score": result.confidence_score, "flags": result.flags, "status": status}
    except Exception as e:
        return {"confidence_score": 0.0, "flags": ["LLM_REVIEW_ERROR"], "status": "NEEDS_REVIEW"}


# --- Graph Construction ---
workflow = StateGraph(EvaluationState)

workflow.add_node("ocr", ocr_node)
workflow.add_node("router", router_node)
workflow.add_node("math_evaluator", math_evaluator_node)
workflow.add_node("ds_evaluator", ds_evaluator_node)
workflow.add_node("theory_evaluator", theory_evaluator_node)
workflow.add_node("reviewer", reviewer_node)

workflow.add_edge(START, "ocr")
workflow.add_edge("ocr", "router")

# Conditional Routing
def route_question(state: EvaluationState) -> str:
    if state["question_type"] == "MATH":
        return "math_evaluator"
    elif state["question_type"] == "DATA_SCIENCE":
        return "ds_evaluator"
    else:
        return "theory_evaluator"

workflow.add_conditional_edges(
    "router",
    route_question,
    {
        "math_evaluator": "math_evaluator",
        "ds_evaluator": "ds_evaluator",
        "theory_evaluator": "theory_evaluator"
    }
)

workflow.add_edge("math_evaluator", "reviewer")
workflow.add_edge("ds_evaluator", "reviewer")
workflow.add_edge("theory_evaluator", "reviewer")

workflow.add_edge("reviewer", END)

# Compile graph
evaluation_app = workflow.compile()
