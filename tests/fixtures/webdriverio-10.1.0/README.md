# WebdriverIO JUnit report

The included spec opens a local data URL. Its title assertion passes and its heading assertion sees `Processing` where it expected `Complete`. The report was generated on Linux with Node 22.23.4, WebdriverIO CLI, local runner, Mocha framework and JUnit reporter 10.1.0, Chrome for Testing headless shell 159.0.8154.6 and ChromeDriver 159.0.8154.6.

## Regenerate

Copy `page.spec.js` and `wdio.conf.js` into an empty directory in a disposable Linux test environment. From there, install the tools and start a compatible ChromeDriver:

```sh
npm install --no-save @wdio/cli@10.1.0 @wdio/local-runner@10.1.0 @wdio/mocha-framework@10.1.0 @wdio/junit-reporter@10.1.0
chromedriver --port=9515
```

In a second terminal in that directory, set `CHROME_BINARY` to the absolute path of the headless shell executable and run:

```sh
npx --no-install wdio run wdio.conf.js
```

Exit code 1 is expected. Stop ChromeDriver after the run. The reporter writes `raw/report.xml`. The normal Python tests use the checked-in report and need no browser or JavaScript dependencies.

## What the export contains

The capability uses `browserName: 'chrome'`. The reporter records the negotiated capability as a suite property, and the configured `packageName: 'local-page'` appears in the testcase classname. The suite and testcase names use the reporter defaults. With `addWorkerLogs: true`, WebDriver commands appear in `system-out` and the stack appears in `system-err`. The failure element contains the assertion in its message attribute and has no body, so the parser returns the diagnostic in `message` and leaves `details` empty.

The checked-in XML has four normalization edits: session IDs became `SESSION`, the element ID became `ELEMENT`, the absolute stack path became `page.spec.js`, and timing attributes were removed. The assertions, names, capability property and placement of the logs are as exported.
