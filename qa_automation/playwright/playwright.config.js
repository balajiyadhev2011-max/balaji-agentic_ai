const { defineConfig } = require("@playwright/test");

module.exports = defineConfig({

    testDir: "./tests",

    timeout: 60000,

    reporter: [
        ["list"],
        ["html", {
            outputFolder: "playwright-report",
            open: "never"
        }]
    ],

    use: {
        headless: true,
        screenshot: "only-on-failure",
        trace: "retain-on-failure"
    },

    workers: 1
});