package com.balaji.framework.driver;

import io.github.bonigarcia.wdm.WebDriverManager;
import org.openqa.selenium.WebDriver;
import org.openqa.selenium.chrome.ChromeDriver;

public class DriverFactory {

    private static WebDriver driver;


    public static void initDriver() {

        if (driver == null) {

            WebDriverManager.chromedriver().setup();

            driver = new ChromeDriver();

            driver.manage()
                  .window()
                  .maximize();
        }
    }


    public static WebDriver getDriver() {

        if (driver == null) {
            throw new IllegalStateException(
                "Driver is not initialized. Call initDriver() first."
            );
        }

        return driver;
    }


    public static void quitDriver() {

        if (driver != null) {

            driver.quit();

            driver = null;
        }
    }
}