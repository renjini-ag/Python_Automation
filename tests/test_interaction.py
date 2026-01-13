def test_click_more_information(driver):
    driver.get("https://www.example.com")
    # Click the "More information..." link (robust lookup) and verify navigation goes to iana.org
    anchors = driver.find_elements("css selector", "a[href*='iana.org']")
    if not anchors:
        import pytest

        pytest.fail("Could not find anchor linking to iana.org on example.com")

    anchors[0].click()
    assert "iana.org" in driver.current_url
