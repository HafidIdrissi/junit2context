'use strict';

const assert = require('node:assert');

describe('parcels', function () {
  it('has a label', function () {
    assert.strictEqual('AB1 2CD'.length, 7);
  });

  describe('on the scale', function () {
    beforeEach(function calibrate() {
      throw new Error('scale is not calibrated');
    });

    it('weighs a small parcel', function () {
      assert.fail('must not run after the hook error');
    });

    it('weighs a large parcel', function () {
      assert.fail('must not run after the hook error');
    });

    it('weighs a pallet');
  });
});
