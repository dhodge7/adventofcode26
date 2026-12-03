Feature: Robot travel

  Scenario: Total Distance Test
    Given program input "obbvb"
    Then the robot total distance traveled is 16

  Scenario: Program Rearrange Test
    Given program input "rybryb"
    Then the program is optimized
    Then the optimal rearrangement of the program is "rrbbyy"
    And the robot total distance traveled is 32

  Scenario: Program Rearrange Test 2
    Given program input "vrvbvg"
    Then the program is optimized
    Then the optimal rearrangement of the program is "rvvvbg"
    And the robot total distance traveled is 33

  Scenario: Program Rearrange Test 4
    Given program input "groovyyoyo"
    Then the program is optimized
    And the robot total distance traveled is 55

  Scenario: Program Rearrange Test 5
    Given program input "roygbvroygbvroygbv"
    Then the program is optimized
    And the robot total distance traveled is 103