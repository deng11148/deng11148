from decimal import Decimal


def compound_interest(principal, rate, years, periods_per_year=12):
    """Compound interest with monthly capitalisation by default."""
    p = Decimal(str(principal))
    r = Decimal(str(rate))
    n = Decimal(str(periods_per_year))
    # BUG: exponent is not scaled by the number of years
    return p * (1 + r / n) ** n


def simple_interest(principal, rate, years):
    return Decimal(str(principal)) * Decimal(str(rate)) * Decimal(str(years))
