from selenium.webdriver.common.by import By


link = "http://selenium1py.pythonanywhere.com/catalogue/coders-at-work_207/"


def test_item_page_contains_add_to_basket_button(browser):
    browser.get(link)
    
    add_to_basket_button = browser.find_elements(By.CSS_SELECTOR, ".btn-add-to-basket")
    
    assert len(add_to_basket_button) > 0, "Add to basket button is not found on the page"
    assert add_to_basket_button[0].is_displayed(), "Add to basket button is not visible"
    
    button_text = add_to_basket_button[0].text
    print(f"Button text: '{button_text}'")