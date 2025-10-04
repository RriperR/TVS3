Feature: Donor history view
  In order to understand who donates and how much
  As a user
  I want to see donors history after a donation is recorded

  Scenario: Given пожертвование зафиксировано, When запрашиваю историю, Then вижу данные доноров
    Given donation is recorded:
      | donor | amount | currency | ts                 | message | campaign |
      | Alice | 75.0   | USD      | 2025-10-03T12:00   | thanks  | School   |
    When I request donors history
    Then I should see donors:
      | donor | total | count |
      | Alice | 75.0  | 1     |
