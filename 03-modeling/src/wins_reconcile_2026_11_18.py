#!/usr/bin/env python3
"""Reconcile observed WInS transactions and holdings using the standard library.

Run: python3 03-modeling/src/wins_reconcile_2026_11_18.py
Deterministic accounting; no random numbers, forecasts or investment decisions.

OBSERVED ACCOUNT DATA: CSV transcriptions of native Chrome accessibility trees
captured 18 Nov 2026; source_capture fields point to the original captures.
CASE FACT: original simulator capital is $300,000, per repository records.
CONVENTION: include transactions dated through 6 Nov in the freeze cash bridge;
timestamps are retained as shown, with no unverified timezone conversion.
CONVENTION: Decimal arithmetic, ROUND_HALF_UP only for cent presentation.
ASSUMPTION ABOUT THE OBSERVATION: the complete All-view history captured for
18 Aug through 18 Nov contains all posted account movements in that interval.
This is not a separately downloaded statement as of 6 Nov. No future-return
assumptions or scenario sensitivity apply to this bookkeeping exercise.
"""
from collections import Counter, defaultdict
import csv
from datetime import datetime
from decimal import Decimal, ROUND_HALF_UP
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
STEM = 'wins_reconcile_2026_11_18'
ZERO = Decimal('0')
CENT = Decimal('0.01')
CAPITAL = Decimal('300000')  # CASE FACT, original simulator capital.
FREEZE_DAY = '2026-11-06'  # REPOSITORY CONVENTION, not external rule research.
LAST_BUY_DAY = '2026-10-21'
# OBSERVED ACCOUNT DATA, dashboard/open-positions captures, 18 Nov 2026.
OBSERVED_CASH = Decimal('87912.96')
OBSERVED_HEADER_VALUE = Decimal('305370.05')
OBSERVED_LONG_TOTAL = Decimal('219330.84')
CAPTURE_ROOT = '.context/wins-audit-2026-11-18/'


def d(text):
    return Decimal(text)


def money(number):
    return format(number.quantize(CENT, rounding=ROUND_HALF_UP), '.2f')


def read_csv(filename):
    with (ROOT / '04-portfolio/evidence' / filename).open(newline='') as stream:
        return list(csv.DictReader(stream))


def main():
    tx = read_csv('wins-transactions-observed-2026-11-18.csv')
    holdings = read_csv('wins-holdings-observed-2026-11-18.csv')
    for row in tx:
        row['date'] = datetime.strptime(row['timestamp_ui'], '%m/%d/%Y %H:%M').date().isoformat()
    buys = [row for row in tx if row['transaction_type'].endswith(' - Buy')]
    sells = [row for row in tx if row['transaction_type'].endswith(' - Sell')]
    trades = buys + sells
    later_trades = [row for row in trades if row['date'] > LAST_BUY_DAY]
    income = [row for row in tx if row['transaction_type'] in ('Dividends', 'CouponPayment')]
    assert len(tx) == len(trades) + len(income), 'Unclassified transaction type'
    quantities = defaultdict(lambda: ZERO)
    for row in trades:
        sign = 1 if row in buys else -1
        quantities[row['identifier']] += sign * d(row['quantity'])
    observed_quantities = {row['identifier']: d(row['quantity']) for row in holdings}
    assert dict(quantities) == observed_quantities, 'Trade-to-holdings quantity mismatch'
    assert len(trades) == 8 and len(later_trades) == 0

    purchase_outflow = -sum((d(row['amount_signed_usd']) for row in buys), ZERO)
    commissions = -sum((d(row['commission_signed_usd']) for row in tx), ZERO)
    after_buys = CAPITAL - purchase_outflow - commissions
    through_freeze_income = sum((d(row['amount_signed_usd']) for row in income
                                 if row['date'] <= FREEZE_DAY), ZERO)
    freeze_cash = after_buys + through_freeze_income
    after_freeze_income = [row for row in income if row['date'] > FREEZE_DAY]
    rounded_post_income = sum((d(row['amount_signed_usd']) for row in after_freeze_income), ZERO)
    # OBSERVED DATA: CouponPayment rows use quantity 1 and show full coupon
    # to five decimals in PRICE PAID, but AMOUNT is independently rounded.
    # This bridge retains those displayed high-precision coupon values; it
    # does not assert the simulator's unobserved internal ledger convention.
    precise_post_income = sum((d(row['price_paid_ui']) * d(row['quantity'])
                               if row['transaction_type'] == 'CouponPayment'
                               else d(row['amount_signed_usd'])
                               for row in after_freeze_income), ZERO)
    cash_using_rounded_rows = freeze_cash + rounded_post_income
    cash_using_precise_coupons = freeze_cash + precise_post_income
    assert cash_using_precise_coupons.quantize(CENT, rounding=ROUND_HALF_UP) == OBSERVED_CASH
    assert after_buys == Decimal('85781.79')

    summed_position_values = sum((d(row['market_value_usd']) for row in holdings), ZERO)
    position_plus_cash = summed_position_values + OBSERVED_CASH
    report = {
        'observation_date': '2026-11-18',
        'account': 'Komodos-10427064',
        'history_view': 'All; 08/18/2026 through 11/18/2026',
        'sources': [CAPTURE_ROOT + name + '.txt' for name in
                    ('dashboard', 'transaction-history', 'open-positions')],
        'transaction_rows': len(tx),
        'transaction_type_counts': dict(Counter(row['transaction_type'] for row in tx)),
        'trade_count': len(trades),
        'trade_dates': sorted({row['date'] for row in trades}),
        'trades_after_2026_10_21': len(later_trades),
        'holdings_count': len(holdings),
        'holdings_quantities_match_trades': True,
        'holdings_asset_types': dict(Counter(row['asset_type'] for row in holdings)),
        'original_simulator_capital_usd': money(CAPITAL),
        'purchase_amounts_before_commissions_usd': money(purchase_outflow),
        'commissions_usd': money(commissions),
        'cash_after_oct21_buys_reconstructed_usd': money(after_buys),
        'income_through_nov6_displayed_usd': money(through_freeze_income),
        'nov6_cash_reconstructed_usd': money(freeze_cash),
        'post_nov6_income_sum_of_cent_amounts_usd': money(rounded_post_income),
        'post_nov6_income_sum_of_precise_coupon_fields_usd': str(precise_post_income),
        'cash_using_cent_amount_rows_usd': money(cash_using_rounded_rows),
        'cash_using_precise_coupon_fields_usd': money(cash_using_precise_coupons),
        'nov18_cash_observed_usd': money(OBSERVED_CASH),
        'rounded_row_cash_minus_observed_cash_usd': money(cash_using_rounded_rows - OBSERVED_CASH),
        'sum_of_individual_position_market_values_observed_usd': money(summed_position_values),
        'positions_plus_observed_cash_usd': money(position_plus_cash),
        'portfolio_value_header_observed_usd': money(OBSERVED_HEADER_VALUE),
        'positions_plus_cash_minus_header_usd': money(position_plus_cash - OBSERVED_HEADER_VALUE),
        'total_market_value_long_ui_usd': money(OBSERVED_LONG_TOTAL),
        'long_total_minus_sum_of_individual_positions_usd': money(OBSERVED_LONG_TOTAL - summed_position_values),
        'limitations': [
            'Nov6 cash is reconstructed from the observed full history, not independently observed in a Nov6 statement.',
            'Displayed dividend amounts are used as posted; price-times-quantity need not equal those amounts after display rounding.',
            'Rounded coupon amounts create a one-cent cash difference; retaining displayed five-decimal coupon fields reconciles the observed current cash, without proving internal ledger precision.',
            'Market-value displays do not reconcile; no explanation such as frozen totals, accrued interest or asynchronous pricing is assumed.',
            'No original-$300,000 normalized allocation table or commission policy has been selected.',
            'The UI Equities category contains three Treasury ETFs, not a global-stock investment; quantities alone do not prove operating coverage.',
        ],
        'decision_implication': 'Use the eight Oct21 purchases as implemented holdings; evaluate the unimplemented global-stock target honestly. Keep postfreeze income and simulator market gains out of client projection starting capital. No new strategy or trade is supported by this accounting audit.',
    }
    lines = ['WINS OBSERVATION RECONCILIATION — 18 NOVEMBER 2026',
             'Facts: observed UI fields. Reconstructions: explicitly labeled. No forecast or new trade.', '']
    for key, value in report.items():
        lines.append(f'{key}: {json.dumps(value, ensure_ascii=False) if isinstance(value, (dict, list)) else value}')
    lines.extend(['', 'OBSERVED TRANSACTIONS — signed amount and commission are separate USD fields'])
    for row in sorted(tx, key=lambda r: (r['date'], r['timestamp_ui'])):
        lines.append(f"{row['timestamp_ui']} | {row['transaction_type']} | {row['identifier']} | qty {row['quantity']} | amount {row['amount_signed_usd']} | commission {row['commission_signed_usd']}")
    lines.extend(['', 'HAND ARITHMETIC — cash at the freeze is a reconstruction:',
                  f'$300,000.00 - ${money(purchase_outflow)} purchases - ${money(commissions)} commissions = ${money(after_buys)}.',
                  '$59.97 + $63.45 + $134.00 = $257.42 of observed Nov2 fund distributions.',
                  f'${money(after_buys)} + ${money(through_freeze_income)} = ${money(freeze_cash)} reconstructed Nov6 cash.',
                  f'${money(freeze_cash)} + ($678.12500 + $680.00000 + $515.62500) = ${money(cash_using_precise_coupons)} observed Nov18 cash.',
                  'Adding already rounded coupon AMOUNT rows instead gives one cent more; do not silently discard the difference.',
                  '', 'DECISION: ' + report['decision_implication']])
    output = ROOT / '03-modeling/output'
    output.mkdir(exist_ok=True)
    (output / f'{STEM}.json').write_text(json.dumps(report, indent=2) + '\n')
    text = '\n'.join(lines) + '\n'
    (output / f'{STEM}_run.txt').write_text(text)
    print(text, end='')


if __name__ == '__main__':
    main()
