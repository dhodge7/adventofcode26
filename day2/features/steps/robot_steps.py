from pathlib import Path
import sys

from behave import given, then

PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(PROJECT_ROOT / "src"))

from main import calculate_distance, optimize_program

@given(u'program input "{input}"')
def input_step(context, input):
    context.input = input

@then(u'the robot total distance traveled is {distance:d}')
def distance_assert(context, distance):
    result = calculate_distance(context.input)
    assert result == distance, f"Expected {distance}, but got {result}"

@then(u'the program is optimized')
def optimized_step(context):
    context.input = optimize_program(context.input)

@then(u'the optimal rearrangement of the program is "{optimal_program}"')
def optimal_rearrangement_assert(context, optimal_program):
    assert context.input == optimal_program, f"Expected {optimal_program}, but got {context.input}"