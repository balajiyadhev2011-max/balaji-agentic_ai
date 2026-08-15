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
    public void invalidUsernameTest() {

        LoginPage loginPage =
                new LoginPage(DriverFactory.getDriver());

        loginPage.open();

        loginPage.enterUsername("invaliduser");
        loginPage.enterPassword("SuperSecretPassword!");

        loginPage.clickLogin();

        Assert.assertFalse(
                loginPage.isSecureAreaDisplayed(),
                "Invalid username test failed"
        );
    }

    @Test
    public void invalidPasswordTest() {

        LoginPage loginPage =
                new LoginPage(DriverFactory.getDriver());

        loginPage.open();

        loginPage.enterUsername("tomsmith");
        loginPage.enterPassword("invalidpassword");

        loginPage.clickLogin();

        Assert.assertFalse(
                loginPage.isSecureAreaDisplayed(),
                "Invalid password test failed"
        );
    }

    @Test
    public void emptyFieldsTest() {

        LoginPage loginPage =
                new LoginPage(DriverFactory.getDriver());

        loginPage.open();

        loginPage.enterUsername("");
        loginPage.enterPassword("");

        loginPage.clickLogin();

        Assert.assertFalse(
                loginPage.isSecureAreaDisplayed(),
                "Empty fields test failed"
        );
    }

    @Test
public void emptyUsernameTest() {

    LoginPage loginPage =
            new LoginPage(DriverFactory.getDriver());

    loginPage.open();

    loginPage.enterUsername("");
    loginPage.enterPassword("SuperSecretPassword!");

    loginPage.clickLogin();

    System.out.println(
        "EMPTY USERNAME TEST URL: " +
        DriverFactory.getDriver().getCurrentUrl()
    );

    System.out.println(
        "SECURE AREA DISPLAYED: " +
        loginPage.isSecureAreaDisplayed()
    );
}
}
