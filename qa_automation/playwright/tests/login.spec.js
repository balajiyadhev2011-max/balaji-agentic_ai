const { test, expect } = require("@playwright/test");

const { LoginPage } = require("../pages/LoginPage");

const loginData = require("../test-data/login_test_data.json");

for (const data of loginData) {

    test(`Login test - ${data.username || "empty username"}`, async ({ page }) => {

        const loginPage = new LoginPage(page);

        await loginPage.open();

        await loginPage.enterUsername(data.username);
        await loginPage.enterPassword(data.password);

        await loginPage.clickLogin();

        const secureAreaDisplayed =
            await loginPage.isSecureAreaDisplayed();

        expect(secureAreaDisplayed).toBe(
            data.expectedSecureArea
        );
    });
}