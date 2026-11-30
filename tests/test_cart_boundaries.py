from decimal import Decimal, ROUND_HALF_UP


def cart_total(items, voucher):
    discount = max(Decimal('0.00'), Decimal(str(voucher)))
    subtotal = sum(Decimal(str(i['price'])) * i['qty'] for i in items)
    return max(Decimal('0.00'), subtotal - discount).quantize(
        Decimal('0.01'), rounding=ROUND_HALF_UP
    )


def test_two_items_no_voucher():
    items = [{'price': '2.99', 'qty': 3}, {'price': '0.99', 'qty': 1}]
    assert cart_total(items, 0) == Decimal('9.96')


def test_negative_voucher_ignored():
    items = [{'price': '2.99', 'qty': 3}, {'price': '0.99', 'qty': 1}]
    assert cart_total(items, -10) == Decimal('9.96')


def test_total_never_below_zero():
    items = [{'price': '2.99', 'qty': 1}]
    assert cart_total(items, 5) == Decimal('0.00')
