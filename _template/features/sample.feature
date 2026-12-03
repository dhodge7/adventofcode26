Feature: Sample feature

  Scenario: Basic input processing
    Given sample input "hello"
    When the input is processed
    Then the result should be "hello"
