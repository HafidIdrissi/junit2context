exports.config = {
    runner: 'local',
    hostname: '127.0.0.1',
    port: 9515,
    path: '/',
    specs: ['./page.spec.js'],
    framework: 'mocha',
    maxInstances: 1,
    logLevel: 'error',
    capabilities: [{
        browserName: 'chrome',
        'wdio:enforceWebDriverClassic': true,
        'goog:chromeOptions': {
            binary: process.env.CHROME_BINARY,
            args: ['--headless', '--no-sandbox', '--disable-dev-shm-usage'],
        },
    }],
    reporters: [['junit', {
        outputDir: './raw',
        outputFileFormat: () => 'report.xml',
        packageName: 'local-page',
        addWorkerLogs: true,
    }]],
};
