from utils.enum import Colors


def snake_to_tile_case(snake_string: str) -> str:
    return snake_string.replace("_", " ").replace(".py", "").title()


def single_example_error_message(example_input: str, example_result: int, computed_result: int) -> str:
    return (
        f"    {Colors.ORANGE}- '{example_input}':"
        + f"{Colors.BRIGHT_RED} expected {Colors.RED}'{example_result}'"
        + f"{Colors.BRIGHT_RED} but result is {Colors.RED}'{computed_result}'{Colors.RESET}"
    )


def errors_report(nb_fail: int, nb_examples: int) -> str:
    return f"  {Colors.BRIGHT_RED}↪ Error in logic: {Colors.RED}{nb_fail}/{nb_examples} examples KO:{Colors.RESET}"


def success_report(nb_examples: int) -> str:
    return f"  {Colors.GREEN}↪ {nb_examples} examples passed successfully.{Colors.RESET}"
