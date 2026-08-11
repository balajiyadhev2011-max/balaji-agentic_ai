package com.balaji.framework.base;

import org.testng.annotations.AfterMethod;
import org.testng.annotations.BeforeMethod;

import com.balaji.framework.driver.DriverFactory;

public class BaseTest {


    @BeforeMethod
    public void setUp(){

        System.out.println("Starting Browser...");

        DriverFactory.initDriver();

    }


    @AfterMethod
    public void tearDown(){

        System.out.println("Closing Browser...");

        DriverFactory.quitDriver();

    }

}