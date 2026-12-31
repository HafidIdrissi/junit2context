# Jest table-driven case names

This XML was recorded on Windows with Node.js 24.19.0, Jest 30.2.0 and
jest-junit 16.0.0. The inputs are synthetic. Two rows intentionally fail
and the last passes.

## Reproduce

Copy `packing.test.js` and `package.json` to an empty temporary directory.
Run these commands there.

```sh
npm install --no-save --ignore-scripts jest@30.2.0 jest-junit@16.0.0
npx jest --ci --runInBand --reporters=default --reporters=jest-junit
```

The test command exits 1. The reporter writes `./report.xml`. The suite uses
`{filename}`, the class uses `{classname}` and the case name uses `{title}`,
which includes the displayed table arguments. The reporter omits stack
traces to keep paths out of the fixture. The only XML edits were removal of
`time` and `timestamp` attributes and normalization of the final newline.

The Python tests read this file offline. They do not need Node.js or rerun
the failing tests. Other exporter versions and templates can produce
different identities.
