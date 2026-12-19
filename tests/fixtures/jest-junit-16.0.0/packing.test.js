describe("parcel sizes", () => {
  test.each([[2, 3], [5, 8], [7, 7]])(
    "packs %i items into %i slots",
    (items, slots) => {
      expect(items).toBe(slots);
    },
  );
});
