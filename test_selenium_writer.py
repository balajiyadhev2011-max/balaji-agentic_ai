from my_tools.selenium_test_writer import write_selenium_test


code = '''@Test
public void invalidLoginTest() {
    LoginPage loginPage = new LoginPage(DriverFactory.getDriver());
    loginPage.open();
    loginPage.enterUsername("@#$%^&*()");
    loginPage.enterPassword("ValidPassword123!");
    loginPage.clickLogin();
    Assert.assertFalse(
        loginPage.isSecureAreaDisplayed(),
        "Invalid login was successful"
    );
}'''


result = write_selenium_test("Invalid Login", code)

print("GENERATED FILE:")
print(result)