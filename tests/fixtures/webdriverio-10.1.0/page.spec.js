const assert = require('node:assert/strict');

describe('Local checkout', () => {
    before(async () => {
        await browser.url('data:text/html,<title>Checkout</title><h1>Processing</h1>');
    });

    it('opens the checkout page', async () => {
        assert.equal(await browser.getTitle(), 'Checkout');
    });

    it('shows the completed state', async () => {
        assert.equal(await $('h1').getText(), 'Complete');
    });
});
