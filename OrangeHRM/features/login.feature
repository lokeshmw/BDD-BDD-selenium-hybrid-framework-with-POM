Feature: Login Functionality
  To verify that users can log in and recover their passwords successfully.

  Scenario Outline: Successful login with valid credentials
    Given the user is on the login page
    When the user enters valid "<username>" and "<password>"
    And the user clicks on the login button
    Then the user should be redirected to the dashboard page

    Examples:14
      | username | password  |
      | Admin    | admin123  |

  Scenario Outline: Unsuccessful login with invalid credentials
    Given the user is on the login page
    When the user enters invalid "<username>" and "<password>"
    And the user clicks on the login button
    Then an error message should be displayed indicating invalid credentials

    Examples:
      | username  | password  |
      | wrongUser | wrongPass |
      | admin     | wrongPass |

  Scenario Outline: Unsuccessful login with empty fields
    Given the user is on the login page
    When the user enters "<username>" and "<password>" as empty values
    And the user clicks on the login button
    Then an error message should appear indicating required fields

    Examples:
      | username | password |
      | wrongUser|    ""    |
      |     ""   | admin123 |
      |     ""   | ""         |

  Scenario Outline: Password recovery process
    Given the user is on the login page
    When the user clicks the "Forgot Password" link
    And the user enters registered "<username>"
    And the user submits the password recovery form
    Then a password recovery email should be sent to the registered address

    Examples:
      | username |
      | admin    |
      | user1    |

  Scenario Outline: Password recovery with empty username
    Given the user is on the login page
    When the user clicks the "Forgot Password" link
    And the user leaves the "<username>" field empty
    And the user submits the password recovery form
    Then an error message should be displayed indicating the username is required

    Examples:
      | username |
      |          |

  Scenario: Successful logout
    Given the user is on the login page
    When the user enters valid "Admin" and "admin123"
    And the user clicks on the login button
    Then user logout should be successful