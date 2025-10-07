import pytest
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

@pytest.fixture
def driver():
    service = Service(ChromeDriverManager().install())

    option = webdriver.ChromeOptions()
    option.add_argument("--force-device-scale-factor=1")

    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=option)
    driver.maximize_window()
    yield driver
    driver.quit()

@pytest.mark.skip(reason="This test is skipped for demonstration purposes.") # Remove this line or comment using '#' to run the test    
def test_open_homepage(driver):
    """Verify LAB.fi homepage opens correctly."""
    driver.get("https://lab.fi/en")
    time.sleep(2) 
    assert "LAB University of Applied Sciences" in driver.title
    driver.save_screenshot("test1_homepage.png") # save a screenshot for verification
    print("Homepage opened successfully.")

@pytest.mark.skip(reason="This test is skipped for demonstration purposes.") # Remove this line or comment using '#' to run the test
def test_navigate_to_INFO(driver):
    """Verify navigation to the INFO page."""

    driver.get("https://lab.fi/en")
    time.sleep(2)  # not required, but pause so you can see the page
    
    try:    # let's see if a cookie banner appears, and try to close it.
        cookie_button = WebDriverWait(driver, 5).until(
            EC.element_to_be_clickable((By.ID, "ppms_cm_reject-all")) # there is no universal, standard naming for the reject button, the id/class needs be checked from the page sources
        )
        cookie_button.click()
        print("Cookie banner accepted")
    except:
        print("No cookie banner found, continuing...")

    time.sleep(2)  # not required, but pause so you can see the page
    
    
    link = driver.find_element(By.CSS_SELECTOR, 'a[data-drupal-link-system-path="node/729"]') # but in this case, let's try to navigate by finding a specific Drupal node.
    link.click()
    
    WebDriverWait(driver, 10).until(EC.url_contains("/info")) # wait until page navigation has completed

    assert "/info" in driver.current_url # check we arrived to the correct page, note: this only works if a real URL transition happened, if the contents were only dynamically updated, something else that has "changed" should be found on the page

    time.sleep(2)  # not required, but pause so you can see the page
    

    #driver.save_screenshot("test2_INFO.png")
    print("Navigated to INFO page successfully.")


@pytest.mark.skip(reason="This test is skipped for demonstration purposes.") # Remove this line or comment using '#' to run the test
def test_lab_fi_logo_visibility(driver):
    """Check if the LAB.fi logo is visible on the homepage."""
    driver.get("https://lab.fi/en")
    time.sleep(2)

    logo = driver.find_element(By.CSS_SELECTOR, "a.logo img") 
    assert logo.is_displayed() # check if the logo is visible
    try:
        driver.save_screenshot("test4_logo.png")
    except Exception as e:
        print(f"Screenshot skipped: {e}") 

    print("LAB.fi logo is visible on the homepage.")

@pytest.mark.skip(reason="This test is skipped for demonstration purposes.") # Remove this line or comment using '#' to run the test
def test_meta_description(driver):
    """Check if the meta description tag is present and has content."""
    driver.get("https://lab.fi/en")
    time.sleep(2)


    meta_description = driver.find_element(By.CSS_SELECTOR, "head > meta[name='description']") # locate the meta description tag
    assert meta_description.get_attribute("content") == "LAB is a higher education institution focusing on innovation, business and industry. It operates in Lahti and Lappeenranta and also provides education online."
    try:
        driver.save_screenshot("test5_meta_description.png")
    except Exception as e:
        print(f"Screenshot skipped: {e}") # incase of headless mode or other issues

    print("Meta description tag is present and has content.")