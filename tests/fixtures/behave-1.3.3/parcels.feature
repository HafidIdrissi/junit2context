Feature: Parcel slots
  Items are packed two to a slot. This description must not become a record.

  Scenario Outline: A parcel uses the expected slots
    Given a parcel with <items> items
    When the parcel is packed
    Then it uses <slots> slots

    Examples: Parcel sizes
      | items | slots |
      | 2     | 3     |
      | 4     | 2     |
      | 5     | 8     |
