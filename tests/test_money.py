"""Prices keep their decimals and the lines of a quote add up."""

from decimal import Decimal

import pytest
from inventree_quote_generator.pdf import QuoteDocumentLine, _money_text


@pytest.mark.parametrize(
    ("value", "text"),
    [
        ("12.5", "$12.50"),
        ("1200", "$1,200.00"),
        ("0.125000", "$0.125"),
        ("0", "$0.00"),
    ],
)
def test_unit_price_is_never_rounded(value, text):
    assert _money_text(Decimal(value), "CAD") == text


def test_extended_price_rounds_half_up_to_cents():
    line = QuoteDocumentLine(quantity=Decimal("1"), unit_price=Decimal("0.125"))
    assert line.total == Decimal("0.13")
