def test_open_example_com(driver):
    driver.get("https://www.example.com")
    assert "Example Domain" in driver.title
