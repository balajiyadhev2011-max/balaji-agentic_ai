package com.balaji.framework.tests;

import org.testng.Assert;
import org.testng.annotations.AfterMethod;
import org.testng.annotations.BeforeMethod;
import org.testng.annotations.Test;

import com.balaji.framework.pages.LoginPage;
import com.balaji.framework.driver.DriverFactory;

public class InvalidLoginTest {

    @BeforeMethod
    public void setUp() {
        DriverFactory.initDriver();
    }

@Test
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
}

    @AfterMethod
    public void tearDown() {
        DriverFactory.quitDriver();
    }

}
