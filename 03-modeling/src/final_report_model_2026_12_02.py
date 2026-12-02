"""Project Laura's operating reserve and gift under the submitted IPS.

Run from any directory with Python, NumPy and SciPy. Outputs are estimates for
the competition case. The saved dated inputs and assumptions are documented in
01-research/final-report-2026-12-02/. WInS P&L never enters this model.
"""
from datetime import date, timedelta
import csv
import json
from pathlib import Path

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp

from operating_audit_2026_11_04 import ASSETS, BUDGETS, PAYMENT, PAY_YEARS, STAGES
from operating_audit_2026_11_04 import Asset, cash_events, commission


ROOT = Path(__file__).resolve().parents[2]
BILLS = tuple(date(year, 1, 1) for year in PAY_YEARS)
PAYMENTS = PAYMENT * np.arange(1, len(BILLS) + 1)
CUSHION = 0.02
OPERATING_TARGET = PAYMENTS + PAYMENT * CUSHION  # Release the buffer after the last bill clears.
CURVE_TENORS = (1, 2, 3, 5, 7, 10, 20, 30)
CURVE_YIELDS = (.0469, .0484, .0485, .0489, .0496, .0506, .0546, .0541)
FUND_INPUTS = {  # December 1, 2026 NAV and observed November distribution per share.
    2033: (23.1919, .085279), 2034: (24.3451, .081598), 2035: (23.9647, .084650),
}
RESERVE_DATE = BILLS[0]
BUFFER_HAIRCUT = 0.20
BUFFER_DELAY = 60  # From modeled 18 December receipt; crosses 1 January.

FIRST_STAGE = tuple(a for a in ASSETS if a.actual)
TOPUP_BONDS = FIRST_STAGE[:5] + (
    Asset("Treasury 4.500% Feb2036", "bond", 0., .045, date(2036, 2, 15)),
)
BRIDGE = Asset("Treasury 5.375% Feb2031", "bond", 0., .05375, date(2031, 2, 15))
DIRECT_UNIVERSE = TOPUP_BONDS + (BRIDGE,)

SEED = 20261202
PATHS = 100_000
FEE = .0015  # Annual implementation drag, including fund costs.
EXECUTION_COST = .001  # At first Gift deployment and the 2031 cash allocation.
LOCK = .75
TARGET_EQUITY = .40
RANGE_QUANTILE = .90
ACWI_ANNUAL = {  # MSCI ACWI USD net total returns, 30 October 2026 factsheet.
    2012: .1613, 2013: .2280, 2014: .0416, 2015: -.0236, 2016: .0786,
    2017: .2397, 2018: -.0941, 2019: .2660, 2020: .1625, 2021: .1854,
    2022: -.1836, 2023: .2220, 2024: .1749, 2025: .2234,
}


def present_value(events, at, yield_rate):
    return sum(value / (1 + yield_rate / 2) ** (2 * (day - at).days / 365.25)
               for day, value in events if day >= at)


def purchase_cost(asset, at, yield_change):
    if asset.kind == "fund":
        return FUND_INPUTS[asset.mat.year][0]
    tenor = (asset.mat - at).days / 365.25
    yield_anchor = np.interp(tenor, CURVE_TENORS, CURVE_YIELDS)
    return present_value(cash_events(asset, at, 0), at, yield_anchor + yield_change)


def receipts(positions, haircut, delay, credit_distributions=True):
    """Keep projected distributions separate from the variable final payout."""
    for asset, quantity, buy_date in positions:
        if asset.kind == "fund":
            nav_anchor, monthly_income = FUND_INPUTS[asset.mat.year]
            if credit_distributions:
                # Cash distribution proxy holding today's per-share rate flat.
                for year in range(buy_date.year, asset.mat.year + 1):
                    for month in range(1, 13):
                        day = date(year, month, 20)
                        if buy_date < day < asset.mat:
                            yield day, asset.kind, quantity * monthly_income * (1 - haircut)
            day = asset.mat + timedelta(days=3 + delay)
            yield day, asset.kind, quantity * nav_anchor * (1 - haircut)
        else:
            for day, value in cash_events(asset, buy_date, 0):
                yield day, asset.kind, quantity * value


def cumulative_cash(events):
    return np.array([sum(value for day, _, value in events if day < bill)
                     for bill in BILLS])


def minimum_extra_cash(cash, events, target=PAYMENTS):
    return max(0., float(np.max(target - cash - cumulative_cash(events))))


def holdings_template(yield_change=0., add_bonds=True, first_yield_change=0.,
                      haircut=BUFFER_HAIRCUT, delay=BUFFER_DELAY,
                      credit_distributions=True):
    first_date, second_date = STAGES
    initial = [(a, a.actual, first_date) for a in FIRST_STAGE]
    first_spend = sum(a.actual * purchase_cost(a, first_date, first_yield_change)
                      + commission(a) for a in FIRST_STAGE)
    carry = BUDGETS[0] - first_spend
    assert carry >= 0
    available = BUDGETS[1] + carry
    bonds = DIRECT_UNIVERSE if add_bonds else ()
    n = len(bonds)
    prices = np.array([purchase_cost(a, second_date, yield_change) for a in bonds])
    fees = np.array([commission(a) for a in bonds])
    initial_flows = cumulative_cash(list(receipts(initial, haircut, delay, credit_distributions)))
    additional_flows = np.array([
        cumulative_cash(list(receipts([(a, 1, second_date)], 0, 0))) for a in bonds
    ]).reshape(n, len(BILLS))
    # Whole bond units, an integer cash allowance, and one fee flag per bond.
    objective = np.r_[prices, 1., fees]
    flows = np.column_stack((additional_flows.T, np.ones(len(BILLS)),
                             np.zeros((len(BILLS), n))))
    fee_constraints = np.column_stack((np.eye(n), np.zeros(n), -500 * np.eye(n)))
    constraints = [
        LinearConstraint(flows, OPERATING_TARGET - initial_flows, np.inf),
        LinearConstraint(objective, 0., available),
        LinearConstraint(fee_constraints, -np.inf, 0.),
    ]
    result = milp(objective, integrality=np.ones(len(objective)),
                  bounds=Bounds(0., np.r_[np.full(n, 500), available, np.ones(n)]),
                  constraints=constraints,
                  options={"mip_rel_gap": .0005, "node_limit": 4000})
    if result.x is None:
        raise RuntimeError(f"No 2028 cash-feasible operating schedule: {result.message}")
    quantities = np.rint(result.x).astype(int)
    additions = [(a, q, second_date) for a, q in zip(bonds, quantities) if q]
    cash = int(quantities[n])
    add_spend = float(prices @ quantities[:n] + fees @ (quantities[:n] > 0))
    gift_start = available - cash - add_spend
    positions = initial + additions
    design_receipts = list(receipts(positions, haircut, delay, credit_distributions))
    assert gift_start >= 0
    assert add_spend + cash <= available + 1e-6
    assert minimum_extra_cash(cash, design_receipts, OPERATING_TARGET) < 1e-6
    assert np.isclose(first_spend + add_spend + cash + gift_start, sum(BUDGETS))
    return dict(positions=positions, first_spend=first_spend, carry=carry,
                additions={a.name: int(q) for a, q, _ in additions},
                add_spend=add_spend, cash=cash, gift_start=gift_start,
                solver_optimal=bool(result.success))


def direct_plan(first_yield_change=0., second_yield_change=0., frozen_2027=None):
    """Buy whole eligible bonds in two stages without borrowing or fund proceeds."""
    assets = DIRECT_UNIVERSE
    n = len(assets)
    inventory = [(bond, at) for at in STAGES for bond in assets]
    prices = np.array([purchase_cost(bond, at, first_yield_change if at == STAGES[0]
                                    else second_yield_change) for bond, at in inventory])
    fees = np.array([commission(bond) for bond, _ in inventory])
    units = len(inventory)
    objective = np.r_[prices, fees, 1.]
    positions_flow = np.array([cumulative_cash(list(receipts([(bond, 1, at)], 0., 0)))
                               for bond, at in inventory])
    timeline = np.column_stack((positions_flow.T, np.zeros((len(BILLS), units)),
                                np.ones(len(BILLS))))
    first_budget = np.r_[prices[:n], np.zeros(n), fees[:n], np.zeros(n), 0.]
    flags = np.column_stack((np.eye(units), -500 * np.eye(units), np.zeros(units)))
    lower = np.zeros(len(objective))
    upper = np.r_[np.full(units, 500), np.ones(units), sum(BUDGETS)]
    if frozen_2027 is not None:
        lower[:n] = upper[:n] = [frozen_2027.get(bond.name, 0) for bond in assets]
    # Apply the operating-first policy in both pricing regimes: deploy the first
    # contribution apart from up to one bond unit's price (and fee) of cash.
    first_minimum = BUDGETS[0] - max(prices[:n] + fees[:n])
    constraints = [
        LinearConstraint(first_budget, first_minimum, BUDGETS[0]),
        LinearConstraint(objective, 0., sum(BUDGETS)),
        LinearConstraint(flags, -np.inf, 0.),
        LinearConstraint(timeline, OPERATING_TARGET, np.inf),
    ]
    result = milp(objective, integrality=np.ones(len(objective)), bounds=Bounds(lower, upper),
                  constraints=constraints, options={"mip_rel_gap": .00001, "time_limit": 8})
    if result.x is None:
        raise RuntimeError(f"No affordable direct payment schedule: {result.message}")
    quantities = np.rint(result.x).astype(int)
    selected = [(bond, int(q), at) for (bond, at), q in zip(inventory, quantities[:units]) if q]
    spend = prices * quantities[:units] + fees * (quantities[:units] > 0)
    first_spend = float(sum(spend[:n]))
    add_spend = float(sum(spend[n:]))
    cash = int(quantities[-1])
    available = sum(BUDGETS) - first_spend
    gift_start = available - add_spend - cash
    assert first_spend <= BUDGETS[0]
    assert first_spend + add_spend + cash <= sum(BUDGETS)
    assert minimum_extra_cash(cash, list(receipts(selected, 0., 0)), OPERATING_TARGET) < 1e-6
    return {"positions": selected, "first_spend": first_spend, "add_spend": add_spend,
            "carry": BUDGETS[0] - first_spend, "cash": cash, "gift_start": gift_start,
            "first_quantities": {bond.name: q for bond, q, at in selected if at == STAGES[0]},
            "additions": {bond.name: q for bond, q, at in selected if at == STAGES[1]},
            "solver_within_requested_tolerance": bool(result.success),
            "solver_relative_cost_gap": float(result.mip_gap)}


def operating_path(plan, haircut, delay):
    events = list(receipts(plan["positions"], haircut, delay))
    cumulative = plan["cash"] + cumulative_cash(events)
    surplus = cumulative - PAYMENTS
    before_first_cash = float(cumulative[0])
    remaining = [(day, kind, value) for day, kind, value in events if day >= RESERVE_DATE]
    valuations = {
        f"{rate:.0%}": {
            "cash": before_first_cash,
            "treasury_bonds": present_value([(d, v) for d, k, v in remaining if k == "bond"],
                                            RESERVE_DATE, rate),
            "treasury_funds": present_value([(d, v) for d, k, v in remaining if k == "fund"],
                                            RESERVE_DATE, rate),
        } for rate in (.02, .04, .06)
    }
    return dict(
        required_topup=minimum_extra_cash(plan["cash"], events),
        minimum_surplus=float(np.min(surplus)),
        weakest_year=PAY_YEARS[int(np.argmin(surplus))],
        receipts_between_bills=np.diff(cumulative, prepend=plan["cash"]).tolist(),
        cash_after_bills=surplus.tolist(),
        reserve_before_first_bill=valuations,
    )


def repair_and_give(base, unpromised, original_unpromised, topup):
    """Apply operations priority, then express the discretionary gift interval."""
    repair = np.minimum(topup, unpromised + base)
    unpromised_after = np.maximum(0., unpromised - repair)
    base_after = base - np.maximum(0., repair - unpromised)
    extra_ceiling = np.maximum(0., unpromised_after - original_unpromised)
    retained_if_max = unpromised_after - extra_ceiling
    assert np.allclose(repair + base_after + extra_ceiling + retained_if_max, base + unpromised)
    return dict(base=base_after, ceiling=base_after + extra_ceiling,
                retained_if_max=retained_if_max, retained_if_base=unpromised_after,
                repair=repair, operating_gap=topup - repair)


def simulate_returns(equity_mean, short_rate, rho, short_vol=.015, normal_vol=.14, return_floor=-.01):
    rng = np.random.default_rng(SEED)
    equity_noise, short_noise = rng.standard_normal((2, PATHS, 5))
    crash = rng.random((PATHS, 5)) < .05
    # The multiplier receives 5% weight by assumption, not historical calibration.
    equity = (np.exp(np.log((1 + equity_mean) / (1 - .05 * .35))
                     - normal_vol ** 2 / 2 + normal_vol * equity_noise)
              * np.where(crash, .65, 1.) - 1)
    rates = short_rate + short_vol * (rho * equity_noise + np.sqrt(1 - rho ** 2) * short_noise)
    return equity, np.maximum(return_floor, rates)


def annual_factors(equity, short, equity_weight):
    return (1 + equity_weight * equity + (1 - equity_weight) * short) * (1 - FEE)


def grow_and_quote(start, factors, topup, before_announcement=0.,
                   execution_cost=EXECUTION_COST):
    before = start * (1 - execution_cost) * np.prod(factors[..., :3], axis=-1)
    after_repair = np.maximum(0., before - before_announcement)
    backed_cash = LOCK * after_repair * (1 - execution_cost)
    unpromised = (1 - LOCK) * after_repair
    end = unpromised * np.prod(factors[..., 3:], axis=-1)
    return after_repair, repair_and_give(backed_cash, end, unpromised, topup)


def percentiles(values):
    return np.quantile(values, [.05, .50, .95]).tolist()


def forecast_summary(start, equity, short, target_weight, early_repair=0., idle_cash=False):
    factors = np.ones_like(short) if idle_cash else annual_factors(equity, short, target_weight)
    at_announcement, gifts = grow_and_quote(start, factors, 0., early_repair,
                                            0. if idle_cash else EXECUTION_COST)
    return {
        "gift_2031": percentiles(at_announcement),
        "floor_2031": percentiles(gifts["base"]),
        "max_gift_2033": percentiles(gifts["ceiling"]),
        "retained_if_max": percentiles(gifts["retained_if_max"]),
        "chance_floor_below_2028_capital_times_75pct": float(
            np.mean(gifts["base"] < LOCK * start)),
    }


def conditional_quote(wealth, equity, short, late_topup=0., quote_upper=None):
    """Hold wealth fixed at the 2031 observation, after any repairs known then."""
    backed_cash = LOCK * wealth * (1 - EXECUTION_COST)
    reference = (1 - LOCK) * wealth
    factors = annual_factors(equity[..., -2:], short[..., -2:], TARGET_EQUITY)
    end = reference * np.prod(factors, axis=-1)
    gifts = repair_and_give(backed_cash, end, reference, late_topup)
    # Use the ceiling quantile: asking all permitted gifts to fit is conservative.
    if quote_upper is None:
        quote_upper = np.ceil(np.quantile(gifts["ceiling"], RANGE_QUANTILE) / 1000.) * 1000.
    below = gifts["base"] < backed_cash - 1e-7
    above = gifts["ceiling"] > quote_upper
    result = {
        "quote_lower": backed_cash, "quote_upper": quote_upper,
        "floor_preserved": float(np.mean(~below)),
        "chance_maximum_reaches_upper": float(np.mean(gifts["ceiling"] >= quote_upper)),
        "maximum_2033_gift_p05_p50_p95": percentiles(gifts["ceiling"]),
        "might_undershoot": float(np.mean(below)), "might_exceed": float(np.mean(above)),
        "retained_if_max": percentiles(gifts["retained_if_max"]),
        "retained_if_base": percentiles(gifts["retained_if_base"]),
        "operating_gap_probability": float(np.mean(gifts["operating_gap"] > 1e-7)),
    }
    if late_topup == 0.:
        result["whole_interval_coverage"] = float(np.mean(~below & ~above))
    return result


def choose_upper_bound(wealth, central, favorable):
    """Keep 90% modeled envelope coverage under both return calibrations."""
    return max(conditional_quote(wealth, *returns)["quote_upper"]
               for returns in (central, favorable))


def historical_replays(start):
    source = ROOT / "01-research/final-report-2026-12-02/fred-gs3m-2012-2025.csv"
    months = {year: [] for year in ACWI_ANNUAL}
    with source.open(newline="") as file:
        for row in csv.DictReader(file):
            year = int(row["observation_date"][:4])
            months[year].append(float(row["GS3M"]) / 100)
    assert all(len(year) == 12 for year in months.values())
    # Approximate short-bill returns via monthly constant-maturity yields.
    # These are neither actual traded total returns nor a forecast sample.
    bills = {year: np.prod(1 + np.array(rates) / 12) - 1
             for year, rates in months.items()}
    results = {}
    for first in range(min(ACWI_ANNUAL), max(ACWI_ANNUAL) - 3):
        years = range(first, first + 5)
        equity = np.array([ACWI_ANNUAL[year] for year in years])
        short = np.array([bills[year] for year in years])
        before, gifts = grow_and_quote(start, annual_factors(equity, short, TARGET_EQUITY), 0.)
        results[f"{first}–{first + 4}"] = {
            "gift_2031": float(before),
            "2031_floor": float(gifts["base"]),
            "2033_max_gift": float(gifts["ceiling"]),
            "2033_retained_at_max_gift": float(gifts["retained_if_max"]),
        }
    return results


def plain_operating(plan):
    return {key: value for key, value in plan.items() if key != "positions"}


def main():
    plan = direct_plan()
    frozen = plan["first_quantities"]
    low_start = direct_plan(first_yield_change=-.015)
    affordable_cases = {
        "base": plan,
        "2028_yields_150bp_lower": direct_plan(second_yield_change=-.015, frozen_2027=frozen),
        "2028_yields_150bp_higher": direct_plan(second_yield_change=.015, frozen_2027=frozen),
        "both_years_yields_150bp_lower": direct_plan(-.015, -.015,
                                                     frozen_2027=low_start["first_quantities"]),
    }
    template = holdings_template()
    comparison = {
        "holdings_template_with_no_fund_distributions_credited": plain_operating(
            holdings_template(credit_distributions=False)),
        "holdings_template_with_dated_income_proxy_and_direct_topup": plain_operating(template),
        "holdings_template_with_dated_income_proxy_and_cash_only_topup": plain_operating(
            holdings_template(add_bonds=False)),
        "holdings_template_without_fund_stress": plain_operating(holdings_template(haircut=0., delay=0)),
    }

    start = plan["gift_start"]
    central = simulate_returns(.065, .035, 0.)
    up = simulate_returns(.095, .045, -.25)
    down = simulate_returns(.025, .02, .40)
    institutional_ultrashort = simulate_returns(.0774, .0361, .02, short_vol=.011)
    institutional_one_to_three_year = simulate_returns(.0774, .0412, .10, short_vol=.022,
                                                       return_floor=-.10)
    inflation_regime = simulate_returns(.0706, .0436, .35, short_vol=.035, normal_vol=.16,
                                        return_floor=-.15)
    zero_arithmetic_equity_premium = simulate_returns(.035, .035, .10)
    equity, short = central
    forecast = {
        "submitted_base": forecast_summary(start, equity, short, TARGET_EQUITY),
        "zero_yield_cash": forecast_summary(start, equity, short, 0., idle_cash=True),
        "short_treasuries_only": forecast_summary(start, equity, short, 0.),
        "60pct_equity_counterfactual": forecast_summary(start, equity, short, .60),
        "early_known_20k_repair": forecast_summary(start, equity, short, TARGET_EQUITY, 20_000.),
        "adverse_returns": forecast_summary(start, *down, TARGET_EQUITY),
        "favorable_returns": forecast_summary(start, *up, TARGET_EQUITY),
        "institutional_ultrashort": forecast_summary(start, *institutional_ultrashort, TARGET_EQUITY),
        "institutional_one_to_three_year": forecast_summary(
            start, *institutional_one_to_three_year, TARGET_EQUITY),
        "inflation_and_positive_correlation": forecast_summary(
            start, *inflation_regime, TARGET_EQUITY),
        "zero_arithmetic_equity_premium": forecast_summary(
            start, *zero_arithmetic_equity_premium, TARGET_EQUITY),
    }
    wealth = forecast["submitted_base"]["gift_2031"][1]
    upper = choose_upper_bound(wealth, central, up)
    quote = conditional_quote(wealth, *central, quote_upper=upper)
    quote_tests = {
        "base": quote,
        "adverse_returns": conditional_quote(wealth, *down, quote_upper=upper),
        "favorable_returns": conditional_quote(wealth, *up, quote_upper=upper),
        "inflation_and_positive_correlation": conditional_quote(wealth, *inflation_regime,
                                                                quote_upper=upper),
        "institutional_ultrashort": conditional_quote(wealth, *institutional_ultrashort,
                                                       quote_upper=upper),
    }
    factors = annual_factors(equity, short, TARGET_EQUITY)
    by_yield_and_market = {}
    for name, case in affordable_cases.items():
        observation, gifts = grow_and_quote(case["gift_start"], factors, 0.)
        lower = np.floor(np.quantile(gifts["base"], .05) / 1000.) * 1000.
        ceiling = np.ceil(np.quantile(gifts["ceiling"], .95) / 1000.) * 1000.
        median = float(np.median(observation))
        by_yield_and_market[name] = {
            "operating_plan": plain_operating(case), "planning_range": [lower, ceiling],
            "range_coverage": float(np.mean((gifts["base"] >= lower) & (gifts["ceiling"] <= ceiling))),
            "illustrative_2031_quote": [LOCK * median * (1 - EXECUTION_COST),
                                       choose_upper_bound(median, central, up)],
            "fixed_base_quote_coverage_if_used_today": float(np.mean(
                (gifts["base"] >= quote["quote_lower"] - .000001) & (gifts["ceiling"] <= upper))),
        }

    # Test repairs known before the gift. They can draw on the cash backing.
    repair_thresholds = {}
    for topup in (0., 10_000., 18_000., 20_000., 22_000., 24_000., 26_000., 28_000.,
                  30_000., 35_000., 40_000., 50_000.):
        result = conditional_quote(wealth, *central, late_topup=topup, quote_upper=upper)
        repair_thresholds[f"{topup:.0f}"] = result

    # Compare what the old mixed approach could require AFTER the gift.
    # Preserve pre-2033 cash already received. The paid gift cannot be reclaimed.
    normal_events = list(receipts(template["positions"], BUFFER_HAIRCUT, BUFFER_DELAY))
    prior_fund_cash = [(d, k, v) for d, k, v in normal_events if k == "fund" and d < RESERVE_DATE]
    timing = {}
    _, template_gifts = grow_and_quote(template["gift_start"], factors, 0.)
    for name, haircut, delay in (
        ("after_first_january_boundary", .20, 60),
        ("after_second_january_boundary", .20, 390),
        ("lower_payout_after_second_january_boundary", .40, 390),
        ("all_future_fund_receipts_lost", 1., 390),
    ):
        shocked = list(receipts(template["positions"], haircut, delay))
        events = prior_fund_cash + [(d, k, v) for d, k, v in shocked if k != "fund" or d >= RESERVE_DATE]
        needed = minimum_extra_cash(template["cash"], events)
        gap = np.maximum(0., needed - template_gifts["retained_if_base"])
        timing[name] = {
            "additional_cash_needed_from_remaining_assets": needed,
            "gap_after_retained_assets_if_base_gift_already_paid_p05_p50_p95": percentiles(gap),
            "fraction_of_simulated_retained_balances_insufficient_given_this_shock": float(
                np.mean(gap > 1e-7)),
        }

    stress_specs = {
        "steady": ([.065] * 5, [.035] * 5, 0.),
        "2030_drawdown": ([.065, .065, -.40, .065, .065], [.035, .035, 0., .035, .035], 0.),
        "2030_equity_and_short_bonds_both_down": (
            [.065, .065, -.1836, .065, .065], [.035, .035, -.0386, .035, .035], 0.),
        "2008_style_2030_loss": (
            [.065, .065, -.4219, .065, .065], [.035, .035, .014, .035, .035], 0.),
        "2032_drawdown": ([.065, .065, .065, .065, -.40], [.035, .035, .035, .035, 0.], 0.),
        "2032_drawdown_and_25k_pre_gift_repair": (
            [.065, .065, .065, .065, -.40], [.035, .035, .035, .035, 0.], 25_000.),
        "2032_drawdown_and_50k_pre_gift_repair": (
            [.065, .065, .065, .065, -.40], [.035, .035, .035, .035, 0.], 50_000.),
    }
    stresses = {}
    for label, (eq, bonds, repair) in stress_specs.items():
        scenario_factors = annual_factors(np.array(eq), np.array(bonds), TARGET_EQUITY)
        value_2031, gifts = grow_and_quote(start, scenario_factors, repair)
        stresses[label] = {"gift_2031": float(value_2031),
                            **{key: float(value) for key, value in gifts.items()}}

    data = {
        "base_plan": plain_operating(plan),
        "base_reserve_and_payment_schedule": operating_path(plan, 0., 0),
        "completion_comparisons": comparison,
        "fund_template_post_gift_no_clawback": timing,
        "policy_and_counterfactual_forecasts": forecast,
        "conditional_2031_quote_wealth": wealth,
        "conditional_2031_quote_tests": quote_tests,
        "pre_gift_known_operating_repair_sweep": repair_thresholds,
        "current_planning_ranges_under_yield_scenarios": by_yield_and_market,
        "quote_sensitivity_to_observed_2031_wealth": [
            {"gift_wealth": observation, **conditional_quote(observation, *central,
                quote_upper=choose_upper_bound(observation, central, up))}
            for observation in forecast["submitted_base"]["gift_2031"]
        ],
        "hypothetical_2033_interest_forgone_on_cash_backing": (
            quote["quote_lower"] * ((1.035 * (1 - FEE)) ** 2 - 1)),
        "stresses": stresses,
        "historical_five_year_replays": historical_replays(start),
        "purchasing_power_example": {
            "nt_per_usd_at_observed_2026_spot": 32.991,
            "taiwan_annual_inflation_assumed": .0233,
            "usd_translation_at_spot_of_lower_quote_nt": quote["quote_lower"] * 32.991,
            "local_buying_power_after_2yrs_pct_of_reference": .90 / 1.0233 ** 2,
            "local_buying_power_after_6yrs_pct_of_reference": .90 / 1.0233 ** 6,
            "fx_change_assumed_usd_buys_pct_fewer_nt": .10,
        },
        "seed": SEED, "paths": PATHS,
    }
    destination = ROOT / "03-modeling/output/final_report_model_2026_12_02.json"
    destination.write_text(json.dumps(data, indent=2) + "\n")
    print(destination.relative_to(ROOT))
    print(f"2028 released Gift capital ${start:,.0f}")
    print(f"Illustrative 2031 quote ${quote['quote_lower']:,.0f}–${upper:,.0f}; "
          f"whole-interval coverage {quote['whole_interval_coverage']:.1%}")


if __name__ == "__main__":
    main()
