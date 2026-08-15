package com.balaji.framework.pages;

import org.openqa.selenium.By;
import org.openqa.selenium.WebDriver;

public class LoginPage extends BasePage {

    private final By username =
            By.id("username");

    private final By password =
            By.id("password");

    private final By loginButton =
            By.cssSelector("button[type='submit']");

    

    public LoginPage(WebDriver driver) {
        super(driver);
    }

    public void open() {
        navigateTo("https://the-internet.herokuapp.com/login");
    }

    public void enterUsername(String value) {
        type(username, value);
    }

    public void enterPassword(String value) {
        type(password, value);
    }

    public void clickLogin() {
        click(loginButton);
    }

    public boolean isSecureAreaDisplayed() {
        System.out.println("CURRENT URL: " + getCurrentUrl());
        System.out.println("PAGE TITLE: " + driver.getTitle());

        return getCurrentUrl().contains("/secure");
    }

    
    }