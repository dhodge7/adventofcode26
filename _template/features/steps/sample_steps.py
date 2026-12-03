from behave import given, when, then


@given('sample input "{text}"')
def step_given_input(context, text):
    context.input = text


@when("the input is processed")
def step_when_processed(context):
    context.result = context.input.strip()


@then('the result should be "{expected}"')
def step_then_result(context, expected):
    assert context.result == expected, f"Expected {expected!r}, got {context.result!r}"
