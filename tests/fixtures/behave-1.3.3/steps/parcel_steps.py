"""Synthetic steps for recording a Behave scenario outline."""

from behave import given, then, when


@given("a parcel with {items:d} items")
def step_parcel(context, items):
    context.items = items


@when("the parcel is packed")
def step_pack(context):
    context.used = (context.items + 1) // 2
    print("captured packing note")


@then("it uses {slots:d} slots")
def step_slots(context, slots):
    assert context.used == slots, f"expected {slots} slots, used {context.used}"
