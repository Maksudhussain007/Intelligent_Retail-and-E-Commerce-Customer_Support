"""Central input/output guardrail orchestration."""
from src.guardrails.input_guardrails import inspect_input
from src.guardrails.output_guardrails import validate_output

def check_input(text:str)->dict:return inspect_input(text)
def check_output(text:str)->dict:return validate_output(text)
