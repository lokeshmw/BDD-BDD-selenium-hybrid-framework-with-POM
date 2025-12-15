from selenium import webdriver
import allure

def before_all(context):
    context.driver = webdriver.Chrome()
    context.driver.maximize_window()

def after_all(context):
    context.driver.quit()



def after_step(context, step):
    if step.status == "failed":
        # Capture screenshot on failure
        screenshot = context.driver.get_screenshot_as_png()
        allure.attach(
            screenshot,
            name=f"Screenshot - {step.name}",
            attachment_type=allure.attachment_type.PNG
        )

def after_scenario(context, scenario):
    # Optionally capture screenshot after every scenario (pass or fail)
    screenshot = context.driver.get_screenshot_as_png()
    allure.attach(
        screenshot,
        name=f"Scenario End - {scenario.name}",
        attachment_type=allure.attachment_type.PNG
    )