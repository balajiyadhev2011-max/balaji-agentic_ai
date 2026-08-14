package com.balaji.framework.tests;

import org.testng.Assert;
import org.testng.annotations.AfterMethod;
import org.testng.annotations.BeforeMethod;
import org.testng.annotations.Test;

import com.balaji.framework.data.LoginDataProvider;
import com.balaji.framework.driver.DriverFactory;
import com.balaji.framework.pages.LoginPage;

public class InvalidLoginTest {

    @BeforeMethod
    public void setUp() {
        DriverFactory.initDriver();
    }

    @Test(
        dataProvider = "loginData",
        dataProviderClass = LoginDataProvider.class
    )
    public void loginTest(
            String username,
            String password,
            boolean expectedSecureArea) {

        LoginPage loginPage =
                new LoginPage(DriverFactory.getDriver());

        loginPage.open();

        loginPage.enterUsername(username);
        loginPage.enterPassword(password);
        loginPage.clickLogin();

        Assert.assertEquals(
                loginPage.isSecureAreaDisplayed(),
                expectedSecureArea
        );
    }

    @AfterMethod
    public void tearDown() {
        DriverFactory.quitDriver();
    }
}