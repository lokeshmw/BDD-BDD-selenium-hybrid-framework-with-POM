from behave import given, when, then        
from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage
import time

# ---------- COMMON ----------
@given('the user is on the login page')
def step_user_on_login_page(context):
    # Launch browser, navigate to Login URL using POM
    context.login_page = LoginPage(context.driver)
    context.login_page.navigate_to("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")


# ---------- SUCCESSFUL LOGIN ----------
@when('the user enters valid "{username}" and "{password}"')
def step_enter_valid_login(context, username, password):
    # Using the login page object:
    context.login_page.enter_username(username)
    context.login_page.enter_password(password)
    


@when('the user clicks on the login button')
def step_click_login(context):
    context.login_page.click_login_button()
    time.sleep(10)


@then('the user should be redirected to the dashboard page')
def step_redirect_dashboard(context):
    # Assert user landed on dashboard
    context.DashboardPage = DashboardPage(context.driver)
    assert context.DashboardPage.is_dashboard_loaded()
    


# ---------- INVALID LOGIN ----------
@when('the user enters invalid "{username}" and "{password}"')
def step_enter_invalid_login(context, username, password):
    context.login_page.enter_username(username)
    context.login_page.enter_password(password)


@then('an error message should be displayed indicating invalid credentials')
def step_invalid_credentials(context):
    assert context.login_page.has_invalid_login_error()



# ---------- EMPTY FIELDS ----------
@when('the user enters "{username}" and "{password}" as empty values')
def step_empty_fields(context, username, password):
    # Convert "" to actual empty string
    username = "" if username.strip() == '""' or username.strip() == "" else username
    password = "" if password.strip() == '""' or password.strip() == "" else password

    if username:
        context.login_page.enter_username(username)
    if password:
        context.login_page.enter_password(password)


@then('an error message should appear indicating required fields')
def step_required_error(context):
        if context.login_page.has_username_error():
            assert True
        elif context.login_page.has_password_error():
            assert True
        else:
            assert False        
# ---------- PASSWORD RECOVERY ----------
@when('the user clicks the "Forgot Password" link')
def step_click_forgot_password(context):
    context.login_page.click_forgot_password()


@when('the user enters registered "{username}"')
def step_enter_registered_username(context, username):
    context.login_page.enter_username(username)


@when('the user submits the password recovery form')
def step_submit_recovery(context):
    context.login_page.click_reset_password()


@then('a password recovery email should be sent to the registered address')
def step_recovery_email(context):
    assert context.login_page.get_reset_password_success_message()



# ---------- EMPTY USERNAME IN PASSWORD RECOVERY ----------
@when('the user leaves the "{username}" field empty')
def step_empty_recovery_username(context, username):
    # No action needed → field stays blank
    pass


@then('an error message should be displayed indicating the username is required')
def step_recovery_username_required(context):
    assert context.login_page.has_username_error()

@then('user logout should be successful')
def step_logout_success(context):
    context.DashboardPage = DashboardPage(context.driver)
    assert context.DashboardPage.is_logged_out()


@when(u'the user enters "wrongUser" and "" as empty values')
def step_impl(context):
    raise NotImplementedError(u'STEP: When the user enters "wrongUser" and "" as empty values')


@when(u'the user enters "" and "admin123" as empty values')
def step_impl(context):
    raise NotImplementedError(u'STEP: When the user enters "" and "admin123" as empty values')


@when(u'the user enters "" and "" as empty values')
def step_impl(context):
    raise NotImplementedError(u'STEP: When the user enters "" and "" as empty values')


@when(u'the user leaves the "" field empty')
def step_impl(context):
    raise NotImplementedError(u'STEP: When the user leaves the "" field empty')