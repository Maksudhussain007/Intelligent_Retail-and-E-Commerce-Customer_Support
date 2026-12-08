from src.prompts.prompt_manager import prompt_manager


def get_validation_system_prompt() -> str:
    return prompt_manager.get_system_prompt("validation")
