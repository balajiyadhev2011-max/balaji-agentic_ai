class LoginPage {

    constructor(page) {
        this.page = page;

        this.username = page.locator("#username");
        this.password = page.locator("#password");
        this.loginButton = page.locator("button[type='submit']");
    }

    async open() {
        await this.page.goto(
            "https://the-internet.herokuapp.com/login",
            {
                waitUntil: "domcontentloaded",
                timeout: 60000
            }
        );
    }
    

    async enterUsername(value) {
        await this.username.fill(value);
    }

    async enterPassword(value) {
        await this.password.fill(value);
    }

    async clickLogin() {
        await this.loginButton.click();
    }

    async isSecureAreaDisplayed() {
        return this.page.url().includes("/secure");
    }
}

module.exports = { LoginPage };