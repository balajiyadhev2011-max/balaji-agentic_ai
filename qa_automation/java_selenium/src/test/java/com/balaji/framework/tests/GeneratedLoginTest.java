package com.balaji.framework.tests;

import org.testng.Assert;
import org.testng.annotations.Test;
import com.balaji.framework.pages.LoginPage;
import com.balaji.framework.driver.DriverFactory;
import com.balaji.framework.base.BaseTest;

public class GeneratedLoginTest extends BaseTest {

    @Test
    public void validLoginTest() {

        LoginPage loginPage =
                new LoginPage(DriverFactory.getDriver());

        loginPage.open();

        loginPage.enterUsername("tomsmith");
        loginPage.enterPassword("SuperSecretPassword!");

        loginPage.clickLogin();

        Assert.assertTrue(
                loginPage.isSecureAreaDisplayed(),
                "Valid login failed"
        );
    }

    @Test
    public void invalidLoginWithIncorrectUsernameTest() {

        LoginPage loginPage =
                new LoginPage(DriverFactory.getDriver());

        loginPage.open();

        loginPage.enterUsername("invaliduser");
        loginPage.enterPassword("SuperSecretPassword!");

        loginPage.clickLogin();

        Assert.assertFalse(
                loginPage.isSecureAreaDisplayed(),
                "Invalid login with incorrect username failed"
        );
    }

    @Test
    public void invalidLoginWithIncorrectPasswordTest() {

        LoginPage loginPage =
                new LoginPage(DriverFactory.getDriver());

        loginPage.open();

        loginPage.enterUsername("tomsmith");
        loginPage.enterPassword("invalidpassword");

        loginPage.clickLogin();

        Assert.assertFalse(
                loginPage.isSecureAreaDisplayed(),
                "Invalid login with incorrect password failed"
        );
    }

    @Test
    public void loginWithMaximumFailedAttemptsTest() {

        LoginPage loginPage =
                new LoginPage(DriverFactory.getDriver());

        loginPage.open();

        for (int i = 0; i < 3; i++) {
            loginPage.enterUsername("invaliduser");
            loginPage.enterPassword("invalidpassword");
            loginPage.clickLogin();
        }

        Assert.assertFalse(
                loginPage.isSecureAreaDisplayed(),
                "Login with maximum failed attempts failed"
        );
    }

    @Test
    public void loginWithExtremelyLongUsernameTest() {

        LoginPage loginPage =
                new LoginPage(DriverFactory.getDriver());

        loginPage.open();

        loginPage.enterUsername("a".repeat(101));
        loginPage.enterPassword("SuperSecretPassword!");

        loginPage.clickLogin();

        Assert.assertFalse(
                loginPage.isSecureAreaDisplayed(),
                "Login with extremely long username failed"
        );
    }
}