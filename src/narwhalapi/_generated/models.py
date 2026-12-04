# Generated from spec/live/openapi.json sha256 d3642d4a0512573ce45acce5bc3c7aff784731b7adcb8f6bac79cc45c8747baf. Do not edit.
# Generated from spec/next/openapi.json sha256 d3642d4a0512573ce45acce5bc3c7aff784731b7adcb8f6bac79cc45c8747baf. Do not edit.
from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal
from typing import ClassVar, Literal, TypeAlias

from .._decode import (
    JsonValue,
    read_bool,
    read_cursor,
    read_decimal,
    read_decimal_number,
    read_int,
    read_json_value,
    read_list,
    read_object,
    read_str,
)
from .._meta import ResponseMeta


@dataclass(frozen=True, slots=True)
class _FundPrice:
    pass


@dataclass(frozen=True, slots=True)
class _FundPriceItem:
    pass


@dataclass(frozen=True, slots=True)
class _PalmoilHistory:
    pass


@dataclass(frozen=True, slots=True)
class _PalmoilObservation:
    pass


@dataclass(frozen=True, slots=True)
class _PalmoilPrice:
    pass


@dataclass(frozen=True, slots=True)
class _PalmoilSeries:
    pass


@dataclass(frozen=True, slots=True)
class _PolicyRate:
    pass


@dataclass(frozen=True, slots=True)
class _PolicyRateObservation:
    pass


@dataclass(frozen=True, slots=True)
class _SeriesPageItem:
    pass


class AgentSignupState:
    """Known values; response fields also accept future strings."""

    BLOCKED: Literal["blocked"] = "blocked"
    CLAIMED: Literal["claimed"] = "claimed"
    EXPIRED: Literal["expired"] = "expired"
    PENDING: Literal["pending"] = "pending"


class AverageWagesHistoryUnit:
    """Known values; response fields also accept future strings."""

    BALANCE: Literal["balance"] = "balance"
    CURRENCY: Literal["currency"] = "currency"
    CURRENCY_PER_HOUR: Literal["currency_per_hour"] = "currency_per_hour"
    CURRENCY_PER_MONTH: Literal["currency_per_month"] = "currency_per_month"
    CURRENCY_PER_WEEK: Literal["currency_per_week"] = "currency_per_week"
    CURRENCY_PER_YEAR: Literal["currency_per_year"] = "currency_per_year"
    INDEX: Literal["index"] = "index"
    JOB: Literal["job"] = "job"
    PERCENT: Literal["percent"] = "percent"
    PERSON: Literal["person"] = "person"


class AverageWagesLatestCalculatedItem:
    """Known values; response fields also accept future strings."""

    MONTH_OVER_MONTH: Literal["month_over_month"] = "month_over_month"
    YEAR_OVER_YEAR: Literal["year_over_year"] = "year_over_year"


class AverageWagesLatestStatus:
    """Known values; response fields also accept future strings."""

    BREAK_IN_SERIES: Literal["break_in_series"] = "break_in_series"
    BREAK_IN_SERIES_AND_DEFINITION_DIFFERS: Literal[
        "break_in_series_and_definition_differs"
    ] = "break_in_series_and_definition_differs"
    DEFINITION_DIFFERS: Literal["definition_differs"] = "definition_differs"
    ESTIMATED: Literal["estimated"] = "estimated"


class BarInterval:
    """Known values; response fields also accept future strings."""

    V15M: Literal["15m"] = "15m"
    V1D: Literal["1d"] = "1d"
    V1H: Literal["1h"] = "1h"
    V1M: Literal["1m"] = "1m"
    V4H: Literal["4h"] = "4h"
    V5M: Literal["5m"] = "5m"


class BusinessConfidenceHistorySeasonalAdjustment:
    """Known values; response fields also accept future strings."""

    CALENDAR_ADJUSTED: Literal["calendar_adjusted"] = "calendar_adjusted"
    NOT_APPLICABLE: Literal["not_applicable"] = "not_applicable"
    NOT_SEASONALLY_ADJUSTED: Literal["not_seasonally_adjusted"] = (
        "not_seasonally_adjusted"
    )
    SEASONALLY_ADJUSTED: Literal["seasonally_adjusted"] = "seasonally_adjusted"
    SEASONALLY_AND_CALENDAR_ADJUSTED: Literal["seasonally_and_calendar_adjusted"] = (
        "seasonally_and_calendar_adjusted"
    )
    UNKNOWN: Literal["unknown"] = "unknown"


class BusinessConfidenceHistoryStatistic:
    """Known values; response fields also accept future strings."""

    DIFFUSION_INDEX: Literal["diffusion_index"] = "diffusion_index"
    NET_BALANCE: Literal["net_balance"] = "net_balance"


class BusinessConfidenceSeriesUnit:
    """Known values; response fields also accept future strings."""

    BALANCE: Literal["balance"] = "balance"
    INDEX: Literal["index"] = "index"


class CalendarHolidayDateStatus:
    """Known values; response fields also accept future strings."""

    CALCULATED: Literal["calculated"] = "calculated"
    OFFICIAL: Literal["official"] = "official"


class CalendarSystem:
    """Known values; response fields also accept future strings."""

    BENGALI: Literal["bengali"] = "bengali"
    CHINESE: Literal["chinese"] = "chinese"
    HIJRI: Literal["hijri"] = "hijri"
    HINDU: Literal["hindu"] = "hindu"
    INDIAN_NATIONAL: Literal["indian_national"] = "indian_national"
    JAPANESE: Literal["japanese"] = "japanese"
    KOREAN: Literal["korean"] = "korean"
    MALAYALAM: Literal["malayalam"] = "malayalam"
    NEPALI: Literal["nepali"] = "nepali"
    ODIA: Literal["odia"] = "odia"
    PERSIAN: Literal["persian"] = "persian"
    TAMIL: Literal["tamil"] = "tamil"
    VIETNAMESE: Literal["vietnamese"] = "vietnamese"


class CapitalFlowIndicator:
    """Known values; response fields also accept future strings."""

    FOREIGN_DIRECT_INVESTMENT_NET_INFLOWS: Literal[
        "foreign_direct_investment_net_inflows"
    ] = "foreign_direct_investment_net_inflows"
    REMITTANCES_RECEIVED: Literal["remittances_received"] = "remittances_received"


class CatalogueLatestFrequency:
    """Known values; response fields also accept future strings."""

    ANNUAL: Literal["annual"] = "annual"
    DAILY: Literal["daily"] = "daily"
    MONTHLY: Literal["monthly"] = "monthly"
    QUARTERLY: Literal["quarterly"] = "quarterly"
    WEEKLY: Literal["weekly"] = "weekly"


class CatalogueLatestSeasonalAdjustment:
    """Known values; response fields also accept future strings."""

    NOT_APPLICABLE: Literal["not_applicable"] = "not_applicable"
    NOT_SEASONALLY_ADJUSTED: Literal["not_seasonally_adjusted"] = (
        "not_seasonally_adjusted"
    )
    NOT_STATED: Literal["not_stated"] = "not_stated"
    SEASONALLY_ADJUSTED: Literal["seasonally_adjusted"] = "seasonally_adjusted"


class CentralBankBalanceSheetScale:
    """Known values; response fields also accept future strings."""

    MILLIONS: Literal["millions"] = "millions"
    UNITS: Literal["units"] = "units"


class CentralBankMeetingKind:
    """Known values; response fields also accept future strings."""

    EXTRAORDINARY: Literal["extraordinary"] = "extraordinary"
    SCHEDULED: Literal["scheduled"] = "scheduled"
    UNSCHEDULED: Literal["unscheduled"] = "unscheduled"


class CommodityBenchmark:
    """Known values; response fields also accept future strings."""

    BRENT: Literal["brent"] = "brent"
    DUBAI: Literal["dubai"] = "dubai"
    URALS: Literal["urals"] = "urals"
    WTI: Literal["wti"] = "wti"


class CommodityUnit:
    """Known values; response fields also accept future strings."""

    BARREL: Literal["barrel"] = "barrel"
    GRAM: Literal["gram"] = "gram"
    KILOGRAM: Literal["kilogram"] = "kilogram"
    METRIC_TON: Literal["metric_ton"] = "metric_ton"
    POUND: Literal["pound"] = "pound"
    TROY_OUNCE: Literal["troy_ounce"] = "troy_ounce"


class CompanyFundAssetClass:
    """Known values; response fields also accept future strings."""

    CASH: Literal["cash"] = "cash"
    DEBT: Literal["debt"] = "debt"
    DERIVATIVE: Literal["derivative"] = "derivative"
    EQUITY: Literal["equity"] = "equity"
    OTHER: Literal["other"] = "other"


class CompanyFundBalanceUnit:
    """Known values; response fields also accept future strings."""

    CURRENCY: Literal["currency"] = "currency"
    PRINCIPAL: Literal["principal"] = "principal"
    SHARES: Literal["shares"] = "shares"


class CompanyFundFairValueLevel:
    """Known values; response fields also accept future strings."""

    V1: Literal["1"] = "1"
    V2: Literal["2"] = "2"
    V3: Literal["3"] = "3"


class CompanyFundPosition:
    """Known values; response fields also accept future strings."""

    LONG: Literal["long"] = "long"
    SHORT: Literal["short"] = "short"


class CompanyRelationKind:
    """Known values; response fields also accept future strings."""

    CROSS_LISTED: Literal["cross_listed"] = "cross_listed"
    PREDECESSOR: Literal["predecessor"] = "predecessor"
    SUCCESSOR: Literal["successor"] = "successor"


class CompanySearchMatch:
    """Known values; response fields also accept future strings."""

    CODE: Literal["code"] = "code"
    FORMER_CODE: Literal["former_code"] = "former_code"
    FORMER_NAME: Literal["former_name"] = "former_name"
    ID: Literal["id"] = "id"
    NAME: Literal["name"] = "name"


class CompanyStandard:
    """Known values; response fields also accept future strings."""

    IFRS: Literal["ifrs"] = "ifrs"
    J_GAAP: Literal["j_gaap"] = "j_gaap"
    JMIS: Literal["jmis"] = "jmis"
    K_GAAP: Literal["k_gaap"] = "k_gaap"
    US_GAAP: Literal["us_gaap"] = "us_gaap"


class CoreInflationCalculatedItem:
    """Known values; response fields also accept future strings."""

    MONTH_OVER_MONTH: Literal["month_over_month"] = "month_over_month"
    QUARTER_OVER_QUARTER: Literal["quarter_over_quarter"] = "quarter_over_quarter"
    YEAR_OVER_YEAR: Literal["year_over_year"] = "year_over_year"


class CostEquityRiskPremiumBasis:
    """Known values; response fields also accept future strings."""

    MODELLED: Literal["modelled"] = "modelled"
    OBSERVED: Literal["observed"] = "observed"
    TABLE: Literal["table"] = "table"


class CostEquityRiskPremiumSource:
    """Known values; response fields also accept future strings."""

    CALLER: Literal["caller"] = "caller"
    NARWHAL: Literal["narwhal"] = "narwhal"


class CostOfCapitalBeta:
    """Known values; response fields also accept future strings."""

    ADJUSTED: Literal["adjusted"] = "adjusted"
    RAW: Literal["raw"] = "raw"


class CostOfCapitalFrequency:
    """Known values; response fields also accept future strings."""

    MONTHLY: Literal["monthly"] = "monthly"
    WEEKLY: Literal["weekly"] = "weekly"


class CostOfCapitalPeriod:
    """Known values; response fields also accept future strings."""

    ANNUAL: Literal["annual"] = "annual"
    TTM: Literal["ttm"] = "ttm"


class CostOfCapitalWindow:
    """Known values; response fields also accept future strings."""

    V2Y: Literal["2y"] = "2y"
    V5Y: Literal["5y"] = "5y"


class CostOfDebtBasis:
    """Known values; response fields also accept future strings."""

    OURS: Literal["ours"] = "ours"
    TABLE: Literal["table"] = "table"


class CostRiskFreeBasis:
    """Known values; response fields also accept future strings."""

    CALLER: Literal["caller"] = "caller"
    OURS: Literal["ours"] = "ours"


class CostRiskFreeSource:
    """Known values; response fields also accept future strings."""

    CALLER: Literal["caller"] = "caller"
    YIELD_CURVE: Literal["yield_curve"] = "yield_curve"


class CostTaxRateBasis:
    """Known values; response fields also accept future strings."""

    CALLER: Literal["caller"] = "caller"
    TABLE: Literal["table"] = "table"


class CostTaxRateSource:
    """Known values; response fields also accept future strings."""

    CALLER: Literal["caller"] = "caller"
    COUNTRY_TABLE: Literal["country_table"] = "country_table"


class CpiCategoryCategory:
    """Known values; response fields also accept future strings."""

    CLOTHING: Literal["clothing"] = "clothing"
    EDUCATION: Literal["education"] = "education"
    FOOD: Literal["food"] = "food"
    HEALTH: Literal["health"] = "health"
    HOUSING_UTILITIES: Literal["housing_utilities"] = "housing_utilities"
    RECREATION_CULTURE: Literal["recreation_culture"] = "recreation_culture"
    RENT: Literal["rent"] = "rent"
    RESTAURANTS_HOTELS: Literal["restaurants_hotels"] = "restaurants_hotels"
    TRANSPORT: Literal["transport"] = "transport"


class DebtTermsCouponKind:
    """Known values; response fields also accept future strings."""

    FIXED: Literal["fixed"] = "fixed"
    FLOATING: Literal["floating"] = "floating"
    NONE: Literal["none"] = "none"
    VARIABLE: Literal["variable"] = "variable"


class DecisionRateRateSource:
    """Known values; response fields also accept future strings."""

    CARRIED_FORWARD: Literal["carried_forward"] = "carried_forward"
    STATED: Literal["stated"] = "stated"
    TABLE: Literal["table"] = "table"


class DecisionRateRole:
    """Known values; response fields also accept future strings."""

    CEILING: Literal["ceiling"] = "ceiling"
    DEPOSIT: Literal["deposit"] = "deposit"
    FLOOR: Literal["floor"] = "floor"
    LENDING: Literal["lending"] = "lending"
    MAIN: Literal["main"] = "main"
    OTHER: Literal["other"] = "other"


class DeflatorSeriesFrequency:
    """Known values; response fields also accept future strings."""

    ANNUAL: Literal["annual"] = "annual"
    QUARTERLY: Literal["quarterly"] = "quarterly"


class DeliveryFamily:
    """Known values; response fields also accept future strings."""

    ACTIVITY: Literal["activity"] = "activity"
    GDP: Literal["gdp"] = "gdp"
    HOLIDAYS: Literal["holidays"] = "holidays"
    HOUSING: Literal["housing"] = "housing"
    LABOUR: Literal["labour"] = "labour"
    MONEY: Literal["money"] = "money"
    POLICY_RATE: Literal["policy_rate"] = "policy_rate"
    PRICES: Literal["prices"] = "prices"
    PUBLIC_FINANCE: Literal["public_finance"] = "public_finance"
    SURVEY: Literal["survey"] = "survey"
    TRADE: Literal["trade"] = "trade"
    YIELD_CURVE: Literal["yield_curve"] = "yield_curve"


class DividendsCalendarEntryType:
    """Known values; response fields also accept future strings."""

    REGULAR: Literal["regular"] = "regular"
    SPECIAL: Literal["special"] = "special"


class EarningsEmployees:
    """Known values; response fields also accept future strings."""

    ALL: Literal["all"] = "all"
    HOURLY_PAID: Literal["hourly_paid"] = "hourly_paid"
    PRODUCTION_AND_NONSUPERVISORY: Literal["production_and_nonsupervisory"] = (
        "production_and_nonsupervisory"
    )


class EarningsPeriodBasis:
    """Known values; response fields also accept future strings."""

    HOURLY: Literal["hourly"] = "hourly"
    MONTHLY: Literal["monthly"] = "monthly"
    WEEKLY: Literal["weekly"] = "weekly"


class EarningsSector:
    """Known values; response fields also accept future strings."""

    MANUFACTURING: Literal["manufacturing"] = "manufacturing"
    PRIVATE: Literal["private"] = "private"
    TOTAL_ECONOMY: Literal["total_economy"] = "total_economy"


class EarningsSeriesDefinitionAggregation:
    """Known values; response fields also accept future strings."""

    CHAIN_LINKED_LASPEYRES_FIXED_INDUSTRY_WEIGHTS: Literal[
        "chain_linked_laspeyres_fixed_industry_weights"
    ] = "chain_linked_laspeyres_fixed_industry_weights"
    DIRECT_MEAN: Literal["direct_mean"] = "direct_mean"
    LASPEYRES_FIXED_EMPLOYMENT_WEIGHTS: Literal[
        "laspeyres_fixed_employment_weights"
    ] = "laspeyres_fixed_employment_weights"


class EarningsSeriesDefinitionEarningsBasis:
    """Known values; response fields also accept future strings."""

    GROSS: Literal["gross"] = "gross"
    NET: Literal["net"] = "net"


class EarningsSeriesDefinitionStatistic:
    """Known values; response fields also accept future strings."""

    FIXED_WEIGHT_WAGE_INDEX: Literal["fixed_weight_wage_index"] = (
        "fixed_weight_wage_index"
    )
    MEAN: Literal["mean"] = "mean"
    MEDIAN: Literal["median"] = "median"


class EarningsSeriesDefinitionTimeBasis:
    """Known values; response fields also accept future strings."""

    PER_EMPLOYEE: Literal["per_employee"] = "per_employee"
    PER_HOUR_WORKED: Literal["per_hour_worked"] = "per_hour_worked"
    STANDARDIZED_FULL_TIME_CONTRACT: Literal["standardized_full_time_contract"] = (
        "standardized_full_time_contract"
    )


class EarningsSeriesFrequency:
    """Known values; response fields also accept future strings."""

    ANNUAL: Literal["annual"] = "annual"
    MONTHLY: Literal["monthly"] = "monthly"
    QUARTERLY: Literal["quarterly"] = "quarterly"


class EarningsSeriesUnit:
    """Known values; response fields also accept future strings."""

    CURRENCY_PER_HOUR: Literal["currency_per_hour"] = "currency_per_hour"
    CURRENCY_PER_MONTH: Literal["currency_per_month"] = "currency_per_month"
    CURRENCY_PER_WEEK: Literal["currency_per_week"] = "currency_per_week"
    CURRENCY_PER_YEAR: Literal["currency_per_year"] = "currency_per_year"
    INDEX: Literal["index"] = "index"


class EconomicFamily:
    """Known values; response fields also accept future strings."""

    ACTIVITY: Literal["activity"] = "activity"
    GDP: Literal["gdp"] = "gdp"
    HOUSING: Literal["housing"] = "housing"
    LABOUR: Literal["labour"] = "labour"
    MONEY: Literal["money"] = "money"
    POLICY_RATE: Literal["policy_rate"] = "policy_rate"
    PRICES: Literal["prices"] = "prices"
    PUBLIC_FINANCE: Literal["public_finance"] = "public_finance"
    SURVEY: Literal["survey"] = "survey"
    TRADE: Literal["trade"] = "trade"
    YIELD_CURVE: Literal["yield_curve"] = "yield_curve"


class EconomicReleaseDetailImportance:
    """Known values; response fields also accept future strings."""

    HIGH: Literal["high"] = "high"
    LOW: Literal["low"] = "low"
    MEDIUM: Literal["medium"] = "medium"


class EconomicReleaseDetailPublication:
    """Known values; response fields also accept future strings."""

    ASSUMED: Literal["assumed"] = "assumed"
    CONFIRMED: Literal["confirmed"] = "confirmed"


class EconomicReleaseIndicatorScale:
    """Known values; response fields also accept future strings."""

    BILLIONS: Literal["billions"] = "billions"
    HUNDRED_MILLIONS: Literal["hundred_millions"] = "hundred_millions"
    MILLIONS: Literal["millions"] = "millions"
    THOUSANDS: Literal["thousands"] = "thousands"
    UNITS: Literal["units"] = "units"


class EconomicReleaseIndicatorSeasonalAdjustment:
    """Known values; response fields also accept future strings."""

    NOT_SEASONALLY_ADJUSTED: Literal["not_seasonally_adjusted"] = (
        "not_seasonally_adjusted"
    )
    SEASONALLY_ADJUSTED: Literal["seasonally_adjusted"] = "seasonally_adjusted"


class EconomicReleaseIndicatorTransformation:
    """Known values; response fields also accept future strings."""

    CHANGE: Literal["change"] = "change"
    LEVEL: Literal["level"] = "level"
    MONTH_OVER_MONTH: Literal["month_over_month"] = "month_over_month"
    QUARTER_OVER_QUARTER: Literal["quarter_over_quarter"] = "quarter_over_quarter"
    THREE_MONTH_ON_THREE_MONTH: Literal["three_month_on_three_month"] = (
        "three_month_on_three_month"
    )
    YEAR_OVER_YEAR: Literal["year_over_year"] = "year_over_year"


class EconomicReleaseIndicatorValueStatus:
    """Known values; response fields also accept future strings."""

    AVAILABLE: Literal["available"] = "available"
    NOT_RELEASED: Literal["not_released"] = "not_released"
    PENDING_CAPTURE: Literal["pending_capture"] = "pending_capture"
    UNAVAILABLE: Literal["unavailable"] = "unavailable"


class EconomicReleaseSchedulePrecision:
    """Known values; response fields also accept future strings."""

    DATE: Literal["date"] = "date"
    DEADLINE: Literal["deadline"] = "deadline"
    ESTIMATED_RANGE: Literal["estimated_range"] = "estimated_range"
    EXACT: Literal["exact"] = "exact"
    UNKNOWN: Literal["unknown"] = "unknown"


class EconomicReleaseScheduleTimeBasis:
    """Known values; response fields also accept future strings."""

    CALENDAR: Literal["calendar"] = "calendar"
    STANDARD_TIME: Literal["standard_time"] = "standard_time"


class EconomicReleaseValueValueStatus:
    """Known values; response fields also accept future strings."""

    PENDING_CAPTURE: Literal["pending_capture"] = "pending_capture"
    UNAVAILABLE: Literal["unavailable"] = "unavailable"


class EconomicsListSeriesFamily:
    """Known values; response fields also accept future strings."""

    AVERAGE_WAGES: Literal["average-wages"] = "average-wages"
    BUSINESS_CONFIDENCE: Literal["business-confidence"] = "business-confidence"
    CONSUMER_CONFIDENCE: Literal["consumer-confidence"] = "consumer-confidence"
    CURRENT_ACCOUNT: Literal["current-account"] = "current-account"
    EMPLOYMENT: Literal["employment"] = "employment"
    GDP_DEFLATOR: Literal["gdp-deflator"] = "gdp-deflator"
    GOVERNMENT_CONSUMPTION: Literal["government-consumption"] = "government-consumption"
    GROSS_FIXED_CAPITAL_FORMATION: Literal["gross-fixed-capital-formation"] = (
        "gross-fixed-capital-formation"
    )
    HARMONISED_INFLATION: Literal["harmonised-inflation"] = "harmonised-inflation"
    HOUSEHOLD_CONSUMPTION: Literal["household-consumption"] = "household-consumption"
    INDUSTRIAL_PRODUCTION: Literal["industrial-production"] = "industrial-production"
    MONEY_SUPPLY: Literal["money-supply"] = "money-supply"
    PRODUCER_PRICES: Literal["producer-prices"] = "producer-prices"
    PROPERTY_PRICES: Literal["property-prices"] = "property-prices"
    REAL_GDP: Literal["real-gdp"] = "real-gdp"
    RETAIL_SALES: Literal["retail-sales"] = "retail-sales"


class EffectiveRateBasket:
    """Known values; response fields also accept future strings."""

    BROAD: Literal["broad"] = "broad"
    NARROW: Literal["narrow"] = "narrow"


class EffectiveRateFrequency:
    """Known values; response fields also accept future strings."""

    DAILY: Literal["daily"] = "daily"
    MONTHLY: Literal["monthly"] = "monthly"


class EffectiveRateType:
    """Known values; response fields also accept future strings."""

    NOMINAL: Literal["nominal"] = "nominal"
    REAL: Literal["real"] = "real"


class EmploymentCalculatedItem:
    """Known values; response fields also accept future strings."""

    EMPLOYMENT_CHANGE: Literal["employment_change"] = "employment_change"
    EMPLOYMENT_YEAR_OVER_YEAR: Literal["employment_year_over_year"] = (
        "employment_year_over_year"
    )


class EmploymentDefinitionEmploymentBasis:
    """Known values; response fields also accept future strings."""

    EMPLOYED_PERSONS: Literal["employed_persons"] = "employed_persons"
    PAYROLL_JOBS: Literal["payroll_jobs"] = "payroll_jobs"


class EmploymentDefinitionSurveyBasis:
    """Known values; response fields also accept future strings."""

    ADMINISTRATIVE: Literal["administrative"] = "administrative"
    ESTABLISHMENT: Literal["establishment"] = "establishment"
    HOUSEHOLD: Literal["household"] = "household"


class EmploymentDefinitionTimeBasis:
    """Known values; response fields also accept future strings."""

    PERIOD_AVERAGE_STOCK: Literal["period_average_stock"] = "period_average_stock"
    PERIOD_END_STOCK: Literal["period_end_stock"] = "period_end_stock"
    REFERENCE_WEEK_STOCK: Literal["reference_week_stock"] = "reference_week_stock"


class EmploymentSeriesUnit:
    """Known values; response fields also accept future strings."""

    JOB: Literal["job"] = "job"
    PERSON: Literal["person"] = "person"


class EquitiesGetShortInterestHistoryDataset:
    """Known values; response fields also accept future strings."""

    FAILS_TO_DELIVER: Literal["fails_to_deliver"] = "fails_to_deliver"
    SHORT_INTEREST: Literal["short_interest"] = "short_interest"
    SHORT_VOLUME: Literal["short_volume"] = "short_volume"


class EquitiesGetTechnicalsFunction:
    """Known values; response fields also accept future strings."""

    ADX: Literal["adx"] = "adx"
    ATR: Literal["atr"] = "atr"
    BBANDS: Literal["bbands"] = "bbands"
    CCI: Literal["cci"] = "cci"
    DMI: Literal["dmi"] = "dmi"
    EMA: Literal["ema"] = "ema"
    MACD: Literal["macd"] = "macd"
    RSI: Literal["rsi"] = "rsi"
    SAR: Literal["sar"] = "sar"
    SMA: Literal["sma"] = "sma"
    STOCHASTIC: Literal["stochastic"] = "stochastic"
    STOCHRSI: Literal["stochrsi"] = "stochrsi"
    WMA: Literal["wma"] = "wma"


class EquityDividendsFrequency:
    """Known values; response fields also accept future strings."""

    ANNUAL: Literal["annual"] = "annual"
    IRREGULAR: Literal["irregular"] = "irregular"
    MONTHLY: Literal["monthly"] = "monthly"
    QUARTERLY: Literal["quarterly"] = "quarterly"
    SEMIANNUAL: Literal["semiannual"] = "semiannual"


class EquityEarningTime:
    """Known values; response fields also accept future strings."""

    AFTER_CLOSE: Literal["after_close"] = "after_close"
    BEFORE_OPEN: Literal["before_open"] = "before_open"
    DURING: Literal["during"] = "during"


class EquityMarketSession:
    """Known values; response fields also accept future strings."""

    CLOSED: Literal["closed"] = "closed"
    OPEN: Literal["open"] = "open"
    POST: Literal["post"] = "post"
    PRE: Literal["pre"] = "pre"


class EquityProfileStatus:
    """Known values; response fields also accept future strings."""

    ACTIVE: Literal["active"] = "active"
    DELISTED: Literal["delisted"] = "delisted"


class EquityShortHistoryDataset:
    """Known values; response fields also accept future strings."""

    FAILS_TO_DELIVER: Literal["fails_to_deliver"] = "fails_to_deliver"
    SHORT_VOLUME: Literal["short_volume"] = "short_volume"


class EquityShortHistorySource:
    """Known values; response fields also accept future strings."""

    FINRA_EQUITY_SHORT_INTEREST: Literal["FINRA Equity Short Interest"] = (
        "FINRA Equity Short Interest"
    )
    FINRA_REG_SHO_DAILY_SHORT_SALE_VOLUME: Literal[
        "FINRA Reg SHO Daily Short Sale Volume"
    ] = "FINRA Reg SHO Daily Short Sale Volume"
    SEC_FAILS_TO_DELIVER_DATA: Literal["SEC Fails-to-Deliver Data"] = (
        "SEC Fails-to-Deliver Data"
    )


class EquityType:
    """Known values; response fields also accept future strings."""

    CLOSED_END_FUND: Literal["closed_end_fund"] = "closed_end_fund"
    COMMON_STOCK: Literal["common_stock"] = "common_stock"
    DEPOSITARY_RECEIPT: Literal["depositary_receipt"] = "depositary_receipt"
    OTHER: Literal["other"] = "other"
    PREFERRED_STOCK: Literal["preferred_stock"] = "preferred_stock"
    REIT: Literal["reit"] = "reit"
    RIGHT: Literal["right"] = "right"
    UNIT: Literal["unit"] = "unit"
    WARRANT: Literal["warrant"] = "warrant"


class ExchangeClosureDayType:
    """Known values; response fields also accept future strings."""

    EARLY_CLOSE: Literal["early_close"] = "early_close"
    FULL: Literal["full"] = "full"
    LATE_OPEN: Literal["late_open"] = "late_open"


class ExchangeClosureStatus:
    """Known values; response fields also accept future strings."""

    CONFIRMED: Literal["confirmed"] = "confirmed"
    PROVISIONAL: Literal["provisional"] = "provisional"


class ExchangeOpenState:
    """Known values; response fields also accept future strings."""

    CLOSED: Literal["closed"] = "closed"
    OPEN: Literal["open"] = "open"


class ExchangeSessionDaysItem:
    """Known values; response fields also accept future strings."""

    FRI: Literal["fri"] = "fri"
    MON: Literal["mon"] = "mon"
    SAT: Literal["sat"] = "sat"
    SUN: Literal["sun"] = "sun"
    THU: Literal["thu"] = "thu"
    TUE: Literal["tue"] = "tue"
    WED: Literal["wed"] = "wed"


class ExchangeSessionPhase:
    """Known values; response fields also accept future strings."""

    AFTER_HOURS: Literal["after_hours"] = "after_hours"
    PRE_MARKET: Literal["pre_market"] = "pre_market"
    REGULAR: Literal["regular"] = "regular"


class ExchangeStatusAnswerDayType:
    """Known values; response fields also accept future strings."""

    EARLY_CLOSE: Literal["early_close"] = "early_close"
    FULL: Literal["full"] = "full"
    LATE_OPEN: Literal["late_open"] = "late_open"
    REGULAR: Literal["regular"] = "regular"


class ExchangeStatusAnswerHolidayCalendar:
    """Known values; response fields also accept future strings."""

    NOT_PUBLISHED: Literal["not_published"] = "not_published"
    PUBLISHED: Literal["published"] = "published"


class ExchangeStatusAnswerReason:
    """Known values; response fields also accept future strings."""

    AFTER_CLOSE: Literal["after_close"] = "after_close"
    BEFORE_OPEN: Literal["before_open"] = "before_open"
    HOLIDAY: Literal["holiday"] = "holiday"
    LUNCH: Literal["lunch"] = "lunch"
    WEEKEND: Literal["weekend"] = "weekend"


class ExtremeObservation:
    """Known values; response fields also accept future strings."""

    ANY_RELEASE: Literal["any_release"] = "any_release"
    ANY_TRADE: Literal["any_trade"] = "any_trade"
    CLOSE: Literal["close"] = "close"


class FedProjectionVariable:
    """Known values; response fields also accept future strings."""

    CORE_PCE_INFLATION: Literal["core_pce_inflation"] = "core_pce_inflation"
    FEDERAL_FUNDS_RATE: Literal["federal_funds_rate"] = "federal_funds_rate"
    PCE_INFLATION: Literal["pce_inflation"] = "pce_inflation"
    REAL_GDP_GROWTH: Literal["real_gdp_growth"] = "real_gdp_growth"
    UNEMPLOYMENT_RATE: Literal["unemployment_rate"] = "unemployment_rate"


class FinancialStatement:
    """Known values; response fields also accept future strings."""

    BALANCE: Literal["balance"] = "balance"
    CASH_FLOW: Literal["cash_flow"] = "cash_flow"
    INCOME: Literal["income"] = "income"
    OTHER: Literal["other"] = "other"
    PER_SHARE: Literal["per_share"] = "per_share"
    SHARES: Literal["shares"] = "shares"


class FinancialsBasis:
    """Known values; response fields also accept future strings."""

    CONSOLIDATED: Literal["consolidated"] = "consolidated"
    STANDALONE: Literal["standalone"] = "standalone"


class FinancialsPeriod:
    """Known values; response fields also accept future strings."""

    ANNUAL: Literal["annual"] = "annual"
    QUARTERLY: Literal["quarterly"] = "quarterly"
    SEMIANNUAL: Literal["semiannual"] = "semiannual"
    TTM: Literal["ttm"] = "ttm"


class FinancialsVersion:
    """Known values; response fields also accept future strings."""

    FIRST_REPORTED: Literal["first_reported"] = "first_reported"
    LATEST: Literal["latest"] = "latest"


class ForecastIndicator:
    """Known values; response fields also accept future strings."""

    CURRENT_ACCOUNT_GDP: Literal["current_account_gdp"] = "current_account_gdp"
    GDP_GROWTH: Literal["gdp_growth"] = "gdp_growth"
    GDP_USD: Literal["gdp_usd"] = "gdp_usd"
    GOVERNMENT_BALANCE_GDP: Literal["government_balance_gdp"] = "government_balance_gdp"
    GOVERNMENT_DEBT_GDP: Literal["government_debt_gdp"] = "government_debt_gdp"
    INFLATION: Literal["inflation"] = "inflation"
    INFLATION_END_OF_PERIOD: Literal["inflation_end_of_period"] = (
        "inflation_end_of_period"
    )
    UNEMPLOYMENT: Literal["unemployment"] = "unemployment"


class FundDistributionKind:
    """Known values; response fields also accept future strings."""

    CAPITAL_GAIN: Literal["capital_gain"] = "capital_gain"
    INCOME: Literal["income"] = "income"


class FundRegistrationCategoriesItem:
    """Known values; response fields also accept future strings."""

    FUND_OF_FUNDS: Literal["fund_of_funds"] = "fund_of_funds"
    INDEX: Literal["index"] = "index"
    INTERVAL: Literal["interval"] = "interval"
    MONEY_MARKET: Literal["money_market"] = "money_market"
    TARGET_DATE: Literal["target_date"] = "target_date"


class FundType:
    """Known values; response fields also accept future strings."""

    ETF: Literal["etf"] = "etf"
    MUTUAL_FUND: Literal["mutual_fund"] = "mutual_fund"


class GdpGrowthAnnualization:
    """Known values; response fields also accept future strings."""

    ANNUALIZED: Literal["annualized"] = "annualized"
    NOT_ANNUALIZED: Literal["not_annualized"] = "not_annualized"


class GdpGrowthCalculatedItem:
    """Known values; response fields also accept future strings."""

    QUARTER_OVER_QUARTER: Literal["quarter_over_quarter"] = "quarter_over_quarter"
    YEAR_OVER_YEAR: Literal["year_over_year"] = "year_over_year"
    YEAR_TO_DATE: Literal["year_to_date"] = "year_to_date"


class GdpGrowthQuarterOverQuarterSeasonalAdjustment:
    """Known values; response fields also accept future strings."""

    CALENDAR_ADJUSTED: Literal["calendar_adjusted"] = "calendar_adjusted"
    NOT_SEASONALLY_ADJUSTED: Literal["not_seasonally_adjusted"] = (
        "not_seasonally_adjusted"
    )
    NOT_STATED: Literal["not_stated"] = "not_stated"
    SEASONALLY_ADJUSTED: Literal["seasonally_adjusted"] = "seasonally_adjusted"
    TREND: Literal["trend"] = "trend"


class GdpGrowthSeasonalAdjustment:
    """Known values; response fields also accept future strings."""

    CALENDAR_ADJUSTED: Literal["calendar_adjusted"] = "calendar_adjusted"
    MIXED: Literal["mixed"] = "mixed"
    NOT_SEASONALLY_ADJUSTED: Literal["not_seasonally_adjusted"] = (
        "not_seasonally_adjusted"
    )
    NOT_STATED: Literal["not_stated"] = "not_stated"
    SEASONALLY_ADJUSTED: Literal["seasonally_adjusted"] = "seasonally_adjusted"
    TREND: Literal["trend"] = "trend"


class GdpPriceBasis:
    """Known values; response fields also accept future strings."""

    CONSTANT: Literal["constant"] = "constant"
    CURRENT: Literal["current"] = "current"


class GdpSeasonalAdjustment:
    """Known values; response fields also accept future strings."""

    CALENDAR_ADJUSTED: Literal["calendar_adjusted"] = "calendar_adjusted"
    NOT_SEASONALLY_ADJUSTED: Literal["not_seasonally_adjusted"] = (
        "not_seasonally_adjusted"
    )
    SEASONALLY_ADJUSTED: Literal["seasonally_adjusted"] = "seasonally_adjusted"
    TREND: Literal["trend"] = "trend"


class GovernmentConsumptionHistoryPriceBasis:
    """Known values; response fields also accept future strings."""

    CHAIN_LINKED: Literal["chain_linked"] = "chain_linked"
    CONSTANT: Literal["constant"] = "constant"
    CURRENT: Literal["current"] = "current"


class GovernmentDefinitionGovernmentScope:
    """Known values; response fields also accept future strings."""

    CENTRAL_GOVERNMENT: Literal["central_government"] = "central_government"
    GENERAL_GOVERNMENT: Literal["general_government"] = "general_government"


class GovernmentFinanceIndicator:
    """Known values; response fields also accept future strings."""

    GOVERNMENT_BALANCE_GDP: Literal["government_balance_gdp"] = "government_balance_gdp"
    GOVERNMENT_DEBT_GDP: Literal["government_debt_gdp"] = "government_debt_gdp"


class GovernmentFinanceKind:
    """Known values; response fields also accept future strings."""

    ACTUAL: Literal["actual"] = "actual"
    FORECAST: Literal["forecast"] = "forecast"


class HarmonisedDefinitionMeasure:
    """Known values; response fields also accept future strings."""

    LEVEL: Literal["level"] = "level"
    YEAR_OVER_YEAR: Literal["year_over_year"] = "year_over_year"


class HarmonisedInflationSeriesUnit:
    """Known values; response fields also accept future strings."""

    INDEX: Literal["index"] = "index"
    PERCENT: Literal["percent"] = "percent"


class HijriOfficialSource:
    """Known values; response fields also accept future strings."""

    DAR_AL_IFTA: Literal["dar_al_ifta"] = "dar_al_ifta"
    DIYANET: Literal["diyanet"] = "diyanet"
    JAKIM: Literal["jakim"] = "jakim"
    KEMENAG_ISBAT: Literal["kemenag_isbat"] = "kemenag_isbat"
    KEMENAG_TABLE: Literal["kemenag_table"] = "kemenag_table"
    RUET_E_HILAL: Literal["ruet_e_hilal"] = "ruet_e_hilal"
    SA_SUPREME_COURT: Literal["sa_supreme_court"] = "sa_supreme_court"
    UMM_AL_QURA_CIVIL: Literal["umm_al_qura_civil"] = "umm_al_qura_civil"


class HijriOfficialStatus:
    """Known values; response fields also accept future strings."""

    ANNOUNCED: Literal["announced"] = "announced"
    CALCULATED: Literal["calculated"] = "calculated"
    PUBLISHED: Literal["published"] = "published"


class HinduEra:
    """Known values; response fields also accept future strings."""

    SHAKA: Literal["shaka"] = "shaka"
    VIKRAM: Literal["vikram"] = "vikram"


class HinduMonthKey:
    """Known values; response fields also accept future strings."""

    ASHADHA: Literal["ashadha"] = "ashadha"
    ASHWINA: Literal["ashwina"] = "ashwina"
    BHADRAPADA: Literal["bhadrapada"] = "bhadrapada"
    CHAITRA: Literal["chaitra"] = "chaitra"
    JYESHTHA: Literal["jyeshtha"] = "jyeshtha"
    KARTIKA: Literal["kartika"] = "kartika"
    MAGHA: Literal["magha"] = "magha"
    MARGASHIRSHA: Literal["margashirsha"] = "margashirsha"
    PAUSHA: Literal["pausha"] = "pausha"
    PHALGUNA: Literal["phalguna"] = "phalguna"
    SHRAVANA: Literal["shravana"] = "shravana"
    VAISHAKHA: Literal["vaishakha"] = "vaishakha"


class HinduPaksha:
    """Known values; response fields also accept future strings."""

    KRISHNA: Literal["krishna"] = "krishna"
    SHUKLA: Literal["shukla"] = "shukla"


class HinduScheme:
    """Known values; response fields also accept future strings."""

    AMANTA: Literal["amanta"] = "amanta"
    PURNIMANTA: Literal["purnimanta"] = "purnimanta"


class HolidayScope:
    """Known values; response fields also accept future strings."""

    BANK: Literal["bank"] = "bank"
    CENTRAL_GOVERNMENT: Literal["central_government"] = "central_government"
    COLLECTIVE_LEAVE: Literal["collective_leave"] = "collective_leave"
    FEDERAL_GOVERNMENT: Literal["federal_government"] = "federal_government"
    NATIONAL_PUBLIC: Literal["national_public"] = "national_public"
    PRIVATE_SECTOR: Literal["private_sector"] = "private_sector"
    PUBLIC_SECTOR: Literal["public_sector"] = "public_sector"
    REGIONAL_PUBLIC: Literal["regional_public"] = "regional_public"


class HouseholdConsumptionHistoryHouseholdScope:
    """Known values; response fields also accept future strings."""

    HOUSEHOLDS_AND_NPISH: Literal["households_and_npish"] = "households_and_npish"
    HOUSEHOLDS_ONLY: Literal["households_only"] = "households_only"


class HsCodeDetailEdition:
    """Known values; response fields also accept future strings."""

    V2007: Literal["2007"] = "2007"
    V2012: Literal["2012"] = "2012"
    V2017: Literal["2017"] = "2017"
    V2022: Literal["2022"] = "2022"


class IndicatorUnit:
    """Known values; response fields also accept future strings."""

    BALANCE: Literal["balance"] = "balance"
    CURRENCY: Literal["currency"] = "currency"
    INDEX: Literal["index"] = "index"
    PERCENT: Literal["percent"] = "percent"
    RATIO: Literal["ratio"] = "ratio"
    THOUSANDS: Literal["thousands"] = "thousands"


class IndustrialDefinitionIndustryScope:
    """Known values; response fields also accept future strings."""

    MANUFACTURING: Literal["manufacturing"] = "manufacturing"
    OTHER_OFFICIAL: Literal["other_official"] = "other_official"
    TOTAL_INDUSTRY: Literal["total_industry"] = "total_industry"


class InflationCalculatedItem:
    """Known values; response fields also accept future strings."""

    MONTH_OVER_MONTH: Literal["month_over_month"] = "month_over_month"
    QUARTER_OVER_QUARTER: Literal["quarter_over_quarter"] = "quarter_over_quarter"
    YEAR_OVER_YEAR: Literal["year_over_year"] = "year_over_year"
    YEAR_TO_DATE: Literal["year_to_date"] = "year_to_date"


class InflationExpectationKind:
    """Known values; response fields also accept future strings."""

    BREAKEVEN: Literal["breakeven"] = "breakeven"
    FORWARD: Literal["forward"] = "forward"
    SURVEY: Literal["survey"] = "survey"


class InflationExpectationMeasure:
    """Known values; response fields also accept future strings."""

    BREAKEVEN_10Y: Literal["breakeven_10y"] = "breakeven_10y"
    BREAKEVEN_5Y: Literal["breakeven_5y"] = "breakeven_5y"
    FORWARD_5Y5Y: Literal["forward_5y5y"] = "forward_5y5y"
    SURVEY_1Y: Literal["survey_1y"] = "survey_1y"
    SURVEY_3Y: Literal["survey_3y"] = "survey_3y"
    SURVEY_5Y: Literal["survey_5y"] = "survey_5y"


class Language:
    """Known values; response fields also accept future strings."""

    EN: Literal["en"] = "en"
    ORIGINAL: Literal["original"] = "original"


class ListedSecurityType:
    """Known values; response fields also accept future strings."""

    CLOSED_END_FUND: Literal["closed_end_fund"] = "closed_end_fund"
    COMMON_STOCK: Literal["common_stock"] = "common_stock"
    DEPOSITARY_RECEIPT: Literal["depositary_receipt"] = "depositary_receipt"
    ETF: Literal["etf"] = "etf"
    OTHER: Literal["other"] = "other"
    PREFERRED_STOCK: Literal["preferred_stock"] = "preferred_stock"
    REIT: Literal["reit"] = "reit"
    RIGHT: Literal["right"] = "right"
    UNIT: Literal["unit"] = "unit"
    WARRANT: Literal["warrant"] = "warrant"


class MarketBarInterval:
    """Known values; response fields also accept future strings."""

    V15M: Literal["15m"] = "15m"
    V1D: Literal["1d"] = "1d"
    V1H: Literal["1h"] = "1h"
    V1M: Literal["1m"] = "1m"
    V1MO: Literal["1mo"] = "1mo"
    V1W: Literal["1w"] = "1w"
    V5M: Literal["5m"] = "5m"


class MarketPriceErrorCode:
    """Known values; response fields also accept future strings."""

    NOT_COVERED: Literal["not_covered"] = "not_covered"
    NOT_FOUND: Literal["not_found"] = "not_found"
    UPSTREAM_BUSY: Literal["upstream_busy"] = "upstream_busy"


class MarketSession:
    """Known values; response fields also accept future strings."""

    INTERBANK_CLOSED: Literal["interbank_closed"] = "interbank_closed"
    OPEN: Literal["open"] = "open"
    WEEKEND: Literal["weekend"] = "weekend"


class MoversDirection:
    """Known values; response fields also accept future strings."""

    ACTIVE: Literal["active"] = "active"
    GAINERS: Literal["gainers"] = "gainers"
    LOSERS: Literal["losers"] = "losers"


class PalmoilFrequency:
    """Known values; response fields also accept future strings."""

    DAILY: Literal["daily"] = "daily"
    FORTNIGHTLY: Literal["fortnightly"] = "fortnightly"
    IRREGULAR: Literal["irregular"] = "irregular"
    MONTHLY: Literal["monthly"] = "monthly"
    WEEKLY: Literal["weekly"] = "weekly"


class PalmoilPeriodType:
    """Known values; response fields also accept future strings."""

    EFFECTIVE: Literal["effective"] = "effective"
    OBSERVATION: Literal["observation"] = "observation"


class PalmoilPriceType:
    """Known values; response fields also accept future strings."""

    GOVERNMENT_REFERENCE: Literal["government_reference"] = "government_reference"
    MARKET_AVERAGE: Literal["market_average"] = "market_average"
    OFFICIAL_PURCHASE_SCHEDULE: Literal["official_purchase_schedule"] = (
        "official_purchase_schedule"
    )


class PalmoilProduct:
    """Known values; response fields also accept future strings."""

    CPO: Literal["cpo"] = "cpo"
    FFB: Literal["ffb"] = "ffb"


class PalmoilScalarPriceType:
    """Known values; response fields also accept future strings."""

    GOVERNMENT_REFERENCE: Literal["government_reference"] = "government_reference"
    MARKET_AVERAGE: Literal["market_average"] = "market_average"


class PalmoilScalarSeriesStatus:
    """Known values; response fields also accept future strings."""

    ACTIVE: Literal["active"] = "active"
    DISCONTINUED: Literal["discontinued"] = "discontinued"


class PalmoilScalarUnit:
    """Known values; response fields also accept future strings."""

    METRIC_TON: Literal["metric_ton"] = "metric_ton"
    ONE_PERCENT_OER: Literal["one_percent_oer"] = "one_percent_oer"


class PhysicalCategory:
    """Known values; response fields also accept future strings."""

    EMISSIONS: Literal["emissions"] = "emissions"
    ENERGY: Literal["energy"] = "energy"
    FERTILIZERS: Literal["fertilizers"] = "fertilizers"
    FORESTRY: Literal["forestry"] = "forestry"
    GRAINS: Literal["grains"] = "grains"
    LIVESTOCK_DAIRY: Literal["livestock-dairy"] = "livestock-dairy"
    METALS: Literal["metals"] = "metals"
    OILS_OILSEEDS: Literal["oils-oilseeds"] = "oils-oilseeds"
    SOFTS: Literal["softs"] = "softs"


class PhysicalFrequency:
    """Known values; response fields also accept future strings."""

    ANNUAL: Literal["annual"] = "annual"
    DAILY: Literal["daily"] = "daily"
    INTRADAY: Literal["intraday"] = "intraday"
    IRREGULAR: Literal["irregular"] = "irregular"
    MONTHLY: Literal["monthly"] = "monthly"
    QUARTERLY: Literal["quarterly"] = "quarterly"
    SEMIANNUAL: Literal["semiannual"] = "semiannual"
    THREE_TIMES_MONTHLY: Literal["three_times_monthly"] = "three_times_monthly"
    TWICE_MONTHLY: Literal["twice_monthly"] = "twice_monthly"
    WEEKLY: Literal["weekly"] = "weekly"


class PhysicalPriceType:
    """Known values; response fields also accept future strings."""

    AUCTION_CLEARING: Literal["auction_clearing"] = "auction_clearing"
    EXPORT_UNIT_VALUE: Literal["export_unit_value"] = "export_unit_value"
    FARMGATE_AVERAGE: Literal["farmgate_average"] = "farmgate_average"
    GOVERNMENT_REFERENCE: Literal["government_reference"] = "government_reference"
    IMPORT_UNIT_VALUE: Literal["import_unit_value"] = "import_unit_value"
    INTERNATIONAL_BENCHMARK: Literal["international_benchmark"] = (
        "international_benchmark"
    )
    MARKET_AVERAGE: Literal["market_average"] = "market_average"
    OFFICIAL_BUY: Literal["official_buy"] = "official_buy"
    OFFICIAL_REFERENCE_RATE: Literal["official_reference_rate"] = (
        "official_reference_rate"
    )
    OFFICIAL_SELL: Literal["official_sell"] = "official_sell"
    REGULATED_AVERAGE: Literal["regulated_average"] = "regulated_average"
    RETAIL_AVERAGE: Literal["retail_average"] = "retail_average"
    RETAIL_BUY: Literal["retail_buy"] = "retail_buy"
    RETAIL_SELL: Literal["retail_sell"] = "retail_sell"
    WHOLESALE_AVERAGE: Literal["wholesale_average"] = "wholesale_average"


class PointPolicyRateQualifier:
    """Known values; response fields also accept future strings."""

    AROUND: Literal["around"] = "around"
    EXACT: Literal["exact"] = "exact"


class PositionsHistoryReport:
    """Known values; response fields also accept future strings."""

    DISAGGREGATED: Literal["disaggregated"] = "disaggregated"
    FINANCIAL: Literal["financial"] = "financial"
    LEGACY: Literal["legacy"] = "legacy"


class PredictionAccuracyLeadLead:
    """Known values; response fields also accept future strings."""

    V1D: Literal["1d"] = "1d"
    V1H: Literal["1h"] = "1h"
    V7D: Literal["7d"] = "7d"


class PredictionAccuracyLeadReason:
    """Known values; response fields also accept future strings."""

    SHAPE_NOT_MEASURED: Literal["shape_not_measured"] = "shape_not_measured"
    TOO_FEW_EVENTS: Literal["too_few_events"] = "too_few_events"


class PredictionAccuracyMeasure:
    """Known values; response fields also accept future strings."""

    FAVOURITE_WON: Literal["favourite_won"] = "favourite_won"
    MEDIAN_ERROR: Literal["median_error"] = "median_error"


class PredictionEventStatus:
    """Known values; response fields also accept future strings."""

    CLOSED: Literal["closed"] = "closed"
    SETTLED: Literal["settled"] = "settled"
    TRADING: Literal["trading"] = "trading"
    UPCOMING: Literal["upcoming"] = "upcoming"
    VOID: Literal["void"] = "void"


class PredictionShape:
    """Known values; response fields also accept future strings."""

    BINARY: Literal["binary"] = "binary"
    CATEGORICAL: Literal["categorical"] = "categorical"
    EXTREME: Literal["extreme"] = "extreme"
    SCALAR: Literal["scalar"] = "scalar"
    SET: Literal["set"] = "set"
    TIMING: Literal["timing"] = "timing"


class PredictionVenueSettlement:
    """Known values; response fields also accept future strings."""

    SETTLED: Literal["settled"] = "settled"
    VOID: Literal["void"] = "void"


class PredictionWebhookStatus:
    """Known values; response fields also accept future strings."""

    CLOSED: Literal["closed"] = "closed"
    SETTLED: Literal["settled"] = "settled"
    VOID: Literal["void"] = "void"


class ProducerArrangement:
    """Known values; response fields also accept future strings."""

    PURCHASE_AGREEMENT: Literal["purchase_agreement"] = "purchase_agreement"
    SUPPORTED_SCHEME: Literal["supported_scheme"] = "supported_scheme"


class ProducerPricesDefinitionMarket:
    """Known values; response fields also accept future strings."""

    DOMESTIC: Literal["domestic"] = "domestic"
    NON_DOMESTIC: Literal["non_domestic"] = "non_domestic"
    TOTAL: Literal["total"] = "total"


class PropertyDefinitionMeasure:
    """Known values; response fields also accept future strings."""

    LEVEL: Literal["level"] = "level"
    QUARTER_OVER_QUARTER: Literal["quarter_over_quarter"] = "quarter_over_quarter"
    YEAR_OVER_YEAR: Literal["year_over_year"] = "year_over_year"


class PropertyDefinitionPropertyType:
    """Known values; response fields also accept future strings."""

    COMMERCIAL: Literal["commercial"] = "commercial"
    RESIDENTIAL: Literal["residential"] = "residential"


class RateCoverageStatus:
    """Known values; response fields also accept future strings."""

    COVERED: Literal["covered"] = "covered"
    FOLLOWS: Literal["follows"] = "follows"
    NO_POLICY_RATE: Literal["no_policy_rate"] = "no_policy_rate"
    NOT_COVERED: Literal["not_covered"] = "not_covered"


class RateDecisionAction:
    """Known values; response fields also accept future strings."""

    CUT: Literal["cut"] = "cut"
    HIKE: Literal["hike"] = "hike"
    HOLD: Literal["hold"] = "hold"


class RateDecisionDateBasis:
    """Known values; response fields also accept future strings."""

    DECISION: Literal["decision"] = "decision"
    EFFECTIVE: Literal["effective"] = "effective"
    READ: Literal["read"] = "read"


class RateDecisionDecisionBasis:
    """Known values; response fields also accept future strings."""

    ALIGNMENT_NOTICE: Literal["alignment_notice"] = "alignment_notice"
    COMMITTEE: Literal["committee"] = "committee"
    FIXING: Literal["fixing"] = "fixing"
    FORMULA: Literal["formula"] = "formula"
    GOVERNOR: Literal["governor"] = "governor"


class RateDecisionEvidenceKind:
    """Known values; response fields also accept future strings."""

    FORMULA_NOTICE: Literal["formula_notice"] = "formula_notice"
    OWN_TABLE: Literal["own_table"] = "own_table"
    REPORT: Literal["report"] = "report"
    STATEMENT: Literal["statement"] = "statement"
    TABLE: Literal["table"] = "table"


class RateDecisionSourceTier:
    """Known values; response fields also accept future strings."""

    INTERNATIONAL: Literal["international"] = "international"
    OFFICIAL: Literal["official"] = "official"
    OWN: Literal["own"] = "own"


class RateDecisionVotesStatus:
    """Known values; response fields also accept future strings."""

    CONSENSUS: Literal["consensus"] = "consensus"
    NOT_APPLICABLE: Literal["not_applicable"] = "not_applicable"
    NOT_PUBLISHED: Literal["not_published"] = "not_published"
    PENDING_MINUTES: Literal["pending_minutes"] = "pending_minutes"
    SPLIT: Literal["split"] = "split"
    UNANIMOUS: Literal["unanimous"] = "unanimous"
    UNKNOWN: Literal["unknown"] = "unknown"


class RealGdpDefinitionPriceBasis:
    """Known values; response fields also accept future strings."""

    CHAIN_LINKED: Literal["chain_linked"] = "chain_linked"
    CONSTANT: Literal["constant"] = "constant"


class ReferenceRateRate:
    """Known values; response fields also accept future strings."""

    AONIA: Literal["aonia"] = "aonia"
    CORRA: Literal["corra"] = "corra"
    EFFR: Literal["effr"] = "effr"
    ESTR: Literal["estr"] = "estr"
    OCR: Literal["ocr"] = "ocr"
    RBA_CASH_RATE: Literal["rba_cash_rate"] = "rba_cash_rate"
    SARON: Literal["saron"] = "saron"
    SOFR: Literal["sofr"] = "sofr"
    SOFR_180D: Literal["sofr_180d"] = "sofr_180d"
    SOFR_30D: Literal["sofr_30d"] = "sofr_30d"
    SOFR_90D: Literal["sofr_90d"] = "sofr_90d"
    SONIA: Literal["sonia"] = "sonia"
    TONAR: Literal["tonar"] = "tonar"


class RegistrationClass:
    """Known values; response fields also accept future strings."""

    IPO: Literal["ipo"] = "ipo"
    OTHER: Literal["other"] = "other"
    RESALE: Literal["resale"] = "resale"
    SHELL: Literal["shell"] = "shell"
    SPAC: Literal["spac"] = "spac"


class RegistrationOfferedAs:
    """Known values; response fields also accept future strings."""

    ADS: Literal["ads"] = "ads"
    SHARES: Literal["shares"] = "shares"
    UNITS: Literal["units"] = "units"


class RegistrationOfferingStatus:
    """Known values; response fields also accept future strings."""

    AMENDED: Literal["amended"] = "amended"
    FILED: Literal["filed"] = "filed"
    PRICED: Literal["priced"] = "priced"
    WITHDRAWN: Literal["withdrawn"] = "withdrawn"


class Registry:
    """Known values; response fields also accept future strings."""

    AUT: Literal["aut"] = "aut"
    BEL: Literal["bel"] = "bel"
    CYP: Literal["cyp"] = "cyp"
    CZE: Literal["cze"] = "cze"
    DNK: Literal["dnk"] = "dnk"
    ESP: Literal["esp"] = "esp"
    EST: Literal["est"] = "est"
    FIN: Literal["fin"] = "fin"
    FRA: Literal["fra"] = "fra"
    GBR: Literal["gbr"] = "gbr"
    GRC: Literal["grc"] = "grc"
    HRV: Literal["hrv"] = "hrv"
    HUN: Literal["hun"] = "hun"
    ISL: Literal["isl"] = "isl"
    ITA: Literal["ita"] = "ita"
    JPN: Literal["jpn"] = "jpn"
    KOR: Literal["kor"] = "kor"
    LTU: Literal["ltu"] = "ltu"
    LUX: Literal["lux"] = "lux"
    LVA: Literal["lva"] = "lva"
    MLT: Literal["mlt"] = "mlt"
    NLD: Literal["nld"] = "nld"
    NOR: Literal["nor"] = "nor"
    POL: Literal["pol"] = "pol"
    PRT: Literal["prt"] = "prt"
    ROU: Literal["rou"] = "rou"
    SVK: Literal["svk"] = "svk"
    SVN: Literal["svn"] = "svn"
    SWE: Literal["swe"] = "swe"
    TWN: Literal["twn"] = "twn"
    USA: Literal["usa"] = "usa"


class ReleaseStage:
    """Known values; response fields also accept future strings."""

    ADVANCE: Literal["advance"] = "advance"
    FINAL: Literal["final"] = "final"
    FIRST: Literal["first"] = "first"
    FLASH: Literal["flash"] = "flash"
    PRELIMINARY: Literal["preliminary"] = "preliminary"
    SECOND: Literal["second"] = "second"
    THIRD: Literal["third"] = "third"


class ReleaseStatus:
    """Known values; response fields also accept future strings."""

    CANCELLED: Literal["cancelled"] = "cancelled"
    PUBLISHED: Literal["published"] = "published"
    SCHEDULED: Literal["scheduled"] = "scheduled"


class ReleaseTopic:
    """Known values; response fields also accept future strings."""

    BALANCE_OF_PAYMENTS: Literal["balance_of_payments"] = "balance_of_payments"
    BUSINESS_CONFIDENCE: Literal["business_confidence"] = "business_confidence"
    CONSTRUCTION: Literal["construction"] = "construction"
    CONSUMER_CONFIDENCE: Literal["consumer_confidence"] = "consumer_confidence"
    CONSUMER_PRICES: Literal["consumer_prices"] = "consumer_prices"
    EMPLOYMENT: Literal["employment"] = "employment"
    ENERGY: Literal["energy"] = "energy"
    GDP: Literal["gdp"] = "gdp"
    HOME_SALES: Literal["home_sales"] = "home_sales"
    HOUSE_PRICES: Literal["house_prices"] = "house_prices"
    HOUSEHOLD_SPENDING: Literal["household_spending"] = "household_spending"
    HOUSING_CONSTRUCTION: Literal["housing_construction"] = "housing_construction"
    IMPORT_EXPORT_PRICES: Literal["import_export_prices"] = "import_export_prices"
    INDUSTRIAL_PRODUCTION: Literal["industrial_production"] = "industrial_production"
    INVESTMENT: Literal["investment"] = "investment"
    JOBLESS_CLAIMS: Literal["jobless_claims"] = "jobless_claims"
    LABOUR_FORCE: Literal["labour_force"] = "labour_force"
    MANUFACTURING: Literal["manufacturing"] = "manufacturing"
    MERCHANDISE_TRADE: Literal["merchandise_trade"] = "merchandise_trade"
    MONEY_CREDIT: Literal["money_credit"] = "money_credit"
    OTHER: Literal["other"] = "other"
    POLICY_COMMUNICATION: Literal["policy_communication"] = "policy_communication"
    POLICY_MINUTES: Literal["policy_minutes"] = "policy_minutes"
    POLICY_RATE: Literal["policy_rate"] = "policy_rate"
    PRODUCER_PRICES: Literal["producer_prices"] = "producer_prices"
    PUBLIC_FINANCE: Literal["public_finance"] = "public_finance"
    RETAIL_SALES: Literal["retail_sales"] = "retail_sales"
    SERVICES: Literal["services"] = "services"
    TOURISM: Literal["tourism"] = "tourism"
    WAGES: Literal["wages"] = "wages"
    WHOLESALE_TRADE: Literal["wholesale_trade"] = "wholesale_trade"


class ResolutionKind:
    """Known values; response fields also accept future strings."""

    OCCURRENCE: Literal["occurrence"] = "occurrence"
    PRICE_FIX: Literal["price_fix"] = "price_fix"
    PRICE_WINDOW: Literal["price_window"] = "price_window"
    RELEASE: Literal["release"] = "release"


class ResourceObservationStatus:
    """Known values; response fields also accept future strings."""

    BREAK_IN_SERIES: Literal["break_in_series"] = "break_in_series"
    BREAK_IN_SERIES_AND_DEFINITION_DIFFERS: Literal[
        "break_in_series_and_definition_differs"
    ] = "break_in_series_and_definition_differs"
    DEFINITION_DIFFERS: Literal["definition_differs"] = "definition_differs"
    ESTIMATED: Literal["estimated"] = "estimated"
    PROVISIONAL: Literal["provisional"] = "provisional"


class ResourceUnit:
    """Known values; response fields also accept future strings."""

    CURRENCY: Literal["currency"] = "currency"
    CURRENCY_PER_HOUR: Literal["currency_per_hour"] = "currency_per_hour"
    CURRENCY_PER_MONTH: Literal["currency_per_month"] = "currency_per_month"
    CURRENCY_PER_WEEK: Literal["currency_per_week"] = "currency_per_week"
    CURRENCY_PER_YEAR: Literal["currency_per_year"] = "currency_per_year"
    INDEX: Literal["index"] = "index"
    JOB: Literal["job"] = "job"
    PERCENT: Literal["percent"] = "percent"
    PERSON: Literal["person"] = "person"


class RetailDefinitionSalesBasis:
    """Known values; response fields also accept future strings."""

    VALUE: Literal["value"] = "value"
    VOLUME: Literal["volume"] = "volume"


class RetailSeriesUnit:
    """Known values; response fields also accept future strings."""

    CURRENCY: Literal["currency"] = "currency"
    INDEX: Literal["index"] = "index"


class SanctionsMatchDataset:
    """Known values; response fields also accept future strings."""

    DEFAULT: Literal["default"] = "default"
    EU_FSF: Literal["eu_fsf"] = "eu_fsf"
    GB_FCDO_SANCTIONS: Literal["gb_fcdo_sanctions"] = "gb_fcdo_sanctions"
    SANCTIONS: Literal["sanctions"] = "sanctions"
    UN_SC_SANCTIONS: Literal["un_sc_sanctions"] = "un_sc_sanctions"
    US_OFAC_CONS: Literal["us_ofac_cons"] = "us_ofac_cons"
    US_OFAC_SDN: Literal["us_ofac_sdn"] = "us_ofac_sdn"


class SanctionsSearchSchema:
    """Known values; response fields also accept future strings."""

    AIRPLANE: Literal["Airplane"] = "Airplane"
    COMPANY: Literal["Company"] = "Company"
    LEGALENTITY: Literal["LegalEntity"] = "LegalEntity"
    ORGANIZATION: Literal["Organization"] = "Organization"
    PERSON: Literal["Person"] = "Person"
    THING: Literal["Thing"] = "Thing"
    VEHICLE: Literal["Vehicle"] = "Vehicle"
    VESSEL: Literal["Vessel"] = "Vessel"


class ScalarEventAbove:
    """Known values; response fields also accept future strings."""

    MEDIAN: Literal["median"] = "median"
    P10: Literal["p10"] = "p10"
    P90: Literal["p90"] = "p90"


class ScreenBasisInfoBasis:
    """Known values; response fields also accept future strings."""

    ANNUAL: Literal["annual"] = "annual"
    QUARTERLY: Literal["quarterly"] = "quarterly"
    TTM: Literal["ttm"] = "ttm"


class ScreenFilterFieldOperatorsItem:
    """Known values; response fields also accept future strings."""

    EQ: Literal["eq"] = "eq"
    GT: Literal["gt"] = "gt"
    GTE: Literal["gte"] = "gte"
    IN: Literal["in"] = "in"
    LT: Literal["lt"] = "lt"
    LTE: Literal["lte"] = "lte"
    NE: Literal["ne"] = "ne"


class ScreenFilterFieldType:
    """Known values; response fields also accept future strings."""

    AMOUNT: Literal["amount"] = "amount"
    DATE: Literal["date"] = "date"
    DAYS: Literal["days"] = "days"
    INTEGER: Literal["integer"] = "integer"
    PER_SHARE: Literal["per_share"] = "per_share"
    PERCENT: Literal["percent"] = "percent"
    RATIO: Literal["ratio"] = "ratio"
    SHARES: Literal["shares"] = "shares"
    TEXT: Literal["text"] = "text"
    USD: Literal["usd"] = "usd"


class ScreenInputOrder:
    """Known values; response fields also accept future strings."""

    ASC: Literal["asc"] = "asc"
    DESC: Literal["desc"] = "desc"


class SecurityType:
    """Known values; response fields also accept future strings."""

    ADR: Literal["adr"] = "adr"
    COMMON: Literal["common"] = "common"
    OTHER: Literal["other"] = "other"
    PREFERRED: Literal["preferred"] = "preferred"


class SegmentValueAxis:
    """Known values; response fields also accept future strings."""

    GEOGRAPHY: Literal["geography"] = "geography"
    PRODUCT: Literal["product"] = "product"
    SEGMENT: Literal["segment"] = "segment"


class SegmentValueMeasure:
    """Known values; response fields also accept future strings."""

    ASSETS: Literal["assets"] = "assets"
    CAPEX: Literal["capex"] = "capex"
    DEPRECIATION: Literal["depreciation"] = "depreciation"
    GOODWILL: Literal["goodwill"] = "goodwill"
    LONG_LIVED_ASSETS: Literal["long_lived_assets"] = "long_lived_assets"
    OPERATING_INCOME: Literal["operating_income"] = "operating_income"
    REVENUE: Literal["revenue"] = "revenue"


class SettlementStatus:
    """Known values; response fields also accept future strings."""

    DISPUTED: Literal["disputed"] = "disputed"
    PENDING: Literal["pending"] = "pending"
    SETTLED: Literal["settled"] = "settled"
    VOID: Literal["void"] = "void"


class TimingStepKind:
    """Known values; response fields also accept future strings."""

    DATE: Literal["date"] = "date"
    MEETING: Literal["meeting"] = "meeting"


class TopicGroup:
    """Known values; response fields also accept future strings."""

    CENTRAL_BANKS: Literal["central_banks"] = "central_banks"
    ENERGY: Literal["energy"] = "energy"
    FX: Literal["fx"] = "fx"
    GLOBAL_ACTIVITY: Literal["global_activity"] = "global_activity"
    GLOBAL_PRICES: Literal["global_prices"] = "global_prices"
    METALS: Literal["metals"] = "metals"
    RATES: Literal["rates"] = "rates"
    US_ACTIVITY: Literal["us_activity"] = "us_activity"
    US_JOBS: Literal["us_jobs"] = "us_jobs"
    US_PRICES: Literal["us_prices"] = "us_prices"


class TradeChangePreviousReleaseStatus:
    """Known values; response fields also accept future strings."""

    FINAL: Literal["final"] = "final"
    PRELIMINARY: Literal["preliminary"] = "preliminary"
    REVISED: Literal["revised"] = "revised"


class TradeCoverageRowAnswersWith:
    """Known values; response fields also accept future strings."""

    OWN: Literal["own"] = "own"
    PARTNER_REPORTED: Literal["partner_reported"] = "partner_reported"
    THIRD_PARTY: Literal["third_party"] = "third_party"


class TradeCoverageRowPartnerCoverage:
    """Known values; response fields also accept future strings."""

    ALL: Literal["all"] = "all"
    TOP_N: Literal["top_n"] = "top_n"


class TradeCoverageRowPartnersTier:
    """Known values; response fields also accept future strings."""

    OWN: Literal["own"] = "own"
    PARTNER_REPORTED: Literal["partner_reported"] = "partner_reported"


class TradeFlowRowFlow:
    """Known values; response fields also accept future strings."""

    EXPORT: Literal["export"] = "export"
    IMPORT: Literal["import"] = "import"


class TradeFlowRowPartnerKind:
    """Known values; response fields also accept future strings."""

    COUNTRY: Literal["country"] = "country"
    GROUP: Literal["group"] = "group"
    UNALLOCATED: Literal["unallocated"] = "unallocated"


class TradeFlowRowPeriodType:
    """Known values; response fields also accept future strings."""

    MONTH: Literal["month"] = "month"
    YEAR_TO_DATE: Literal["year_to_date"] = "year_to_date"


class TradeFlowRowUnallocatedReason:
    """Known values; response fields also accept future strings."""

    CONFIDENTIAL: Literal["confidential"] = "confidential"
    FREE_ZONE: Literal["free_zone"] = "free_zone"
    NOT_SPECIFIED: Literal["not_specified"] = "not_specified"
    OTHER: Literal["other"] = "other"
    REST: Literal["rest"] = "rest"
    STORES_BUNKERS: Literal["stores_bunkers"] = "stores_bunkers"


class TradePartnersCoverage:
    """Known values; response fields also accept future strings."""

    FULL: Literal["full"] = "full"
    PARTIAL: Literal["partial"] = "partial"


class TradePartnersEditionBasis:
    """Known values; response fields also accept future strings."""

    AS_PUBLISHED: Literal["as_published"] = "as_published"
    INFERRED_FROM_YEAR: Literal["inferred_from_year"] = "inferred_from_year"


class TraderPositionsCategory:
    """Known values; response fields also accept future strings."""

    ASSET_MANAGER: Literal["asset_manager"] = "asset_manager"
    COMMERCIAL: Literal["commercial"] = "commercial"
    DEALER: Literal["dealer"] = "dealer"
    LEVERAGED_FUNDS: Literal["leveraged_funds"] = "leveraged_funds"
    MANAGED_MONEY: Literal["managed_money"] = "managed_money"
    NON_COMMERCIAL: Literal["non_commercial"] = "non_commercial"
    NON_REPORTABLE: Literal["non_reportable"] = "non_reportable"
    OTHER_REPORTABLE: Literal["other_reportable"] = "other_reportable"
    PRODUCER_MERCHANT: Literal["producer_merchant"] = "producer_merchant"
    SWAP_DEALER: Literal["swap_dealer"] = "swap_dealer"
    TOTAL_REPORTABLE: Literal["total_reportable"] = "total_reportable"


class TreasuryAuctionType:
    """Known values; response fields also accept future strings."""

    BILL: Literal["bill"] = "bill"
    BOND: Literal["bond"] = "bond"
    CMB: Literal["cmb"] = "cmb"
    FRN: Literal["frn"] = "frn"
    NOTE: Literal["note"] = "note"
    TIPS: Literal["tips"] = "tips"


class Venue:
    """Known values; response fields also accept future strings."""

    KALSHI: Literal["kalshi"] = "kalshi"
    POLYMARKET: Literal["polymarket"] = "polymarket"


class VenueDifference:
    """Known values; response fields also accept future strings."""

    OUTCOME_SET: Literal["outcome_set"] = "outcome_set"
    RULES: Literal["rules"] = "rules"
    SOURCE: Literal["source"] = "source"
    TIMING: Literal["timing"] = "timing"


class VenueExclusionReason:
    """Known values; response fields also accept future strings."""

    OUTCOME_SET: Literal["outcome_set"] = "outcome_set"
    RULES: Literal["rules"] = "rules"
    SOURCE: Literal["source"] = "source"
    STALE: Literal["stale"] = "stale"
    THIN: Literal["thin"] = "thin"
    TIMING: Literal["timing"] = "timing"


class WebhookDeliveryState:
    """Known values; response fields also accept future strings."""

    CANCELLED: Literal["cancelled"] = "cancelled"
    FAILED: Literal["failed"] = "failed"
    LEASED: Literal["leased"] = "leased"
    PENDING: Literal["pending"] = "pending"
    SUCCEEDED: Literal["succeeded"] = "succeeded"


class WebhookDisabledReason:
    """Known values; response fields also accept future strings."""

    CUSTOMER: Literal["customer"] = "customer"
    PLAN_LIMIT: Literal["plan_limit"] = "plan_limit"


class WebhookEventType:
    """Known values; response fields also accept future strings."""

    DATASET_PUBLISHED: Literal["dataset.published"] = "dataset.published"
    DATASET_REVISED: Literal["dataset.revised"] = "dataset.revised"
    FILING_PUBLISHED: Literal["filing.published"] = "filing.published"
    HOLIDAY_CALENDAR_REVISED: Literal["holiday.calendar.revised"] = (
        "holiday.calendar.revised"
    )
    PREDICTION_EVENT_CLOSED: Literal["prediction.event.closed"] = (
        "prediction.event.closed"
    )
    PREDICTION_EVENT_SETTLED: Literal["prediction.event.settled"] = (
        "prediction.event.settled"
    )
    PREDICTION_EVENT_VOIDED: Literal["prediction.event.voided"] = (
        "prediction.event.voided"
    )
    RATE_DECISION_PUBLISHED: Literal["rate_decision.published"] = (
        "rate_decision.published"
    )
    RELEASE_CANCELLED: Literal["release.cancelled"] = "release.cancelled"
    RELEASE_RESCHEDULED: Literal["release.rescheduled"] = "release.rescheduled"
    RELEASE_SCHEDULED: Literal["release.scheduled"] = "release.scheduled"
    RELEASE_UPDATED: Literal["release.updated"] = "release.updated"
    WEBHOOK_TEST: Literal["webhook.test"] = "webhook.test"
    YIELD_CURVE_PUBLISHED: Literal["yield_curve.published"] = "yield_curve.published"
    YIELD_CURVE_REVISED: Literal["yield_curve.revised"] = "yield_curve.revised"


class WebhookFamily:
    """Known values; response fields also accept future strings."""

    ACTIVITY: Literal["activity"] = "activity"
    FILINGS: Literal["filings"] = "filings"
    GDP: Literal["gdp"] = "gdp"
    HOLIDAYS: Literal["holidays"] = "holidays"
    HOUSING: Literal["housing"] = "housing"
    LABOUR: Literal["labour"] = "labour"
    MONEY: Literal["money"] = "money"
    POLICY_RATE: Literal["policy_rate"] = "policy_rate"
    PREDICTIONS: Literal["predictions"] = "predictions"
    PRICES: Literal["prices"] = "prices"
    PUBLIC_FINANCE: Literal["public_finance"] = "public_finance"
    SURVEY: Literal["survey"] = "survey"
    TRADE: Literal["trade"] = "trade"
    YIELD_CURVE: Literal["yield_curve"] = "yield_curve"


class WebhookTestStatus:
    """Known values; response fields also accept future strings."""

    DISABLED: Literal["disabled"] = "disabled"
    QUEUED: Literal["queued"] = "queued"
    RATE_LIMITED: Literal["rate_limited"] = "rate_limited"


class YieldCurveType:
    """Known values; response fields also accept future strings."""

    CONSTANT_MATURITY_BENCHMARK: Literal["constant_maturity_benchmark"] = (
        "constant_maturity_benchmark"
    )
    CONSTANT_MATURITY_YTM: Literal["constant_maturity_ytm"] = "constant_maturity_ytm"
    NOMINAL_PAR: Literal["nominal_par"] = "nominal_par"
    NOMINAL_ZERO_COUPON: Literal["nominal_zero_coupon"] = "nominal_zero_coupon"
    REAL_PAR: Literal["real_par"] = "real_par"
    SPOT_SVENSSON: Literal["spot_svensson"] = "spot_svensson"
    SPOT_SVENSSON_AAA: Literal["spot_svensson_aaa"] = "spot_svensson_aaa"
    SPOT_SVENSSON_ALL_ISSUERS: Literal["spot_svensson_all_issuers"] = (
        "spot_svensson_all_issuers"
    )
    TREASURY_BILL: Literal["treasury_bill"] = "treasury_bill"
    ZERO_COUPON: Literal["zero_coupon"] = "zero_coupon"


class YouthUnemploymentCalculatedItem:
    """Known values; response fields also accept future strings."""

    CHANGE_ON_PERIOD: Literal["change_on_period"] = "change_on_period"
    CHANGE_ON_YEAR: Literal["change_on_year"] = "change_on_year"


@dataclass(frozen=True, slots=True, kw_only=True)
class AgencyRating:
    outlook: str | None = None
    rated_on: str
    rating: str
    source_url: str


@dataclass(frozen=True, slots=True, kw_only=True)
class AgencyRatings:
    fitch: AgencyRating | None = None
    moodys: AgencyRating | None = None
    sp: AgencyRating | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class AgentSignupAccepted:
    api_key: str
    expires_at: str
    message: str
    status: str
    trial_credit_micro: int
    verify_path: str
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class AgentSignupBlockRequest:
    token: str


@dataclass(frozen=True, slots=True, kw_only=True)
class AgentSignupBlocked:
    message: str
    status: str
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class AgentSignupNextStep:
    call: str
    what: str


@dataclass(frozen=True, slots=True, kw_only=True)
class AgentSignupRequest:
    agent_name: str
    client: str | None = None
    email: str


@dataclass(frozen=True, slots=True, kw_only=True)
class AgentSignupStatus:
    attempts_left: int | None = None
    code_expires_at: str | None = None
    expires_at: str | None = None
    next: list[AgentSignupNextStep] | None = None
    state: str
    trial_credit_left_micro: int | None = None
    verified_at: str | None = None
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class AgentSignupVerified:
    message: str
    next: list[AgentSignupNextStep]
    status: str
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class AgentSignupVerifyRequest:
    code: str


@dataclass(frozen=True, slots=True, kw_only=True)
class AsReportedConcept:
    concept: str
    label: str | None = None
    standard_items: list[str]
    taxonomy: str
    unit: str
    values: list[AsReportedValue]


@dataclass(frozen=True, slots=True, kw_only=True)
class AsReportedPage:
    concepts: list[AsReportedConcept]
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class AsReportedValue:
    end: str
    start: str | None = None
    value: Decimal


@dataclass(frozen=True, slots=True, kw_only=True)
class AverageWagesHistory:
    country: str
    currency: str | None = None
    next_cursor: str | None = None
    observations: list[AverageWagesObservation]
    series_id: str
    source: SeriesSource
    unit: str
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class AverageWagesLatest:
    calculated: list[str] | None = None
    country: str
    currency: str | None = None
    period: str
    release_status: str | None = None
    released_on: str | None = None
    series_id: str
    source: SeriesSource
    status: str | None = None
    unit: str
    value: Decimal
    year_over_year: Decimal | None = None
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class AverageWagesObservation:
    calculated: list[str] | None = None
    period: str
    release_status: str | None = None
    status: str | None = None
    value: Decimal
    year_over_year: Decimal | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class BarIndicator:
    adx: Decimal | None = None
    atr: Decimal | None = None
    cci: Decimal | None = None
    d_values: Decimal | None = None
    divergence: Decimal | None = None
    dmi: Decimal | None = None
    ema: Decimal | None = None
    fastdline: Decimal | None = None
    fastkline: Decimal | None = None
    k_values: Decimal | None = None
    lband: Decimal | None = None
    macd: Decimal | None = None
    mband: Decimal | None = None
    rsi: Decimal | None = None
    sar: Decimal | None = None
    signal: Decimal | None = None
    sma: Decimal | None = None
    uband: Decimal | None = None
    wma: Decimal | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class BarIndicatorParameters:
    acceleration: str | None = None
    fast_dperiod: int | None = None
    fast_kperiod: int | None = None
    fast_period: int | None = None
    function: str
    maximum: str | None = None
    methodology_url: str | None = None
    period: int | None = None
    signal_period: int | None = None
    slow_dperiod: int | None = None
    slow_kperiod: int | None = None
    slow_period: int | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class BinaryEvent:
    as_of: str | None = None
    benchmark: str | None = None
    closes_at: str | None = None
    commodity_key: str | None = None
    event_id: str
    labels: BinaryLabels | None = None
    price_currency: str | None = None
    probability: str | None = None
    question: str
    quotes: list[Quote]
    release_id: str | None = None
    resolution: str
    resolves_at: str | None = None
    resolves_with: str | None = None
    result: PredictionResult | None = None
    stale: bool | None = None
    status: str
    topic_id: str
    unit: str | None = None
    unit_key: str | None = None
    venues: list[PredictionVenue]
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class BinaryLabels:
    no: str
    yes: str


@dataclass(frozen=True, slots=True, kw_only=True)
class BusinessAddress:
    city: str | None = None
    postal_code: str | None = None
    state_or_country: str | None = None
    street: str | None = None
    street2: str | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class BusinessConfidenceHistory:
    country: str
    currency: str | None = None
    neutral_value: Decimal | None = None
    next_cursor: str | None = None
    observations: list[SignedDepthObservation]
    population_scope: str
    seasonal_adjustment: str
    series_id: str
    source: SeriesSource
    statistic: str
    survey_id: str
    unit: str
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class BusinessConfidenceLatest:
    country: str
    currency: str | None = None
    neutral_value: Decimal | None = None
    period: str
    population_scope: str
    release_status: str | None = None
    released_on: str | None = None
    seasonal_adjustment: str
    series_id: str
    source: SeriesSource
    statistic: str
    status: str | None = None
    survey_id: str
    unit: str
    value: Decimal
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class BusinessConfidenceSeries(_SeriesPageItem):
    kind: ClassVar[Literal["BusinessConfidenceSeries"]] = "BusinessConfidenceSeries"
    country: str
    currency: str | None = None
    definition: ConfidenceDefinition
    family: str
    first_period: str | None = None
    frequency: str
    is_default: bool | None = None
    last_period: str | None = None
    name: str
    series_id: str
    unit: str


@dataclass(frozen=True, slots=True, kw_only=True)
class BusinessDays:
    add: int | None = None
    business_days: int | None = None
    country: str
    date: str | None = None
    from_: str
    source: str
    to: str | None = None
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class CalculatorIndex:
    index_base: str
    period: str
    value: Decimal


@dataclass(frozen=True, slots=True, kw_only=True)
class CalculatorSource:
    distributor: str
    publisher: str


@dataclass(frozen=True, slots=True, kw_only=True)
class CalendarCoverage:
    scope: str
    subdivision_codes: list[str] | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class CalendarHoliday:
    date: str
    date_status: str | None = None
    holiday_key: str
    local_name: str | None = None
    name: str
    observed: bool | None = None
    scope: str
    subdivision_codes: list[str] | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class CalendarHolidays:
    country: str
    coverage: list[CalendarCoverage]
    holidays: list[CalendarHoliday]
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class CalendarHolidaysOnDate:
    country: str
    coverage: list[CalendarCoverage]
    holidays: list[CalendarHoliday]
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class CalendarNextHoliday:
    country: str
    coverage: list[CalendarCoverage]
    holiday: CalendarHoliday | None = None
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class CalendarSource:
    date_basis: str | None = None
    last_attempt_failed: bool
    last_checked_at: str | None = None
    publisher: str | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class CalendarSubscriptionCreated:
    expires_at: str
    subscription_id: str
    url: str
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class CalendarSubscriptionInput:
    countries: list[str]
    end_date: str
    families: list[str] | None = None
    include_holidays: bool | None = None
    include_releases: bool | None = None
    scope: str | None = None
    start_date: str


@dataclass(frozen=True, slots=True, kw_only=True)
class CapitalFlow:
    country: str
    fetched_at: str
    indicator: str
    licence_url: str
    series_id: str
    source: str
    source_updated: str | None = None
    stale: bool
    unit: str
    value: Decimal
    year: int
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class CapitalFlowHistory:
    country: str
    fetched_at: str
    indicator: str
    licence_url: str
    observations: list[CapitalFlowValue]
    series_id: str
    source: str
    source_updated: str | None = None
    stale: bool
    unit: str
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class CapitalFlowValue:
    value: Decimal
    year: int


@dataclass(frozen=True, slots=True, kw_only=True)
class CatalogueBulkLatest:
    missing: list[str]
    observations: list[CatalogueLatest]
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class CatalogueEntry:
    country: str | None = None
    first_period: str | None = None
    frequency: str | None = None
    id: str | None = None
    id_template: str | None = None
    last_period: str | None = None
    source: str
    title: str
    unit_label: str | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class CatalogueHistory:
    attribution: str
    base_period: str | None = None
    country: str | None = None
    currency: str | None = None
    fetched_at: str
    frequency: str
    id: str
    licence_url: str
    next_cursor: str | None = None
    observations: list[ResourceObservation]
    scale: str | None = None
    seasonal_adjustment: str
    stale: bool | None = None
    title: str
    unit: str
    unit_label: str
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class CatalogueLatest:
    attribution: str
    base_period: str | None = None
    country: str | None = None
    currency: str | None = None
    fetched_at: str
    first_reported_at: str | None = None
    frequency: str
    id: str
    licence_url: str
    period: str
    released_on: str | None = None
    scale: str | None = None
    seasonal_adjustment: str
    stale: bool | None = None
    status: str | None = None
    title: str
    unit: str
    unit_label: str
    value: Decimal


@dataclass(frozen=True, slots=True, kw_only=True)
class CatalogueSearchPage:
    next_cursor: str | None = None
    results: list[CatalogueEntry]
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class CatalogueSeries:
    attribution: str
    base_period: str | None = None
    country: str | None = None
    currency: str | None = None
    fetched_at: str
    first_period: str
    frequency: str
    id: str
    last_period: str
    licence_url: str
    scale: str | None = None
    seasonal_adjustment: str
    stale: bool | None = None
    title: str
    unit: str
    unit_label: str
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class CentralBankBalanceSheet:
    country: str
    currency: str
    period: str
    released_on: str
    scale: str
    value: Decimal
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class CentralBankMeeting:
    ends_on: str
    kind: str
    starts_on: str | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class CentralBankReserves:
    country: str
    currency: str
    period: str
    released_on: str
    scale: str
    value: Decimal
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class CommodityBar:
    close: Decimal
    high: Decimal | None = None
    low: Decimal | None = None
    open: Decimal | None = None
    timestamp: str


@dataclass(frozen=True, slots=True, kw_only=True)
class CommodityBars:
    bars: list[CommodityBar]
    benchmark: str | None = None
    commodity_key: str
    currency: str
    end: str | None = None
    next_cursor: str | None = None
    start: str | None = None
    symbol: str
    unit: str
    unit_key: str
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class CommodityOilPalmFfbAgePrice:
    price: Decimal
    tree_age_max_years: int
    tree_age_min_years: int


@dataclass(frozen=True, slots=True, kw_only=True)
class CommoditySpot:
    benchmark: str | None = None
    commodity_key: str
    currency: str
    price: Decimal
    stale: bool
    symbol: str
    timestamp: str
    unit: str
    unit_key: str
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class CompanyFund:
    amendment: bool | None = None
    as_of: str
    asset_category: str
    asset_class: str
    balance: Decimal | None = None
    balance_unit: str | None = None
    country: str | None = None
    currency: str | None = None
    debt: DebtTerms | None = None
    derivative_type: str | None = None
    exchange_rate: Decimal | None = None
    fair_value_level: str | None = None
    filed: str
    filing_id: str
    form: str
    fund: str | None = None
    fund_id: str
    isin: str | None = None
    issuer: str
    issuer_type: str | None = None
    lei: str | None = None
    net_assets: Decimal | None = None
    percent_of_net_assets: Decimal | None = None
    position: str | None = None
    registrant: str | None = None
    restricted: bool | None = None
    securities_lending: SecuritiesLending | None = None
    tickers: list[str]
    title: str | None = None
    value: Decimal | None = None
    value_currency: str | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class CompanyFundsPage:
    built_at: str | None = None
    funds: list[CompanyFund]
    id: str
    next_cursor: str | None = None
    period: str | None = None
    periods: list[str]
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class CompanyIndustry:
    industry: str | None = None
    isic: str | None = None
    sector: str | None = None
    source_code: str | None = None
    source_scheme: str | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class CompanyNameSpan:
    from_: str | None = None
    name: str
    to: str | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class CompanyRelation:
    id: str
    kind: str


@dataclass(frozen=True, slots=True, kw_only=True)
class CompanySearchHit:
    code: str | None = None
    country: str | None = None
    delisted: bool | None = None
    former_code: bool | None = None
    former_name: str | None = None
    id: str
    matched: str | None = None
    mic: str | None = None
    name: str


@dataclass(frozen=True, slots=True, kw_only=True)
class CompanySearchPage:
    companies: list[CompanySearchHit]
    coverage: list[RegistryCoverage] | None = None
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class CompanySecurity:
    adr_ratio: Decimal | None = None
    class_: str
    figi: str | None = None
    isin: str | None = None
    listings: list[SecurityListing]
    primary: bool | None = None
    title: str | None = None
    type: str


@dataclass(frozen=True, slots=True, kw_only=True)
class CompanyWithListings:
    country: str | None = None
    delisted: bool | None = None
    fiscal_year_end: str | None = None
    id: str
    industry: CompanyIndustry | None = None
    jp_corporate_number: str | None = None
    lei: str | None = None
    listings: list[str] | None = None
    name: str
    names: list[CompanyNameSpan]
    related: list[CompanyRelation]
    securities: list[CompanySecurity]
    standard: str | None = None
    standard_variant: str | None = None
    status_date: str | None = None
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class Composition:
    asset_class: str
    holdings: int
    percent_of_net_assets: Decimal | None = None
    value: Decimal | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class ConfidenceDefinition:
    neutral_value: Decimal | None = None
    population_scope: str
    seasonal_adjustment: str
    statistic: str
    survey_id: str


@dataclass(frozen=True, slots=True, kw_only=True)
class ConsumerConfidenceHistory:
    country: str
    currency: str | None = None
    neutral_value: Decimal | None = None
    next_cursor: str | None = None
    observations: list[SignedDepthObservation]
    population_scope: str
    seasonal_adjustment: str
    series_id: str
    source: SeriesSource
    statistic: str
    survey_id: str
    unit: str
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class ConsumerConfidenceLatest:
    country: str
    currency: str | None = None
    neutral_value: Decimal | None = None
    period: str
    population_scope: str
    release_status: str | None = None
    released_on: str | None = None
    seasonal_adjustment: str
    series_id: str
    source: SeriesSource
    statistic: str
    status: str | None = None
    survey_id: str
    unit: str
    value: Decimal
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class ConsumerConfidenceSeries(_SeriesPageItem):
    kind: ClassVar[Literal["ConsumerConfidenceSeries"]] = "ConsumerConfidenceSeries"
    country: str
    currency: str | None = None
    definition: ConfidenceDefinition
    family: str
    first_period: str | None = None
    frequency: str
    is_default: bool | None = None
    last_period: str | None = None
    name: str
    series_id: str
    unit: str


@dataclass(frozen=True, slots=True, kw_only=True)
class ConvertDatesResponse:
    bengali: SolarDate | None = None
    chinese: LunisolarDate | None = None
    date: str
    hijri: HijriDate | None = None
    hindu: HinduDate | None = None
    indian_national: SolarDate | None = None
    japanese: JapaneseDate | None = None
    korean: LunisolarDate | None = None
    malayalam: SolarDate | None = None
    nepali: SolarDate | None = None
    odia: SolarDate | None = None
    persian: PersianDate | None = None
    tamil: SolarDate | None = None
    vietnamese: LunisolarDate | None = None
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class CoreInflation:
    calculated: list[str] | None = None
    country: str
    index_base: str
    month_over_month: Decimal | None = None
    month_over_month_seasonally_adjusted: bool | None = None
    period: str
    quarter_over_quarter: Decimal | None = None
    quarter_over_quarter_seasonally_adjusted: bool | None = None
    released_on: str
    seasonally_adjusted_value: Decimal | None = None
    source: SeriesSource | None = None
    value: Decimal
    year_over_year: Decimal | None = None
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class CoreInflationHistory:
    country: str
    index_base: str
    next_cursor: str | None = None
    observations: list[CoreInflationObservation]
    source: SeriesSource | None = None
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class CoreInflationObservation:
    calculated: list[str] | None = None
    month_over_month: Decimal | None = None
    month_over_month_seasonally_adjusted: bool | None = None
    period: str
    quarter_over_quarter: Decimal | None = None
    quarter_over_quarter_seasonally_adjusted: bool | None = None
    seasonally_adjusted_value: Decimal | None = None
    value: Decimal
    year_over_year: Decimal | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class CostBenchmark:
    default: bool | None = None
    id: str


@dataclass(frozen=True, slots=True, kw_only=True)
class CostBeta:
    adjusted: Decimal
    benchmark: CostBenchmark
    end: str
    frequency: str
    observations: int
    r_squared: Decimal
    raw: Decimal
    start: str
    std_error: Decimal
    used: str
    window: str


@dataclass(frozen=True, slots=True, kw_only=True)
class CostEquityRiskPremium:
    as_of: str | None = None
    basis: str | None = None
    country: str | None = None
    rate: Decimal
    source: str


@dataclass(frozen=True, slots=True, kw_only=True)
class CostOfDebt:
    after_tax: Decimal | None = None
    average_debt: Decimal
    basis: str
    closing_debt: Decimal
    default_spread: Decimal | None = None
    interest_coverage: Decimal | None = None
    interest_expense: Decimal
    opening_debt: Decimal | None = None
    period: str
    period_end: str
    pre_tax: Decimal
    table: str | None = None
    table_update: str | None = None
    table_url: str | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class CostRiskFree:
    as_of: str | None = None
    basis: str
    country: str | None = None
    curve_type: str | None = None
    maturity: str | None = None
    rate: Decimal
    source: str
    tenor: str | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class CostTaxRate:
    basis: str
    country: str | None = None
    rate: Decimal
    source: str
    table: str | None = None
    table_update: str | None = None
    table_url: str | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class CostWarning:
    code: str
    message: str


@dataclass(frozen=True, slots=True, kw_only=True)
class CostWeights:
    debt: Decimal
    equity: Decimal
    market_cap: Decimal
    market_cap_as_of: str
    total_debt: Decimal
    total_debt_as_of: str


@dataclass(frozen=True, slots=True, kw_only=True)
class CountryProfile:
    alpha2: str
    corporate_tax_rate: ProfileFigure | None = None
    country: str
    credit_rating: ProfileFigure | None = None
    currency: ProfileCurrency | None = None
    gdp: ProfileFigure | None = None
    inflation: ProfileFigure | None = None
    minimum_wage: ProfileFigure | None = None
    name: str
    numeric: str
    policy_rate: ProfileFigure | None = None
    population: ProfileFigure | None = None
    vat_rate: ProfileFigure | None = None
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class Cpi:
    classification: str | None = None
    country: str
    index_base: str
    period: str
    released_on: str
    source: SeriesSource | None = None
    value: Decimal
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class CpiCategories:
    categories: list[CpiCategory]
    country: str
    period: str
    released_on: str
    source: SeriesSource | None = None
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class CpiCategoriesHistory:
    country: str
    next_cursor: str | None = None
    observations: list[CpiCategoriesMonth]
    source: SeriesSource | None = None
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class CpiCategoriesMonth:
    categories: list[CpiCategory]
    period: str


@dataclass(frozen=True, slots=True, kw_only=True)
class CpiCategory:
    calculated: list[str] | None = None
    category: str
    index_base: str
    value: Decimal
    year_over_year: Decimal | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class CpiHistory:
    as_of: str | None = None
    classification: str | None = None
    country: str
    frequency: str | None = None
    index_base: str
    next_cursor: str | None = None
    observations: list[CpiHistoryObservation]
    source: SeriesSource | None = None
    start: str | None = None
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class CpiHistoryObservation:
    first_reported_at: str | None = None
    period: str
    value: Decimal


@dataclass(frozen=True, slots=True, kw_only=True)
class CreditRating:
    agency_ratings: AgencyRatings
    country: str
    default_spread: Decimal
    rating: str | None = None
    scale: str | None = None
    source: str | None = None
    table_update: str
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class CreditRatingList:
    countries: list[CreditRating]
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class CurrencyEntry:
    code: str
    countries: list[str]
    decimals: int
    name: str
    numeric: str
    source: str
    symbol: str


@dataclass(frozen=True, slots=True, kw_only=True)
class CurrencyList:
    currencies: list[CurrencyEntry]
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class CurrentAccountDefinition:
    accounting_standard: str
    time_basis: str | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class CurrentAccountHistory:
    accounting_standard: str
    country: str
    currency: str | None = None
    next_cursor: str | None = None
    observations: list[SignedDepthObservation]
    series_id: str
    source: SeriesSource
    time_basis: str
    unit: str
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class CurrentAccountLatest:
    accounting_standard: str
    country: str
    currency: str | None = None
    period: str
    release_status: str | None = None
    series_id: str
    source: SeriesSource
    status: str | None = None
    time_basis: str
    unit: str
    value: Decimal
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class CurrentAccountSeries(_SeriesPageItem):
    kind: ClassVar[Literal["CurrentAccountSeries"]] = "CurrentAccountSeries"
    country: str
    currency: str | None = None
    definition: CurrentAccountDefinition
    family: str
    first_period: str | None = None
    frequency: str
    is_default: bool | None = None
    last_period: str | None = None
    name: str
    series_id: str
    unit: str


@dataclass(frozen=True, slots=True, kw_only=True)
class DebtTerms:
    contingent_convertible: bool | None = None
    coupon_kind: str | None = None
    coupon_rate: Decimal | None = None
    in_default: bool | None = None
    interest_in_arrears: bool | None = None
    mandatory_convertible: bool | None = None
    maturity_date: str | None = None
    paid_in_kind: bool | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class DecisionFromUnion:
    member_since: str
    note: str
    union: str


@dataclass(frozen=True, slots=True, kw_only=True)
class DecisionQuote:
    text: str
    url: str


@dataclass(frozen=True, slots=True, kw_only=True)
class DecisionRate:
    instrument_label: str
    lower_bound: Decimal | None = None
    rate: Decimal | None = None
    rate_source: str
    role: str
    upper_bound: Decimal | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class DeflatorSeries(_SeriesPageItem):
    kind: ClassVar[Literal["DeflatorSeries"]] = "DeflatorSeries"
    country: str
    currency: str | None = None
    definition: IndexDefinition
    family: str
    first_period: str | None = None
    frequency: str
    is_default: bool | None = None
    last_period: str | None = None
    name: str
    series_id: str
    unit: str


@dataclass(frozen=True, slots=True, kw_only=True)
class DeliveryEvent:
    country: str
    cursor: str
    event_id: str
    family: str
    holiday_generation: int | None = None
    holiday_year: int | None = None
    recorded_at: str
    release_id: str | None = None
    resource_id: str | None = None
    resource_version: str | None = None
    type: str


@dataclass(frozen=True, slots=True, kw_only=True)
class DepthObservation:
    period: str
    release_status: str | None = None
    status: str | None = None
    value: Decimal


@dataclass(frozen=True, slots=True, kw_only=True)
class DividendsCalendar:
    days_not_loaded: list[str] | None = None
    entries: list[DividendsCalendarEntry]
    next_cursor: str | None = None
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class DividendsCalendarEntry:
    amount: Decimal
    currency: str
    declaration_date: str | None = None
    ex_date: str
    id: str
    name: str
    pay_date: str | None = None
    symbol: str
    type: str | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class Earnings:
    calculated: list[str] | None = None
    currency: str | None = None
    employees: str
    index_base: str | None = None
    month_over_month: Decimal | None = None
    period_basis: str
    quarter_over_quarter: Decimal | None = None
    seasonally_adjusted: bool
    sector: str
    unit: str
    value: Decimal
    year_over_year: Decimal | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class EarningsCalendar:
    days_not_loaded: list[str] | None = None
    entries: list[EarningsCalendarEntry]
    next_cursor: str | None = None
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class EarningsCalendarEntry:
    date: str
    eps_estimate: Decimal | None = None
    id: str
    name: str
    revenue_actual: Decimal | None = None
    revenue_estimate: Decimal | None = None
    symbol: str


@dataclass(frozen=True, slots=True, kw_only=True)
class EarningsSeries(_SeriesPageItem):
    kind: ClassVar[Literal["EarningsSeries"]] = "EarningsSeries"
    country: str
    currency: str | None = None
    definition: EarningsSeriesDefinition
    family: str
    first_period: str | None = None
    frequency: str
    is_default: bool | None = None
    last_period: str | None = None
    name: str
    series_id: str
    unit: str


@dataclass(frozen=True, slots=True, kw_only=True)
class EarningsSeriesDefinition:
    aggregation: str | None = None
    base_period: str | None = None
    base_value: Decimal | None = None
    earnings_basis: str
    population_scope: str
    price_basis: str | None = None
    reference_period: str | None = None
    seasonal_adjustment: str
    statistic: str
    time_basis: str | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class EconomicCalendar:
    next_cursor: str | None = None
    releases: list[EconomicReleaseSummary]
    sources: list[CalendarSource] | None = None
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class EconomicReleaseDetail:
    at: str | None = None
    between: list[str] | None = None
    by: str | None = None
    country: str
    date: str | None = None
    date_basis: str | None = None
    family: str
    importance: str
    last_checked_at: str | None = None
    meeting: CentralBankMeeting | None = None
    name: str
    notice: str | None = None
    observed_at: str | None = None
    overdue: bool | None = None
    period: str | None = None
    publication: str | None = None
    release_id: str
    rescheduled_from: EconomicReleaseRescheduledFrom | None = None
    revision: int
    series_id: str | None = None
    stage: str | None = None
    status: str
    timezone: str | None = None
    topic: str | None = None
    values: list[EconomicReleaseValue]
    version: str
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class EconomicReleaseIndicator:
    actual: Decimal | None = None
    actual_as_of: str | None = None
    annualization: str | None = None
    concept: str | None = None
    consensus: Decimal | None = None
    currency: str | None = None
    index_base: str | None = None
    measure: str
    period: str
    previous: Decimal | None = None
    previous_as_of: str | None = None
    previous_before_revision: Decimal | None = None
    previous_period: str
    provisional: bool | None = None
    scale: str | None = None
    seasonal_adjustment: str | None = None
    title: str
    transformation: str
    unit: str
    value_status: str


@dataclass(frozen=True, slots=True, kw_only=True)
class EconomicReleaseRescheduledFrom:
    at: str | None = None
    between: list[str] | None = None
    by: str | None = None
    date: str | None = None
    timezone: str | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class EconomicReleaseSchedule:
    at: str | None = None
    date: str | None = None
    local_date: str | None = None
    precision: str
    time_basis: str | None = None
    timezone: str | None = None
    until: str | None = None
    until_date: str | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class EconomicReleaseSummary:
    at: str | None = None
    between: list[str] | None = None
    by: str | None = None
    country: str
    date: str | None = None
    date_basis: str | None = None
    family: str
    importance: str
    last_checked_at: str | None = None
    meeting: CentralBankMeeting | None = None
    name: str
    notice: str | None = None
    overdue: bool | None = None
    period: str | None = None
    publication: str | None = None
    release_id: str
    rescheduled_from: EconomicReleaseRescheduledFrom | None = None
    revision: int
    series_id: str | None = None
    stage: str | None = None
    status: str
    timezone: str | None = None
    topic: str | None = None
    values: list[EconomicReleaseValue]


@dataclass(frozen=True, slots=True, kw_only=True)
class EconomicReleaseValue:
    actual: Decimal | None = None
    annualized: bool | None = None
    concept: str | None = None
    consensus: Decimal | None = None
    currency: str | None = None
    index_base: str | None = None
    measure: str
    not_seasonally_adjusted: bool | None = None
    period: str | None = None
    previous: Decimal | None = None
    previous_revised_from: Decimal | None = None
    provisional: bool | None = None
    scale: str | None = None
    transformation: str | None = None
    unit: str
    value_status: str | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class EffectiveRate:
    basket: str
    country: str
    frequency: str
    period: str
    previous: EffectiveRatePoint | None = None
    source: str | None = None
    type: str
    unit: str
    value: Decimal
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class EffectiveRateHistory:
    basket: str
    country: str
    frequency: str
    next_cursor: str | None = None
    observations: list[EffectiveRatePoint]
    source: str | None = None
    type: str
    unit: str
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class EffectiveRatePoint:
    period: str
    value: Decimal


@dataclass(frozen=True, slots=True, kw_only=True)
class Employment:
    calculated: list[str] | None = None
    country: str
    employed_persons: Decimal | None = None
    employment_change: Decimal | None = None
    employment_rate: Decimal | None = None
    employment_rate_age_band: str | None = None
    employment_year_over_year: Decimal | None = None
    full_time_employment: Decimal | None = None
    nonfarm_payrolls: Payrolls | None = None
    part_time_employment: Decimal | None = None
    payrolls_survey: str | None = None
    period: str
    released_on: str | None = None
    seasonally_adjusted: bool
    source: SeriesSource | None = None
    survey: str | None = None
    unemployed_persons: Decimal | None = None
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class EmploymentDefinition:
    employment_basis: str
    population_scope: str
    seasonal_adjustment: str
    survey_basis: str
    time_basis: str


@dataclass(frozen=True, slots=True, kw_only=True)
class EmploymentHistory:
    country: str
    employment_rate_age_band: str | None = None
    next_cursor: str | None = None
    observations: list[EmploymentObservation]
    payrolls_survey: str | None = None
    seasonally_adjusted: bool
    source: SeriesSource | None = None
    survey: str | None = None
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class EmploymentObservation:
    calculated: list[str] | None = None
    employed_persons: Decimal | None = None
    employment_change: Decimal | None = None
    employment_rate: Decimal | None = None
    employment_year_over_year: Decimal | None = None
    full_time_employment: Decimal | None = None
    nonfarm_payrolls: Payrolls | None = None
    part_time_employment: Decimal | None = None
    period: str
    unemployed_persons: Decimal | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class EmploymentSeries(_SeriesPageItem):
    kind: ClassVar[Literal["EmploymentSeries"]] = "EmploymentSeries"
    country: str
    currency: str | None = None
    definition: EmploymentDefinition
    family: str
    first_period: str | None = None
    frequency: str
    is_default: bool | None = None
    last_period: str | None = None
    name: str
    series_id: str
    unit: str


@dataclass(frozen=True, slots=True, kw_only=True)
class EquityBar:
    close: Decimal
    date: str | None = None
    high: Decimal
    low: Decimal
    open: Decimal
    timestamp: str
    volume: Decimal | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class EquityBars:
    adjusted: bool
    bars: list[EquityBar]
    currency: str
    end: str | None = None
    id: str
    next_cursor: str | None = None
    split_adjusted: bool | None = None
    start: str | None = None
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class EquityCostOfCapital:
    beta: CostBeta
    company_id: str
    cost_of_debt: CostOfDebt | None = None
    cost_of_equity: Decimal
    currency: str
    equity_risk_premium: CostEquityRiskPremium
    id: str
    methodology_url: str
    risk_free: CostRiskFree
    tax_rate: CostTaxRate | None = None
    wacc: Decimal | None = None
    warnings: list[CostWarning]
    weights: CostWeights
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class EquityDividend:
    amount: Decimal
    currency: str
    declaration_date: str | None = None
    ex_date: str
    pay_date: str | None = None
    record_date: str | None = None
    type: str | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class EquityDividends:
    dividends: list[EquityDividend]
    frequency: str | None = None
    id: str
    next_cursor: str | None = None
    start: str | None = None
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class EquityEarning:
    date: str
    eps_actual: Decimal | None = None
    eps_estimate: Decimal | None = None
    filing_id: str | None = None
    surprise: Decimal | None = None
    surprise_percent: Decimal | None = None
    time: str | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class EquityEarnings:
    earnings: list[EquityEarning]
    id: str
    next_cursor: str | None = None
    start: str | None = None
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class EquityFailsToDeliverPoint:
    cusip: str
    description: str
    price: Decimal | None = None
    quantity: Decimal
    settlement_date: str


@dataclass(frozen=True, slots=True, kw_only=True)
class EquityMover:
    change_percent: Decimal
    id: str
    name: str
    price: Decimal
    symbol: str
    volume: Decimal


@dataclass(frozen=True, slots=True, kw_only=True)
class EquityMovers:
    direction: str
    market: str
    movers: list[EquityMover]
    timestamp: str
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class EquityPeer:
    id: str
    name: str
    symbol: str


@dataclass(frozen=True, slots=True, kw_only=True)
class EquityPrice:
    avg_volume_30d: Decimal | None = None
    change: Decimal | None = None
    change_percent: Decimal | None = None
    currency: str
    day_high: Decimal | None = None
    day_low: Decimal | None = None
    day_open: Decimal | None = None
    high_52w: Decimal | None = None
    id: str
    low_52w: Decimal | None = None
    market_session: str
    previous_close: Decimal | None = None
    price: Decimal
    stale: bool
    symbol: str
    timestamp: str
    volume: Decimal | None = None
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class EquityPriceError:
    code: str
    id: str


@dataclass(frozen=True, slots=True, kw_only=True)
class EquityPrices:
    errors: list[EquityPriceError]
    prices: list[EquityPrice]
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class EquityProfile:
    address: BusinessAddress | None = None
    cik: str | None = None
    company_id: str | None = None
    composite_figi: str | None = None
    country: str | None = None
    currency: str
    figi: str | None = None
    id: str
    industry: str | None = None
    isin: str | None = None
    last_listed_on: str | None = None
    logo_url: str | None = None
    mic: str
    name: str
    peers: list[EquityPeer] | None = None
    sector: str | None = None
    share_class_figi: str | None = None
    sic_code: str | None = None
    sic_description: str | None = None
    sic_sector: str | None = None
    status: str | None = None
    symbol: str
    type: str
    website: str | None = None
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class EquityRiskPremium:
    as_of: str
    basis: EquityRiskPremiumBasis
    country: str
    country_default_spread: Decimal
    country_risk_premium: Decimal
    mature_erp: Decimal
    methodology_url: str | None = None
    total_erp: Decimal
    unit: str
    volatility_ratio: Decimal | None = None
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class EquityRiskPremiumBasis:
    country_default_spread: str
    country_risk_premium: str
    mature_erp: str
    total_erp: str
    volatility_ratio: str


@dataclass(frozen=True, slots=True, kw_only=True)
class EquityRiskPremiumHistoryResponse:
    country: str
    next_cursor: str | None = None
    observations: list[EquityRiskPremium]
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class EquityRiskPremiumList:
    countries: list[EquityRiskPremium]
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class EquitySearchResult:
    cik: str | None = None
    company_id: str | None = None
    composite_figi: str | None = None
    country: str | None = None
    currency: str
    figi: str | None = None
    id: str
    isin: str | None = None
    mic: str
    name: str
    share_class_figi: str | None = None
    status: str | None = None
    symbol: str
    type: str


@dataclass(frozen=True, slots=True, kw_only=True)
class EquitySearchResults:
    next_cursor: str | None = None
    results: list[EquitySearchResult]
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class EquityShortHistory:
    dataset: str | None = None
    fails_to_deliver: list[EquityFailsToDeliverPoint] | None = None
    id: str
    next_cursor: str | None = None
    short_interest: list[EquityShortInterestPoint] | None = None
    short_volume: list[EquityShortVolumePoint] | None = None
    source: str | None = None
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class EquityShortInterest:
    average_daily_volume: Decimal | None = None
    change_percent: Decimal | None = None
    days_to_cover: Decimal | None = None
    id: str
    previous_short_shares: Decimal
    revised: bool
    settlement_date: str
    short_shares: Decimal
    source: str | None = None
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class EquityShortInterestPoint:
    average_daily_volume: Decimal | None = None
    change_percent: Decimal | None = None
    days_to_cover: Decimal | None = None
    previous_short_shares: Decimal
    revised: bool
    settlement_date: str
    short_shares: Decimal


@dataclass(frozen=True, slots=True, kw_only=True)
class EquityShortVolumePoint:
    markets: str
    short_exempt_volume: Decimal
    short_volume: Decimal
    short_volume_percent: Decimal | None = None
    total_volume: Decimal
    trade_date: str


@dataclass(frozen=True, slots=True, kw_only=True)
class EquitySplit:
    date: str
    factor: Decimal | None = None
    ratio: str


@dataclass(frozen=True, slots=True, kw_only=True)
class EquitySplits:
    id: str
    splits: list[EquitySplit]
    start: str | None = None
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class EquitySymbolList:
    mic: str
    next_cursor: str | None = None
    symbols: list[ListedSecurity]
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class EquityTechnicals:
    acceleration: str | None = None
    adjusted: bool
    fast_dperiod: int | None = None
    fast_kperiod: int | None = None
    fast_period: int | None = None
    function: str
    id: str
    maximum: str | None = None
    methodology_url: str | None = None
    next_cursor: str | None = None
    period: int | None = None
    signal_period: int | None = None
    slow_dperiod: int | None = None
    slow_kperiod: int | None = None
    slow_period: int | None = None
    start: str | None = None
    values: list[TechnicalValue]
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class EquityValuation:
    cash: Decimal | None = None
    company_id: str
    currency: str
    debt_as_of: str | None = None
    dividend_per_share_ttm: Decimal | None = None
    dividend_yield: Decimal | None = None
    dividends_period_end: str | None = None
    enterprise_value: Decimal | None = None
    eps_period_end: str | None = None
    eps_ttm: Decimal | None = None
    equity_as_of: str | None = None
    id: str
    market_cap: Decimal | None = None
    pb_ratio: Decimal | None = None
    pe_ratio: Decimal | None = None
    ps_ratio: Decimal | None = None
    revenue_period_end: str | None = None
    revenue_ttm: Decimal | None = None
    shares_as_of: str | None = None
    shares_outstanding: Decimal | None = None
    timestamp: str
    total_debt: Decimal | None = None
    total_equity: Decimal | None = None
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class EquityValuationHistory:
    company_id: str
    currency: str
    id: str
    points: list[EquityValuationPoint]
    start: str | None = None
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class EquityValuationPoint:
    date: str
    dividend_yield: Decimal | None = None
    market_cap: Decimal | None = None
    pb_ratio: Decimal | None = None
    pe_ratio: Decimal | None = None
    price: Decimal | None = None
    price_date: str | None = None
    ps_ratio: Decimal | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class EventDetail:
    country: str
    cursor: str
    event_id: str
    family: str
    holiday_generation: int | None = None
    holiday_year: int | None = None
    recorded_at: str
    release_id: str | None = None
    resource_id: str | None = None
    resource_version: str | None = None
    type: str
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class EventsPage:
    cursor: str
    events: list[DeliveryEvent]
    next_cursor: str | None = None
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class ExchangeClosure:
    closes_at: str | None = None
    date: str
    day_type: str
    holiday_key: str
    local_name: str | None = None
    mic: str
    name: str
    opens_at: str | None = None
    segment: str | None = None
    status: str
    type: str | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class ExchangeClosures:
    closures: list[ExchangeClosure]
    mic: str
    name: str
    sessions: list[ExchangeSession]
    timezone: str
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class ExchangeList:
    exchanges: list[ExchangeListing]
    source: str
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class ExchangeListing:
    calendar_years: list[int]
    mic: str
    name: str
    sessions: list[ExchangeSession]
    timezone: str


@dataclass(frozen=True, slots=True, kw_only=True)
class ExchangeSession:
    closes_at: str
    days: list[str]
    name: str
    opens_at: str
    phase: str
    valid_from: str


@dataclass(frozen=True, slots=True, kw_only=True)
class ExchangeStatusAnswer:
    at: str | None = None
    closes_at: str | None = None
    day_type: str | None = None
    exchanges: list[ExchangeStatusItem] | None = None
    holiday_calendar: str | None = None
    holiday_key: str | None = None
    mic: str | None = None
    name: str | None = None
    next_open_at: str | None = None
    reason: str | None = None
    session: str | None = None
    source: str
    status: str | None = None
    timezone: str | None = None
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class ExchangeStatusItem:
    at: str
    closes_at: str | None = None
    day_type: str
    holiday_calendar: str
    holiday_key: str | None = None
    mic: str
    name: str
    next_open_at: str | None = None
    reason: str | None = None
    session: str | None = None
    status: str
    timezone: str


@dataclass(frozen=True, slots=True, kw_only=True)
class ExtremeEvent:
    as_of: str | None = None
    benchmark: str | None = None
    closes_at: str | None = None
    commodity_key: str | None = None
    down: list[ExtremeLevel]
    event_id: str
    observation: str
    price_currency: str | None = None
    question: str
    release_id: str | None = None
    resolution: str
    resolves_at: str | None = None
    resolves_with: str | None = None
    result: PredictionResult | None = None
    stale: bool | None = None
    status: str
    topic_id: str
    unit: str | None = None
    unit_key: str | None = None
    up: list[ExtremeLevel]
    venues: list[PredictionVenue]
    window: ExtremeWindow
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class ExtremeLevel:
    key: str
    level: Decimal
    probability: str | None = None
    quotes: list[Quote]


@dataclass(frozen=True, slots=True, kw_only=True)
class ExtremeWindow:
    end: str
    start: str


@dataclass(frozen=True, slots=True, kw_only=True)
class FedProjection:
    central_tendency_high: Decimal
    central_tendency_low: Decimal
    median: Decimal
    period: str
    range_high: Decimal
    range_low: Decimal
    variable: str


@dataclass(frozen=True, slots=True, kw_only=True)
class FedProjectionMeeting:
    meeting_date: str
    projections: list[FedProjection]
    source_url: str


@dataclass(frozen=True, slots=True, kw_only=True)
class FedProjections:
    country: str
    meeting_date: str
    projections: list[FedProjection]
    source: str
    source_url: str
    unit: str
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class FedProjectionsHistory:
    country: str
    meetings: list[FedProjectionMeeting]
    source: str
    unit: str
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class FinancialRow:
    currency: str | None = None
    derived: list[str] | None = None
    end: str
    fh: int | None = None
    filed: str | None = None
    form: str | None = None
    fq: int | None = None
    fy: int
    growth: dict[str, str] | None = None
    restated: dict[str, RestatedFigure] | None = None
    units: dict[str, str] | None = None
    items: dict[str, Decimal] = field(default_factory=dict)


@dataclass(frozen=True, slots=True, kw_only=True)
class Financials:
    annual: list[FinancialRow] | None = None
    as_of: str | None = None
    basis: str | None = None
    currency: str | None = None
    from_fy: int | None = None
    id: str
    quarterly: list[FinancialRow] | None = None
    segments: list[SegmentValue] | None = None
    segments_unread: list[str] | None = None
    semiannual: list[FinancialRow] | None = None
    ttm: list[FinancialRow] | None = None
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class FindDatesOfficial:
    country: str
    dates: list[str]
    status: str


@dataclass(frozen=True, slots=True, kw_only=True)
class FindDatesResponse:
    calendar: str
    dates: list[str]
    kshaya: bool | None = None
    method: str
    official: FindDatesOfficial | None = None
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class ForecastValue:
    value: Decimal
    year: int


@dataclass(frozen=True, slots=True, kw_only=True)
class Forecasts:
    country: str
    edition: str
    indicator: str
    publisher: str | None = None
    unit: str
    values: list[ForecastValue]
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class FundAssetClassWeight:
    asset_class: str
    percent_of_net_assets: Decimal


@dataclass(frozen=True, slots=True, kw_only=True)
class FundCountryWeight:
    country: str
    percent_of_net_assets: Decimal


@dataclass(frozen=True, slots=True, kw_only=True)
class FundDistribution:
    amount: Decimal
    currency: str
    derived: list[str] | None = None
    ex_date: str
    kind: str | None = None
    pay_date: str | None = None
    record_date: str | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class FundDistributions:
    distributions: list[FundDistribution]
    frequency: str | None = None
    id: str
    next_cursor: str | None = None
    start: str | None = None
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class FundEtfPrice(_FundPriceItem):
    kind: ClassVar[Literal["FundEtfPrice"]] = "FundEtfPrice"
    change: Decimal | None = None
    change_percent: Decimal | None = None
    currency: str
    id: str
    market_session: str
    previous_close: Decimal | None = None
    price: Decimal
    stale: bool
    symbol: str
    timestamp: str
    type: str
    volume: Decimal | None = None
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class FundHolding:
    amendment: bool | None = None
    as_of: str
    asset_category: str
    asset_class: str
    balance: Decimal | None = None
    balance_unit: str | None = None
    company: str | None = None
    company_id: str | None = None
    country: str | None = None
    currency: str | None = None
    debt: DebtTerms | None = None
    derivative_type: str | None = None
    exchange_rate: Decimal | None = None
    fair_value_level: str | None = None
    filed: str
    filing_id: str
    form: str
    isin: str | None = None
    issuer: str
    issuer_type: str | None = None
    lei: str | None = None
    percent_of_net_assets: Decimal | None = None
    position: str | None = None
    restricted: bool | None = None
    securities_lending: SecuritiesLending | None = None
    ticker: str | None = None
    title: str | None = None
    value: Decimal | None = None
    value_currency: str | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class FundHoldingsPage:
    as_of: str | None = None
    built_at: str | None = None
    composition: list[Composition]
    currency: str | None = None
    fund: FundTotals | None = None
    holdings: list[FundHolding]
    id: str
    listings: list[str]
    name: str | None = None
    net_assets: Decimal | None = None
    next_cursor: str | None = None
    period: str | None = None
    periods: list[str]
    registrant: str | None = None
    registrant_id: str | None = None
    returned: int
    tickers: list[str]
    total_holdings: int | None = None
    truncated: bool | None = None
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class FundNavPrice(_FundPriceItem):
    kind: ClassVar[Literal["FundNavPrice"]] = "FundNavPrice"
    change: Decimal | None = None
    change_percent: Decimal | None = None
    currency: str
    date: str
    id: str
    nav: Decimal
    previous_nav: Decimal | None = None
    stale: bool
    symbol: str
    type: str
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class FundPerformance:
    as_of: str
    currency: str
    derived: list[str]
    five_year_annualized: Decimal | None = None
    one_month: Decimal | None = None
    one_year: Decimal | None = None
    start_dates: dict[str, str]
    three_month: Decimal | None = None
    three_year_annualized: Decimal | None = None
    year_to_date: Decimal | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class FundPortfolio:
    as_of: str
    asset_class_weights: list[FundAssetClassWeight] | None = None
    country_weights: list[FundCountryWeight] | None = None
    currency: str | None = None
    derived: list[str]
    filed: str
    filing_id: str
    holdings_count: int
    net_assets: Decimal | None = None
    sector_unclassified_percent: Decimal | None = None
    sector_weights: list[FundSectorWeight] | None = None
    top_holdings: list[FundTopHolding]


@dataclass(frozen=True, slots=True, kw_only=True)
class FundPriceError:
    code: str
    id: str


@dataclass(frozen=True, slots=True, kw_only=True)
class FundPrices:
    errors: list[FundPriceError]
    prices: list[FundPriceItem]
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class FundProfile:
    country: str | None = None
    currency: str
    id: str
    mic: str | None = None
    name: str
    performance: FundPerformance | None = None
    portfolio: FundPortfolio | None = None
    prospectus: FundProspectus | None = None
    registration: FundRegistration | None = None
    symbol: str
    type: str
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class FundProspectus:
    acquired_fund_fees: Decimal | None = None
    as_of: str
    distribution_fee: Decimal | None = None
    expense_ratio: Decimal
    fee_waiver: Decimal | None = None
    filing_id: str
    inception_date: str | None = None
    management_fee: Decimal | None = None
    max_deferred_sales_charge: Decimal | None = None
    max_sales_charge: Decimal | None = None
    net_expense_ratio: Decimal | None = None
    other_expenses: Decimal | None = None
    portfolio_turnover: Decimal | None = None
    redemption_fee: Decimal | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class FundRegistration:
    as_of: str
    categories: list[str]
    family: str | None = None
    filing_id: str


@dataclass(frozen=True, slots=True, kw_only=True)
class FundReturn:
    class_id: str
    month_1: Decimal | None = None
    month_2: Decimal | None = None
    month_3: Decimal | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class FundSearchResult:
    country: str | None = None
    currency: str
    id: str
    mic: str | None = None
    name: str
    symbol: str
    type: str


@dataclass(frozen=True, slots=True, kw_only=True)
class FundSearchResults:
    next_cursor: str | None = None
    results: list[FundSearchResult]
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class FundSectorWeight:
    isic_section: str
    percent_of_net_assets: Decimal
    sector: str


@dataclass(frozen=True, slots=True, kw_only=True)
class FundSplits:
    id: str
    splits: list[EquitySplit]
    start: str | None = None
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class FundTopHolding:
    asset_class: str
    company_id: str | None = None
    country: str | None = None
    coupon_rate: Decimal | None = None
    issuer: str
    maturity_date: str | None = None
    percent_of_net_assets: Decimal
    ticker: str | None = None
    title: str | None = None
    value: Decimal | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class FundTotals:
    borrowings_after_year: Decimal | None = None
    borrowings_within_year: Decimal | None = None
    cash_not_in_holdings: Decimal | None = None
    credit_spread_risk_investment_grade: Tenors | None = None
    credit_spread_risk_non_investment_grade: Tenors | None = None
    delayed_delivery_payables: Decimal | None = None
    interest_rate_risk: list[RateRisk]
    liquidation_preference: Decimal | None = None
    net_assets: Decimal | None = None
    returns: list[FundReturn]
    securities_lending_borrowers: list[LendingBorrower]
    standby_commitment_payables: Decimal | None = None
    total_assets: Decimal | None = None
    total_liabilities: Decimal | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class FxBar:
    close: Decimal
    high: Decimal | None = None
    indicator: BarIndicator | None = None
    low: Decimal | None = None
    open: Decimal | None = None
    timestamp: str


@dataclass(frozen=True, slots=True, kw_only=True)
class FxBars:
    bars: list[FxBar]
    base: str
    currency: str
    end: str | None = None
    indicator_parameters: BarIndicatorParameters | None = None
    next_cursor: str | None = None
    start: str | None = None
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class FxConversion:
    converted: Decimal
    from_: str
    market_session: str
    rate: Decimal
    stale: bool
    timestamp: str
    to: str
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class FxHistoricalObservation:
    date: str
    rates: list[FxHistoricalRate]


@dataclass(frozen=True, slots=True, kw_only=True)
class FxHistoricalRate:
    currency: str
    rate: Decimal


@dataclass(frozen=True, slots=True, kw_only=True)
class FxHistory:
    base: str
    end_date: str | None = None
    next_cursor: str | None = None
    observations: list[FxHistoricalObservation]
    start_date: str | None = None
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class FxRate:
    currency: str
    rate: Decimal
    stale: bool
    timestamp: str


@dataclass(frozen=True, slots=True, kw_only=True)
class FxRates:
    base: str
    market_session: str
    rates: list[FxRate]
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class Gdp:
    annualized: bool | None = None
    country: str
    currency: str
    not_seasonally_adjusted: bool | None = None
    period: str
    price_basis: str | None = None
    released_on: str
    seasonal_adjustment: str | None = None
    source: SeriesSource | None = None
    value: Decimal
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class GdpDeflatorHistory:
    country: str
    currency: str | None = None
    next_cursor: str | None = None
    observations: list[DepthObservation]
    series_id: str
    source: SeriesSource
    unit: str
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class GdpDeflatorLatest:
    country: str
    currency: str | None = None
    period: str
    release_status: str | None = None
    released_on: str | None = None
    series_id: str
    source: SeriesSource
    status: str | None = None
    unit: str
    value: Decimal
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class GdpGrowth:
    annualization: str | None = None
    annualized: bool | None = None
    calculated: list[str] | None = None
    country: str
    not_seasonally_adjusted: bool | None = None
    period: str
    provisional: bool | None = None
    published_at: str | None = None
    quarter_over_quarter: Decimal | None = None
    quarter_over_quarter_not_seasonally_adjusted: bool | None = None
    quarter_over_quarter_seasonal_adjustment: str | None = None
    quarter_over_quarter_seasonally_adjusted: bool | None = None
    released_on: str
    seasonal_adjustment: str | None = None
    seasonally_adjusted: bool | None = None
    source: SeriesSource | None = None
    stage: str | None = None
    year_over_year: Decimal
    year_over_year_not_seasonally_adjusted: bool | None = None
    year_over_year_seasonal_adjustment: str | None = None
    year_over_year_seasonally_adjusted: bool | None = None
    year_to_date: Decimal | None = None
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class GdpGrowthHistory:
    annualization: str | None = None
    annualized: bool | None = None
    as_of: str | None = None
    country: str
    frequency: str | None = None
    next_cursor: str | None = None
    not_seasonally_adjusted: bool | None = None
    observations: list[GdpGrowthHistoryObservation]
    quarter_over_quarter_not_seasonally_adjusted: bool | None = None
    quarter_over_quarter_seasonal_adjustment: str | None = None
    quarter_over_quarter_seasonally_adjusted: bool | None = None
    seasonal_adjustment: str | None = None
    seasonally_adjusted: bool | None = None
    source: SeriesSource | None = None
    start: str | None = None
    year_over_year_not_seasonally_adjusted: bool | None = None
    year_over_year_seasonal_adjustment: str | None = None
    year_over_year_seasonally_adjusted: bool | None = None
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class GdpGrowthHistoryObservation:
    annualization: str | None = None
    annualized: bool | None = None
    calculated: list[str] | None = None
    first_reported_at: str | None = None
    not_seasonally_adjusted: bool | None = None
    period: str
    provisional: bool | None = None
    quarter_over_quarter: Decimal | None = None
    quarter_over_quarter_not_seasonally_adjusted: bool | None = None
    quarter_over_quarter_seasonal_adjustment: str | None = None
    quarter_over_quarter_seasonally_adjusted: bool | None = None
    seasonal_adjustment: str | None = None
    seasonally_adjusted: bool | None = None
    source: SeriesSource | None = None
    stage: str | None = None
    year_over_year: Decimal | None = None
    year_over_year_not_seasonally_adjusted: bool | None = None
    year_over_year_seasonal_adjustment: str | None = None
    year_over_year_seasonally_adjusted: bool | None = None
    year_to_date: Decimal | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class GdpHistory:
    annualized: bool | None = None
    as_of: str | None = None
    country: str
    currency: str
    frequency: str | None = None
    next_cursor: str | None = None
    not_seasonally_adjusted: bool | None = None
    observations: list[GdpHistoryObservation]
    price_basis: str | None = None
    seasonal_adjustment: str | None = None
    source: SeriesSource | None = None
    start: str | None = None
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class GdpHistoryObservation:
    first_reported_at: str | None = None
    period: str
    value: Decimal


@dataclass(frozen=True, slots=True, kw_only=True)
class GovernmentConsumptionHistory:
    country: str
    currency: str | None = None
    next_cursor: str | None = None
    observations: list[DepthObservation]
    price_basis: str
    series_id: str
    source: SeriesSource
    unit: str
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class GovernmentConsumptionLatest:
    country: str
    currency: str | None = None
    period: str
    price_basis: str
    release_status: str | None = None
    released_on: str | None = None
    series_id: str
    source: SeriesSource
    status: str | None = None
    unit: str
    value: Decimal
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class GovernmentDefinition:
    annualization: str
    government_scope: str
    price_basis: str
    reference_period: str | None = None
    seasonal_adjustment: str


@dataclass(frozen=True, slots=True, kw_only=True)
class GovernmentFinance:
    country: str
    edition: str
    indicator: str
    kind: str
    source: str | None = None
    unit: str
    value: Decimal
    year: int
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class GovernmentFinanceHistory:
    country: str
    edition: str
    indicator: str
    observations: list[GovernmentFinanceValue]
    source: str | None = None
    unit: str
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class GovernmentFinanceValue:
    kind: str
    value: Decimal
    year: int


@dataclass(frozen=True, slots=True, kw_only=True)
class GovernmentSeries(_SeriesPageItem):
    kind: ClassVar[Literal["GovernmentSeries"]] = "GovernmentSeries"
    country: str
    currency: str | None = None
    definition: GovernmentDefinition
    family: str
    first_period: str | None = None
    frequency: str
    is_default: bool | None = None
    last_period: str | None = None
    name: str
    series_id: str
    unit: str


@dataclass(frozen=True, slots=True, kw_only=True)
class HarmonisedDefinition:
    annualization: str | None = None
    base_period: str | None = None
    base_value: Decimal | None = None
    classification: str
    measure: str
    seasonal_adjustment: str


@dataclass(frozen=True, slots=True, kw_only=True)
class HarmonisedInflationHistory:
    base_period: str | None = None
    base_value: Decimal | None = None
    classification: str
    country: str
    currency: str | None = None
    measure: str
    next_cursor: str | None = None
    observations: list[SignedDepthObservation]
    seasonal_adjustment: str
    series_id: str
    source: SeriesSource
    unit: str
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class HarmonisedInflationLatest:
    base_period: str | None = None
    base_value: Decimal | None = None
    classification: str
    country: str
    currency: str | None = None
    measure: str
    period: str
    release_status: str | None = None
    seasonal_adjustment: str
    series_id: str
    source: SeriesSource
    status: str | None = None
    unit: str
    value: Decimal
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class HarmonisedInflationSeries(_SeriesPageItem):
    kind: ClassVar[Literal["HarmonisedInflationSeries"]] = "HarmonisedInflationSeries"
    country: str
    currency: str | None = None
    definition: HarmonisedDefinition
    family: str
    first_period: str | None = None
    frequency: str
    is_default: bool | None = None
    last_period: str | None = None
    name: str
    series_id: str
    unit: str


@dataclass(frozen=True, slots=True, kw_only=True)
class HijriDate:
    adjustment: int
    after_sunset: bool
    day: int
    days_in_month: int
    method: str
    month: int
    official: HijriOfficial | None = None
    year: int


@dataclass(frozen=True, slots=True, kw_only=True)
class HijriOfficial:
    country: str
    day: int | None = None
    status: str


@dataclass(frozen=True, slots=True, kw_only=True)
class HijriOfficialMonth:
    announced_on: str | None = None
    authority: str | None = None
    calculated_start: str
    decision_expected_on: str | None = None
    month: int
    no_feed: bool | None = None
    official_start: str | None = None
    revised: bool
    source: str | None = None
    source_url: str | None = None
    status: str
    updated_at: str


@dataclass(frozen=True, slots=True, kw_only=True)
class HijriYearResponse:
    country: str
    months: list[HijriOfficialMonth]
    year: int
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class HinduDate:
    adhika: bool
    days_in_month: int
    location: HinduLocation
    method: str
    month: str
    month_number: int
    paksha: str
    scheme: str
    shaka_samvat: int
    tithi: int
    vikram_samvat: int


@dataclass(frozen=True, slots=True, kw_only=True)
class HinduLocation:
    lat: Decimal
    lon: Decimal
    timezone: str


@dataclass(frozen=True, slots=True, kw_only=True)
class HouseholdConsumptionHistory:
    country: str
    currency: str | None = None
    household_scope: str
    next_cursor: str | None = None
    observations: list[DepthObservation]
    price_basis: str
    series_id: str
    source: SeriesSource
    unit: str
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class HouseholdConsumptionLatest:
    country: str
    currency: str | None = None
    household_scope: str
    period: str
    price_basis: str
    release_status: str | None = None
    released_on: str | None = None
    series_id: str
    source: SeriesSource
    status: str | None = None
    unit: str
    value: Decimal
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class HouseholdDefinition:
    annualization: str
    household_scope: str
    price_basis: str
    reference_period: str | None = None
    seasonal_adjustment: str


@dataclass(frozen=True, slots=True, kw_only=True)
class HouseholdSeries(_SeriesPageItem):
    kind: ClassVar[Literal["HouseholdSeries"]] = "HouseholdSeries"
    country: str
    currency: str | None = None
    definition: HouseholdDefinition
    family: str
    first_period: str | None = None
    frequency: str
    is_default: bool | None = None
    last_period: str | None = None
    name: str
    series_id: str
    unit: str


@dataclass(frozen=True, slots=True, kw_only=True)
class HsCode:
    code: str
    label: str
    level: int
    parent: str | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class HsCodeDetail:
    children: list[HsCode]
    classification: str
    code: str
    edition: str
    label: str
    level: int
    parent: str | None = None
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class HsCodeList:
    classification: str
    codes: list[HsCode]
    edition: str
    next_cursor: str | None = None
    total: int
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class IndexDefinition:
    base_period: str
    base_value: Decimal
    seasonal_adjustment: str


@dataclass(frozen=True, slots=True, kw_only=True)
class IndustrialDefinition:
    base_period: str
    base_value: Decimal
    classification: str
    industry_scope: str
    seasonal_adjustment: str


@dataclass(frozen=True, slots=True, kw_only=True)
class IndustrialObservation:
    calculated: list[str] | None = None
    month_over_month: Decimal | None = None
    period: str
    release_status: str | None = None
    status: str | None = None
    value: Decimal
    year_over_year: Decimal | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class IndustrialProductionHistory:
    base_period: str
    base_value: Decimal
    country: str
    currency: str | None = None
    next_cursor: str | None = None
    observations: list[IndustrialObservation]
    seasonal_adjustment: str
    series_id: str
    source: SeriesSource
    unit: str
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class IndustrialProductionLatest:
    base_period: str
    base_value: Decimal
    calculated: list[str] | None = None
    country: str
    currency: str | None = None
    month_over_month: Decimal | None = None
    period: str
    release_status: str | None = None
    seasonal_adjustment: str
    series_id: str
    source: SeriesSource
    status: str | None = None
    unit: str
    value: Decimal
    year_over_year: Decimal | None = None
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class IndustrialSeries(_SeriesPageItem):
    kind: ClassVar[Literal["IndustrialSeries"]] = "IndustrialSeries"
    country: str
    currency: str | None = None
    definition: IndustrialDefinition
    family: str
    first_period: str | None = None
    frequency: str
    is_default: bool | None = None
    last_period: str | None = None
    name: str
    series_id: str
    unit: str


@dataclass(frozen=True, slots=True, kw_only=True)
class Inflation:
    calculated: list[str] | None = None
    country: str
    month_over_month: Decimal | None = None
    month_over_month_seasonally_adjusted: bool | None = None
    note: str | None = None
    period: str
    provisional: bool | None = None
    published_at: str | None = None
    quarter_over_quarter: Decimal | None = None
    released_on: str
    source: SeriesSource | None = None
    stage: str | None = None
    year_over_year: Decimal | None = None
    year_to_date: Decimal | None = None
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class InflationCalculator:
    amount: Decimal
    country: str
    cumulative_inflation_percent: Decimal
    from_: str
    from_index: CalculatorIndex
    result: Decimal
    source: CalculatorSource | None = None
    to: str
    to_index: CalculatorIndex
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class InflationExpectation:
    country: str
    horizon_years: int
    kind: str
    measure: str
    method: str
    nominal_yield_percent: Decimal | None = None
    period: str
    real_yield_percent: Decimal | None = None
    source: str
    value_percent: Decimal
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class InflationExpectationHistory:
    country: str
    horizon_years: int
    kind: str
    measure: str
    method: str
    next_cursor: str | None = None
    observations: list[InflationExpectationPoint]
    source: str
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class InflationExpectationPoint:
    nominal_yield_percent: Decimal | None = None
    period: str
    real_yield_percent: Decimal | None = None
    value_percent: Decimal


@dataclass(frozen=True, slots=True, kw_only=True)
class InflationHistory:
    as_of: str | None = None
    country: str
    frequency: str | None = None
    month_over_month_seasonally_adjusted: bool | None = None
    next_cursor: str | None = None
    observations: list[InflationHistoryObservation]
    source: SeriesSource | None = None
    start: str | None = None
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class InflationHistoryObservation:
    calculated: list[str] | None = None
    first_reported_at: str | None = None
    month_over_month: Decimal | None = None
    month_over_month_seasonally_adjusted: bool | None = None
    period: str
    provisional: bool | None = None
    quarter_over_quarter: Decimal | None = None
    source: SeriesSource | None = None
    stage: str | None = None
    year_over_year: Decimal | None = None
    year_to_date: Decimal | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class InvestmentHistory:
    country: str
    currency: str | None = None
    next_cursor: str | None = None
    observations: list[DepthObservation]
    price_basis: str
    series_id: str
    source: SeriesSource
    unit: str
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class InvestmentLatest:
    country: str
    currency: str | None = None
    period: str
    price_basis: str
    release_status: str | None = None
    released_on: str | None = None
    series_id: str
    source: SeriesSource
    status: str | None = None
    unit: str
    value: Decimal
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class InvestmentSeries(_SeriesPageItem):
    kind: ClassVar[Literal["InvestmentSeries"]] = "InvestmentSeries"
    country: str
    currency: str | None = None
    definition: MoneyDefinition
    family: str
    first_period: str | None = None
    frequency: str
    is_default: bool | None = None
    last_period: str | None = None
    name: str
    series_id: str
    unit: str


@dataclass(frozen=True, slots=True, kw_only=True)
class JapaneseDate:
    day: int
    day_pillar: str
    days_in_month: int
    era: JapaneseEra
    leap_month: bool
    method: str
    month: int
    year: int
    year_pillar: str
    zodiac: str


@dataclass(frozen=True, slots=True, kw_only=True)
class JapaneseEra:
    key: str
    year: int


@dataclass(frozen=True, slots=True, kw_only=True)
class JobVacancies:
    calculated: list[str] | None = None
    country: str
    month_over_month: Decimal | None = None
    new_openings: Decimal | None = None
    new_openings_not_seasonally_adjusted: Decimal | None = None
    openings: Decimal | None = None
    openings_not_seasonally_adjusted: Decimal | None = None
    openings_per_applicant: Decimal | None = None
    openings_per_applicant_not_seasonally_adjusted: Decimal | None = None
    openings_rate: Decimal | None = None
    openings_rate_not_seasonally_adjusted: Decimal | None = None
    period: str
    quarter_over_quarter: Decimal | None = None
    released_on: str | None = None
    seasonally_adjusted: bool
    sector: str
    source: SeriesSource | None = None
    year_over_year: Decimal | None = None
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class JobVacanciesHistory:
    country: str
    next_cursor: str | None = None
    observations: list[JobVacanciesObservation]
    seasonally_adjusted: bool
    sector: str
    source: SeriesSource | None = None
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class JobVacanciesObservation:
    calculated: list[str] | None = None
    month_over_month: Decimal | None = None
    new_openings: Decimal | None = None
    new_openings_not_seasonally_adjusted: Decimal | None = None
    openings: Decimal | None = None
    openings_not_seasonally_adjusted: Decimal | None = None
    openings_per_applicant: Decimal | None = None
    openings_per_applicant_not_seasonally_adjusted: Decimal | None = None
    openings_rate: Decimal | None = None
    openings_rate_not_seasonally_adjusted: Decimal | None = None
    period: str
    quarter_over_quarter: Decimal | None = None
    year_over_year: Decimal | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class LabourCosts:
    country: str
    labour_cost_index: LabourIndex | None = None
    labour_productivity: LabourIndex | None = None
    period: str
    released_on: str | None = None
    source: SeriesSource | None = None
    unit_labour_costs: LabourIndex | None = None
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class LabourCostsHistory:
    country: str
    next_cursor: str | None = None
    observations: list[LabourCostsObservation]
    source: SeriesSource | None = None
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class LabourCostsObservation:
    labour_cost_index: LabourIndex | None = None
    labour_productivity: LabourIndex | None = None
    period: str
    unit_labour_costs: LabourIndex | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class LabourForceParticipation:
    country: str
    period: str
    rate: Decimal
    released_on: str
    source: SeriesSource | None = None
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class LabourIndex:
    annualized_change: Decimal | None = None
    calculated: list[str] | None = None
    index_base: str
    month_over_month: Decimal | None = None
    quarter_over_quarter: Decimal | None = None
    seasonally_adjusted: bool
    sector: str
    value: Decimal
    year_over_year: Decimal | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class LendingBorrower:
    lei: str | None = None
    name: str
    value: Decimal | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class LineItemsInput:
    end_date: str | None = None
    limit: int | None = None
    line_items: list[str]
    period: str | None = None
    start_date: str | None = None
    tickers: list[str]


@dataclass(frozen=True, slots=True, kw_only=True)
class LineItemsPage:
    not_found: list[str] | None = None
    results: list[LineItemsResult]
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class LineItemsResult:
    annual: list[FinancialRow] | None = None
    as_of: str | None = None
    basis: str | None = None
    currency: str | None = None
    from_fy: int | None = None
    id: str
    quarterly: list[FinancialRow] | None = None
    semiannual: list[FinancialRow] | None = None
    ttm: list[FinancialRow] | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class ListedSecurity:
    cik: str | None = None
    composite_figi: str | None = None
    country: str | None = None
    currency: str
    figi: str | None = None
    id: str
    isin: str | None = None
    last_listed_on: str | None = None
    mic: str
    name: str
    share_class_figi: str | None = None
    symbol: str
    type: str


@dataclass(frozen=True, slots=True, kw_only=True)
class LunisolarDate:
    day: int
    day_pillar: str
    days_in_month: int
    leap_month: bool
    method: str
    month: int
    year: int
    year_pillar: str
    zodiac: str


@dataclass(frozen=True, slots=True, kw_only=True)
class MoneyDefinition:
    annualization: str
    price_basis: str
    reference_period: str | None = None
    seasonal_adjustment: str


@dataclass(frozen=True, slots=True, kw_only=True)
class MoneySupplyDefinition:
    aggregate: str
    definition_label: str
    seasonal_adjustment: str


@dataclass(frozen=True, slots=True, kw_only=True)
class MoneySupplyHistory:
    aggregate: str
    country: str
    currency: str | None = None
    definition_label: str
    next_cursor: str | None = None
    observations: list[DepthObservation]
    seasonal_adjustment: str
    series_id: str
    source: SeriesSource
    unit: str
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class MoneySupplyLatest:
    aggregate: str
    country: str
    currency: str | None = None
    definition_label: str
    period: str
    release_status: str | None = None
    seasonal_adjustment: str
    series_id: str
    source: SeriesSource
    status: str | None = None
    unit: str
    value: Decimal
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class MoneySupplySeries(_SeriesPageItem):
    kind: ClassVar[Literal["MoneySupplySeries"]] = "MoneySupplySeries"
    country: str
    currency: str | None = None
    definition: MoneySupplyDefinition
    family: str
    first_period: str | None = None
    frequency: str
    is_default: bool | None = None
    last_period: str | None = None
    name: str
    series_id: str
    unit: str


@dataclass(frozen=True, slots=True, kw_only=True)
class NoContent:
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class PalmoilFfbMarketHistory(_PalmoilHistory):
    kind: ClassVar[Literal["PalmoilFfbMarketHistory"]] = "PalmoilFfbMarketHistory"
    currency: str
    next_cursor: str | None = None
    observations: list[PalmoilFfbObservation]
    series_id: str
    unit: str
    unit_key: str
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class PalmoilFfbMarketPrice(_PalmoilPrice):
    kind: ClassVar[Literal["PalmoilFfbMarketPrice"]] = "PalmoilFfbMarketPrice"
    currency: str
    period_end: str
    period_start: str
    price: Decimal
    revision: int
    series_id: str
    unit: str
    unit_key: str
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class PalmoilFfbObservation(_PalmoilObservation):
    kind: ClassVar[Literal["PalmoilFfbObservation"]] = "PalmoilFfbObservation"
    period_end: str
    period_start: str
    price: Decimal
    revision: int


@dataclass(frozen=True, slots=True, kw_only=True)
class PalmoilMarketHistory(_PalmoilHistory):
    kind: ClassVar[Literal["PalmoilMarketHistory"]] = "PalmoilMarketHistory"
    currency: str
    next_cursor: str | None = None
    observations: list[PalmoilMarketObservation]
    series_id: str
    unit: str
    unit_key: str
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class PalmoilMarketObservation(_PalmoilObservation):
    kind: ClassVar[Literal["PalmoilMarketObservation"]] = "PalmoilMarketObservation"
    period_end: str
    period_start: str
    price: Decimal
    price_month: str
    revision: int


@dataclass(frozen=True, slots=True, kw_only=True)
class PalmoilMarketPrice(_PalmoilPrice):
    kind: ClassVar[Literal["PalmoilMarketPrice"]] = "PalmoilMarketPrice"
    currency: str
    period_end: str
    period_start: str
    price: Decimal
    price_month: str
    revision: int
    series_id: str
    unit: str
    unit_key: str
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class PalmoilScalarHistory(_PalmoilHistory):
    kind: ClassVar[Literal["PalmoilScalarHistory"]] = "PalmoilScalarHistory"
    currency: str
    next_cursor: str | None = None
    observations: list[PalmoilScalarObservation]
    series_id: str
    unit: str
    unit_key: str
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class PalmoilScalarObservation(_PalmoilObservation):
    kind: ClassVar[Literal["PalmoilScalarObservation"]] = "PalmoilScalarObservation"
    period_end: str
    period_start: str
    price: Decimal
    revision: int


@dataclass(frozen=True, slots=True, kw_only=True)
class PalmoilScalarPrice(_PalmoilPrice):
    kind: ClassVar[Literal["PalmoilScalarPrice"]] = "PalmoilScalarPrice"
    currency: str
    period_end: str
    period_start: str
    price: Decimal
    revision: int
    series_id: str
    unit: str
    unit_key: str
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class PalmoilScalarSeries(_PalmoilSeries):
    kind: ClassVar[Literal["PalmoilScalarSeries"]] = "PalmoilScalarSeries"
    area: str | None = None
    country: str
    coverage_end: str
    coverage_start: str
    currency: str
    frequency: str
    observation_type: str
    period_type: str
    price_type: str
    product: str
    series_id: str
    status: str
    unit: str
    unit_key: str


@dataclass(frozen=True, slots=True, kw_only=True)
class PalmoilScheduleHistory(_PalmoilHistory):
    kind: ClassVar[Literal["PalmoilScheduleHistory"]] = "PalmoilScheduleHistory"
    currency: str
    next_cursor: str | None = None
    observations: list[PalmoilScheduleObservation]
    series_id: str
    unit: str
    unit_key: str
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class PalmoilScheduleObservation(_PalmoilObservation):
    kind: ClassVar[Literal["PalmoilScheduleObservation"]] = "PalmoilScheduleObservation"
    period_end: str
    period_start: str
    prices: list[CommodityOilPalmFfbAgePrice]
    revision: int


@dataclass(frozen=True, slots=True, kw_only=True)
class PalmoilSchedulePrice(_PalmoilPrice):
    kind: ClassVar[Literal["PalmoilSchedulePrice"]] = "PalmoilSchedulePrice"
    currency: str
    period_end: str
    period_start: str
    prices: list[CommodityOilPalmFfbAgePrice]
    revision: int
    series_id: str
    unit: str
    unit_key: str
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class PalmoilScheduleSeries(_PalmoilSeries):
    kind: ClassVar[Literal["PalmoilScheduleSeries"]] = "PalmoilScheduleSeries"
    area: str | None = None
    country: str
    coverage_end: str
    coverage_start: str
    currency: str
    frequency: str
    observation_type: str
    period_type: str
    price_type: str
    producer_arrangement: str | None = None
    product: str
    series_id: str
    status: str
    unit: str
    unit_key: str


@dataclass(frozen=True, slots=True, kw_only=True)
class PalmoilSeriesDiscovery:
    next_cursor: str | None = None
    series: list[PalmoilSeries]
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class Payrolls:
    calculated: list[str] | None = None
    change: Decimal | None = None
    value: Decimal


@dataclass(frozen=True, slots=True, kw_only=True)
class PersianDate:
    day: int
    days_in_month: int
    method: str
    month: int
    year: int


@dataclass(frozen=True, slots=True, kw_only=True)
class PhysicalLatest:
    attribution: str
    currency: str
    period_end: str
    period_start: str
    price: Decimal
    published_on: str | None = None
    revision: int
    series_id: str
    unit: str
    unit_key: str | None = None
    unit_quantity: Decimal
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class PhysicalObservation:
    period_end: str
    period_start: str
    price: Decimal
    published_on: str | None = None
    revision: int


@dataclass(frozen=True, slots=True, kw_only=True)
class PhysicalObservations:
    attribution: str
    currency: str
    next_cursor: str | None = None
    observations: list[PhysicalObservation]
    series_id: str
    unit: str
    unit_key: str | None = None
    unit_quantity: Decimal
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class PhysicalSeries:
    area: str | None = None
    attribution: str
    basis: str | None = None
    benchmark: str | None = None
    category: str
    commodity: str
    commodity_key: str | None = None
    country: str
    coverage_end: str
    coverage_start: str
    currency: str
    description: str
    frequency: str
    price_type: str
    product: str
    series_id: str
    status: str
    tax_included: bool | None = None
    unit: str
    unit_key: str | None = None
    unit_quantity: Decimal
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class PhysicalSeriesPage:
    next_cursor: str | None = None
    series: list[PhysicalSeries]
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class PointPolicyRate(_PolicyRateObservation):
    kind: ClassVar[Literal["PointPolicyRate"]] = "PointPolicyRate"
    announced_on: str | None = None
    authority: str
    country: str
    currency: str
    effective_on: str | None = None
    instrument: str
    observed_on: str | None = None
    qualifier: str
    rate: Decimal
    rate_type: str
    unit: str
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class PolicyPath:
    as_of: str | None = None
    meetings: list[PolicyPathMeeting]
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class PolicyPathDay:
    date: str
    meetings: list[PolicyPathOdds]


@dataclass(frozen=True, slots=True, kw_only=True)
class PolicyPathHistory:
    days: list[PolicyPathDay]
    meeting_dates: list[PolicyPathMeetingDate]
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class PolicyPathMeeting:
    cumulative_change_bps: Decimal
    event_id: str
    expected_change_bps: Decimal
    p_cut: str
    p_hike: str
    p_hold: str
    resolves_at: str | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class PolicyPathMeetingDate:
    event_id: str
    resolves_at: str | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class PolicyPathOdds:
    cumulative_change_bps: Decimal
    event_id: str
    expected_change_bps: Decimal
    p_cut: str
    p_hike: str
    p_hold: str


@dataclass(frozen=True, slots=True, kw_only=True)
class PolicyRateHistoryResponse:
    country: str
    next_cursor: str | None = None
    observations: list[PolicyRateObservation]
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class PopulationHistory:
    as_of: str | None = None
    country: str
    frequency: str
    next_cursor: str | None = None
    observations: list[PopulationHistoryObservation]
    source: SeriesSource | None = None
    start: str | None = None
    unit: str
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class PopulationHistoryObservation:
    first_reported_at: str | None = None
    period: str
    value: Decimal


@dataclass(frozen=True, slots=True, kw_only=True)
class PositionsHistory:
    commodity: str | None = None
    contract_units: str | None = None
    currency: str | None = None
    group: str | None = None
    market: str
    name: str
    next_cursor: str | None = None
    report: str
    source: str | None = None
    weeks: list[PositionsWeek]
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class PositionsMarket:
    commodity: str | None = None
    contract_units: str | None = None
    currency: str | None = None
    group: str | None = None
    market: str
    name: str
    report_date: str
    reports: list[PositionsReportWeek]
    source: str | None = None
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class PositionsMarketEntry:
    commodity: str | None = None
    contract_units: str | None = None
    currency: str | None = None
    group: str | None = None
    market: str
    name: str
    report_date: str
    reports: list[str]


@dataclass(frozen=True, slots=True, kw_only=True)
class PositionsMarkets:
    markets: list[PositionsMarketEntry]
    source: str | None = None
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class PositionsReportWeek:
    open_interest: int
    open_interest_change: int | None = None
    report: str
    report_date: str
    traders: list[TraderPositions]


@dataclass(frozen=True, slots=True, kw_only=True)
class PositionsWeek:
    open_interest: int
    open_interest_change: int | None = None
    report_date: str
    traders: list[TraderPositions]


@dataclass(frozen=True, slots=True, kw_only=True)
class PredictionAccuracy:
    events_settled: int
    leads: list[PredictionAccuracyLead]
    measure: str | None = None
    shape: str
    topic_id: str
    unit: str | None = None
    unit_key: str | None = None
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class PredictionAccuracyLead:
    events: int
    favourite_won_rate: Decimal | None = None
    lead: str
    mean_abs_error: Decimal | None = None
    median_abs_error: Decimal | None = None
    reason: str | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class PredictionAccuracyList:
    topics: list[PredictionAccuracy]
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class PredictionBar:
    close: str
    high: str | None = None
    low: str | None = None
    open: str | None = None
    timestamp: str


@dataclass(frozen=True, slots=True, kw_only=True)
class PredictionEventSummary:
    benchmark: str | None = None
    closes_at: str | None = None
    commodity_key: str | None = None
    event_id: str
    question: str
    release_id: str | None = None
    resolves_at: str | None = None
    result: PredictionResultSummary | None = None
    shape: str
    status: str
    topic_id: str


@dataclass(frozen=True, slots=True, kw_only=True)
class PredictionEventsPage:
    events: list[PredictionEventSummary]
    next_cursor: str | None = None
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class PredictionHistory:
    backfill_venue: str | None = None
    end: str | None = None
    next_cursor: str | None = None
    series: list[PredictionSeries]
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class PredictionResult:
    amended_at: str | None = None
    final: bool
    settled_at: str | None = None
    venues: list[PredictionResultVenue]


@dataclass(frozen=True, slots=True, kw_only=True)
class PredictionResultMarket:
    market_id: str
    outcome: str
    value: Decimal | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class PredictionResultSummary:
    amended_at: str | None = None
    final: bool
    settled_at: str | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class PredictionResultVenue:
    amended_at: str | None = None
    final: bool | None = None
    markets: list[PredictionResultMarket]
    settled_at: str | None = None
    unavailable: bool | None = None
    venue: str


@dataclass(frozen=True, slots=True, kw_only=True)
class PredictionSeries:
    active_from: str
    active_to: str | None = None
    bars: list[PredictionBar]
    key: str


@dataclass(frozen=True, slots=True, kw_only=True)
class PredictionTopic:
    benchmark: str | None = None
    calendar: TopicCalendar | None = None
    commodity_key: str | None = None
    ended: str | None = None
    group: str
    next_event_id: str | None = None
    price_currency: str | None = None
    resolution_kind: str
    shape: str
    title: str
    topic_id: str
    unit: str | None = None
    unit_key: str | None = None
    venues: list[str]


@dataclass(frozen=True, slots=True, kw_only=True)
class PredictionTopicDetail:
    benchmark: str | None = None
    calendar: TopicCalendar | None = None
    commodity_key: str | None = None
    ended: str | None = None
    events: list[PredictionTopicEvent]
    group: str
    price_currency: str | None = None
    resolution_kind: str
    shape: str
    title: str
    topic_id: str
    unit: str | None = None
    unit_key: str | None = None
    venues: list[str]
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class PredictionTopicEvent:
    closes_at: str | None = None
    event_id: str
    question: str
    release_id: str | None = None
    resolves_at: str | None = None
    result: PredictionResultSummary | None = None
    status: str


@dataclass(frozen=True, slots=True, kw_only=True)
class PredictionTopics:
    topics: list[PredictionTopic]
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class PredictionVenue:
    excluded_reason: str | None = None
    match: VenueMatch | None = None
    open_interest_usd: Decimal | None = None
    rules_text: str | None = None
    rules_url: str | None = None
    settlement: str | None = None
    settlement_source: str | None = None
    url: str
    venue: str
    volume_24h_usd: Decimal | None = None
    weight: str | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class PredictionWebhookEvent:
    closes_at: str | None = None
    prediction_event_id: str
    release_id: str | None = None
    resolves_at: str | None = None
    settlements: list[PredictionWebhookSettlement]
    shape: str
    status: str
    topic_id: str


@dataclass(frozen=True, slots=True, kw_only=True)
class PredictionWebhookSettlement:
    status: str
    venue: str


@dataclass(frozen=True, slots=True, kw_only=True)
class Problem:
    code: str
    detail: str
    request_id: str
    status: int
    title: str
    type: str


@dataclass(frozen=True, slots=True, kw_only=True)
class ProducerPricesDefinition:
    base_period: str
    base_value: Decimal
    market: str
    producer_scope: str
    seasonal_adjustment: str


@dataclass(frozen=True, slots=True, kw_only=True)
class ProducerPricesHistory:
    base_period: str
    base_value: Decimal
    country: str
    currency: str | None = None
    market: str
    next_cursor: str | None = None
    observations: list[IndustrialObservation]
    producer_scope: str
    seasonal_adjustment: str
    series_id: str
    source: SeriesSource
    unit: str
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class ProducerPricesLatest:
    base_period: str
    base_value: Decimal
    calculated: list[str] | None = None
    country: str
    currency: str | None = None
    market: str
    month_over_month: Decimal | None = None
    period: str
    producer_scope: str
    release_status: str | None = None
    seasonal_adjustment: str
    series_id: str
    source: SeriesSource
    status: str | None = None
    unit: str
    value: Decimal
    year_over_year: Decimal | None = None
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class ProducerSeries(_SeriesPageItem):
    kind: ClassVar[Literal["ProducerSeries"]] = "ProducerSeries"
    country: str
    currency: str | None = None
    definition: ProducerPricesDefinition
    family: str
    first_period: str | None = None
    frequency: str
    is_default: bool | None = None
    last_period: str | None = None
    name: str
    series_id: str
    unit: str


@dataclass(frozen=True, slots=True, kw_only=True)
class ProfileCurrency:
    code: str
    decimals: int
    name: str
    symbol: str


@dataclass(frozen=True, slots=True, kw_only=True)
class ProfileFigure:
    date: str
    lower_bound: Decimal | None = None
    note: str | None = None
    source: ProfileSource | None = None
    unit: str
    upper_bound: Decimal | None = None
    value: str | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class ProfileSource:
    distributor: str | None = None
    publisher: str


@dataclass(frozen=True, slots=True, kw_only=True)
class PropertyDefinition:
    base_period: str | None = None
    base_value: Decimal | None = None
    derivation: str | None = None
    dwelling_scope: str
    geographic_scope: str
    measure: str
    price_basis: str
    property_type: str
    seasonal_adjustment: str


@dataclass(frozen=True, slots=True, kw_only=True)
class PropertyPricesHistory:
    base_period: str | None = None
    base_value: Decimal | None = None
    calculated: bool | None = None
    country: str
    currency: str | None = None
    dwelling_scope: str
    geographic_scope: str
    measure: str
    next_cursor: str | None = None
    observations: list[SignedDepthObservation]
    price_basis: str
    property_type: str
    seasonal_adjustment: str
    series_id: str
    source: SeriesSource
    unit: str
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class PropertyPricesLatest:
    base_period: str | None = None
    base_value: Decimal | None = None
    calculated: bool | None = None
    country: str
    currency: str | None = None
    dwelling_scope: str
    geographic_scope: str
    measure: str
    period: str
    price_basis: str
    property_type: str
    release_status: str | None = None
    seasonal_adjustment: str
    series_id: str
    source: SeriesSource
    status: str | None = None
    unit: str
    value: Decimal
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class PropertyPricesSeries(_SeriesPageItem):
    kind: ClassVar[Literal["PropertyPricesSeries"]] = "PropertyPricesSeries"
    country: str
    currency: str | None = None
    definition: PropertyDefinition
    family: str
    first_period: str | None = None
    frequency: str
    is_default: bool | None = None
    last_period: str | None = None
    name: str
    series_id: str
    unit: str


@dataclass(frozen=True, slots=True, kw_only=True)
class Quote:
    market_ids: list[str]
    probability: str
    venue: str


@dataclass(frozen=True, slots=True, kw_only=True)
class RangePolicyRate(_PolicyRateObservation):
    kind: ClassVar[Literal["RangePolicyRate"]] = "RangePolicyRate"
    announced_on: str | None = None
    authority: str
    country: str
    currency: str
    effective_on: str | None = None
    instrument: str
    lower_bound: Decimal
    observed_on: str | None = None
    rate_type: str
    unit: str
    upper_bound: Decimal
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class RateCoverage:
    follows_country: str | None = None
    last_checked: str | None = None
    reason: str | None = None
    since: str | None = None
    status: str


@dataclass(frozen=True, slots=True, kw_only=True)
class RateDecision:
    action: str | None = None
    announced_on: str | None = None
    any_rate_moved: bool | None = None
    authority: str
    authority_id: str
    country: str
    currency: str | None = None
    date_basis: str
    decided_on: str
    decision_basis: str | None = None
    decision_id: str
    effective_on: str | None = None
    evidence_kind: str
    from_union: DecisionFromUnion | None = None
    quotes: list[DecisionQuote]
    rates: list[DecisionRate]
    served_state: str
    source_published_on: str | None = None
    source_publisher: str | None = None
    source_tier: str
    unchanged_since: str | None = None
    votes_status: str


@dataclass(frozen=True, slots=True, kw_only=True)
class RateDecisions:
    country: str
    coverage: RateCoverage
    decisions: list[RateDecision]
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class RateHistory:
    as_of: str | None = None
    country: str
    frequency: str | None = None
    next_cursor: str | None = None
    observations: list[RateHistoryObservation]
    source: SeriesSource | None = None
    start: str | None = None
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class RateHistoryObservation:
    first_reported_at: str | None = None
    period: str
    rate: Decimal


@dataclass(frozen=True, slots=True, kw_only=True)
class RateRisk:
    currency: str
    dv01: Tenors | None = None
    dv100: Tenors | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class RealGdpDefinition:
    annualization: str
    price_basis: str
    reference_period: str | None = None
    seasonal_adjustment: str


@dataclass(frozen=True, slots=True, kw_only=True)
class RealGdpHistory:
    country: str
    currency: str | None = None
    next_cursor: str | None = None
    observations: list[DepthObservation]
    series_id: str
    source: SeriesSource
    unit: str
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class RealGdpLatest:
    country: str
    currency: str | None = None
    period: str
    release_status: str | None = None
    released_on: str | None = None
    series_id: str
    source: SeriesSource
    status: str | None = None
    unit: str
    value: Decimal
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class RealGdpSeries(_SeriesPageItem):
    kind: ClassVar[Literal["RealGdpSeries"]] = "RealGdpSeries"
    country: str
    currency: str | None = None
    definition: RealGdpDefinition
    family: str
    first_period: str | None = None
    frequency: str
    is_default: bool | None = None
    last_period: str | None = None
    name: str
    series_id: str
    unit: str


@dataclass(frozen=True, slots=True, kw_only=True)
class ReferenceRate:
    date: str
    name: str
    published_at: str | None = None
    rate: str
    rate_percent: Decimal
    source: str
    tenor: str
    volume_bn: Decimal | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class ReferenceRates:
    country: str
    rates: list[ReferenceRate]
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class RegionalCpi:
    classification: str | None = None
    country: str
    index_base: str
    period: str
    region: str
    region_name: str
    released_on: str
    source: SeriesSource | None = None
    value: Decimal
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class RegionalGdp:
    annualized: bool | None = None
    base_period: str | None = None
    country: str
    currency: str
    not_seasonally_adjusted: bool | None = None
    period: str
    region: str
    region_name: str
    released_on: str
    source: SeriesSource | None = None
    value: Decimal
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class Registration:
    cik: str | None = None
    class_: str
    company_id: str | None = None
    currency: str | None = None
    exchange: str | None = None
    file_number: str | None = None
    filed: str
    filing_id: str
    financials: RegistrationFinancials | None = None
    form: str
    law_firms: list[str] | None = None
    management: list[RegistrationPerson] | None = None
    name: str | None = None
    offered_as: str | None = None
    offering: RegistrationOffering | None = None
    offering_amount: Decimal | None = None
    price_high: Decimal | None = None
    price_low: Decimal | None = None
    price_per_share: Decimal | None = None
    proceeds_before_expenses: Decimal | None = None
    proceeds_per_share: Decimal | None = None
    shares_offered: Decimal | None = None
    ticker: str | None = None
    underwriters: list[str] | None = None
    underwriting_discount: Decimal | None = None
    underwriting_discount_per_share: Decimal | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class RegistrationFinancials:
    cash: Decimal | None = None
    currency: str | None = None
    fiscal_year_end: str
    net_income: Decimal | None = None
    revenue: Decimal | None = None
    total_assets: Decimal | None = None
    total_equity: Decimal | None = None
    total_liabilities: Decimal | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class RegistrationOffering:
    exchange: str | None = None
    filed_date: str | None = None
    first_trade_date: str | None = None
    offer_price: Decimal | None = None
    offered_as: str | None = None
    priced_date: str | None = None
    shares_offered: Decimal | None = None
    status: str
    withdrawn_date: str | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class RegistrationPerson:
    age: int | None = None
    name: str
    title: str


@dataclass(frozen=True, slots=True, kw_only=True)
class RegistrationsPage:
    end: str
    next_cursor: str | None = None
    registrations: list[Registration]
    start: str
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class RegistryCoverage:
    companies: int
    registry: str


@dataclass(frozen=True, slots=True, kw_only=True)
class ReleaseEventPayload:
    indicators: list[EconomicReleaseIndicator] | None = None
    officially_published_at: str | None = None
    reference_period: str | None = None
    schedule: EconomicReleaseSchedule
    status: str
    title: str
    variant: str | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class ResourceHistory:
    as_of: str | None = None
    country: str
    currency: str | None = None
    next_cursor: str | None = None
    observations: list[ResourceObservation]
    series_id: str
    source: SeriesSource | None = None
    unit: str
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class ResourceObservation:
    first_reported_at: str | None = None
    period: str
    released_on: str | None = None
    status: str | None = None
    value: Decimal


@dataclass(frozen=True, slots=True, kw_only=True)
class RestatedFigure:
    filing_id: str
    value: Decimal


@dataclass(frozen=True, slots=True, kw_only=True)
class RestatedSegmentValue:
    filing_id: str
    percent_of_total: Decimal | None = None
    value: Decimal


@dataclass(frozen=True, slots=True, kw_only=True)
class RetailDefinition:
    annualization: str | None = None
    base_period: str | None = None
    base_value: Decimal | None = None
    price_basis: str | None = None
    reference_period: str | None = None
    retail_scope: str
    sales_basis: str
    seasonal_adjustment: str


@dataclass(frozen=True, slots=True, kw_only=True)
class RetailObservation:
    calculated: list[str] | None = None
    month_over_month: Decimal | None = None
    period: str
    release_status: str | None = None
    status: str | None = None
    value: Decimal
    year_over_year: Decimal | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class RetailSalesHistory:
    base_period: str
    base_value: Decimal
    country: str
    currency: str | None = None
    next_cursor: str | None = None
    observations: list[RetailObservation]
    retail_scope: str
    sales_basis: str
    seasonal_adjustment: str
    series_id: str
    source: SeriesSource
    unit: str
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class RetailSalesLatest:
    base_period: str
    base_value: Decimal
    calculated: list[str] | None = None
    country: str
    currency: str | None = None
    month_over_month: Decimal | None = None
    period: str
    release_status: str | None = None
    retail_scope: str
    sales_basis: str
    seasonal_adjustment: str
    series_id: str
    source: SeriesSource
    status: str | None = None
    unit: str
    value: Decimal
    year_over_year: Decimal | None = None
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class RetailSeries(_SeriesPageItem):
    kind: ClassVar[Literal["RetailSeries"]] = "RetailSeries"
    country: str
    currency: str | None = None
    definition: RetailDefinition
    family: str
    first_period: str | None = None
    frequency: str
    is_default: bool | None = None
    last_period: str | None = None
    name: str
    series_id: str
    unit: str


@dataclass(frozen=True, slots=True, kw_only=True)
class SanctionsAlgorithm:
    description: str
    docs: SanctionsAlgorithmDocs
    features: dict[str, SanctionsAlgorithmFeature]
    name: str


@dataclass(frozen=True, slots=True, kw_only=True)
class SanctionsAlgorithmDocs:
    config: JsonValue
    description: str
    features: dict[str, SanctionsAlgorithmFeature]
    name: str


@dataclass(frozen=True, slots=True, kw_only=True)
class SanctionsAlgorithmFeature:
    coefficient: Decimal
    description: str
    url: str


@dataclass(frozen=True, slots=True, kw_only=True)
class SanctionsAlgorithms:
    algorithms: list[SanctionsAlgorithm]
    best: str
    default: str
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class SanctionsCatalog:
    current: list[str]
    datasets: list[SanctionsDatasetInfo]
    index_stale: bool
    outdated: list[str]
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class SanctionsCoverage:
    countries: list[str]
    end: str | None = None
    frequency: str
    schedule: str | None = None
    start: str | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class SanctionsDatasetInfo:
    category: str | None = None
    children: list[str]
    coverage: SanctionsCoverage
    delta_url: str | None = None
    deprecated: bool
    deprecation: str | None = None
    description: str
    entities_url: str | None = None
    entity_count: int
    index_current: bool
    index_version: str | None = None
    last_export: str | None = None
    license: str | None = None
    load: bool
    name: str
    namespace: bool
    publisher: SanctionsPublisher | None = None
    resources: list[str]
    summary: str
    tags: list[str]
    thing_count: int
    title: str
    updated_at: str | None = None
    url: str | None = None
    version: str | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class SanctionsEchoQuery:
    id: str | None = None
    properties: dict[str, list[str]]
    schema: str


@dataclass(frozen=True, slots=True, kw_only=True)
class SanctionsEntity:
    caption: str
    datasets: list[str]
    first_seen: str
    id: str
    last_change: str
    last_seen: str
    properties: JsonValue
    referents: list[str]
    schema: str
    target: bool
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class SanctionsFacet:
    label: str
    values: list[SanctionsFacetValue]


@dataclass(frozen=True, slots=True, kw_only=True)
class SanctionsFacetValue:
    count: int
    label: str
    name: str


@dataclass(frozen=True, slots=True, kw_only=True)
class SanctionsFeature:
    candidate: str | None = None
    detail: str
    query: str | None = None
    score: Decimal


@dataclass(frozen=True, slots=True, kw_only=True)
class SanctionsMatchBody:
    queries: JsonValue
    weights: JsonValue | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class SanctionsMatchResponse:
    limit: int
    responses: dict[str, SanctionsQueryResults]
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class SanctionsPublisher:
    acronym: str
    country: str
    country_label: str
    description: str
    logo_url: str
    name: str
    name_en: str
    official: bool
    url: str


@dataclass(frozen=True, slots=True, kw_only=True)
class SanctionsQueryResults:
    query: SanctionsEchoQuery
    results: list[SanctionsScoredEntity]
    status: int
    total: SanctionsTotal


@dataclass(frozen=True, slots=True, kw_only=True)
class SanctionsScoredEntity:
    caption: str
    datasets: list[str]
    explanations: dict[str, SanctionsFeature]
    features: dict[str, Decimal]
    first_seen: str
    id: str
    last_change: str
    last_seen: str
    match: bool
    properties: JsonValue
    referents: list[str]
    schema: str
    score: Decimal
    target: bool


@dataclass(frozen=True, slots=True, kw_only=True)
class SanctionsSearchResponse:
    facets: dict[str, SanctionsFacet]
    limit: int
    offset: int
    results: list[SanctionsEntity]
    total: SanctionsTotal
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class SanctionsTotal:
    relation: str
    value: int


@dataclass(frozen=True, slots=True, kw_only=True)
class ScalarEvent:
    above: list[str]
    as_of: str | None = None
    benchmark: str | None = None
    closes_at: str | None = None
    commodity_key: str | None = None
    event_id: str
    median: Decimal | None = None
    outcomes: list[ScalarOutcome]
    p10: Decimal | None = None
    p90: Decimal | None = None
    price_currency: str | None = None
    question: str
    release_id: str | None = None
    resolution: str
    resolves_at: str | None = None
    resolves_with: str | None = None
    result: PredictionResult | None = None
    stale: bool | None = None
    status: str
    topic_id: str
    unit: str | None = None
    unit_key: str | None = None
    venues: list[PredictionVenue]
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class ScalarOutcome:
    key: str
    label: str
    lower: Decimal | None = None
    probability: str | None = None
    quotes: list[Quote]
    upper: Decimal | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class ScreenBasisInfo:
    basis: str
    description: str


@dataclass(frozen=True, slots=True, kw_only=True)
class ScreenCount:
    companies: int
    value: str


@dataclass(frozen=True, slots=True, kw_only=True)
class ScreenFilterField:
    description: str
    field: str
    operators: list[str]
    type: str
    unit: str | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class ScreenFilters:
    bases: list[ScreenBasisInfo]
    built_at: str | None = None
    currencies: list[ScreenCount]
    fields: list[ScreenFilterField]
    max_filters: int | None = None
    max_limit: int | None = None
    registries: list[ScreenCount]
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class ScreenInput:
    as_of: str | None = None
    basis: str | None = None
    currency: str | None = None
    cursor: str | None = None
    fields: list[str] | None = None
    filters: JsonValue | None = None
    lang: str | None = None
    limit: int | None = None
    order: str | None = None
    order_by: str | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class ScreenPage:
    companies: list[ScreenRow]
    next_cursor: str | None = None
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class ScreenRow:
    country: str | None = None
    currency: str | None = None
    filed_on: str | None = None
    fiscal_year: int | None = None
    id: str
    isic: str | None = None
    name: str
    period_end: str | None = None
    registry: str
    ticker: str | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class SecuritiesLending:
    cash_collateral: bool | None = None
    cash_collateral_value: Decimal | None = None
    loan_value: Decimal | None = None
    non_cash_collateral: bool | None = None
    on_loan: bool | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class SecurityListing:
    code: str
    from_: str | None = None
    mic: str
    to: str | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class SegmentValue:
    axis: str
    concept: str
    currency: str
    end: str
    filing_id: str | None = None
    label: str | None = None
    measure: str
    member: str
    percent_of_total: Decimal | None = None
    restated: RestatedSegmentValue | None = None
    restated_only: bool | None = None
    start: str | None = None
    value: Decimal | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class SeriesPage:
    next_cursor: str | None = None
    series: list[SeriesPageItem]
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class SeriesSource:
    distributor: str | None = None
    publisher: str


@dataclass(frozen=True, slots=True, kw_only=True)
class SignedDepthObservation:
    period: str
    release_status: str | None = None
    status: str | None = None
    value: Decimal


@dataclass(frozen=True, slots=True, kw_only=True)
class SolarDate:
    day: int
    days_in_month: int
    era: str
    method: str
    month: int
    year: int


@dataclass(frozen=True, slots=True, kw_only=True)
class SplitsCalendar:
    days_not_loaded: list[str] | None = None
    entries: list[SplitsCalendarEntry]
    next_cursor: str | None = None
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class SplitsCalendarEntry:
    date: str
    factor: Decimal | None = None
    id: str
    name: str
    ratio: str
    symbol: str


@dataclass(frozen=True, slots=True, kw_only=True)
class TaxRate:
    basis: str
    rate_percent: Decimal
    source: str
    year: int


@dataclass(frozen=True, slots=True, kw_only=True)
class TaxRates:
    corporate_income_tax: TaxRate | None = None
    country: str
    source: str
    top_personal_income_tax: TaxRate | None = None
    vat: TaxRate | None = None
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class TechnicalValue:
    adx: Decimal | None = None
    atr: Decimal | None = None
    cci: Decimal | None = None
    d_values: Decimal | None = None
    date: str
    divergence: Decimal | None = None
    dmi: Decimal | None = None
    ema: Decimal | None = None
    fastdline: Decimal | None = None
    fastkline: Decimal | None = None
    k_values: Decimal | None = None
    lband: Decimal | None = None
    macd: Decimal | None = None
    mband: Decimal | None = None
    rsi: Decimal | None = None
    sar: Decimal | None = None
    signal: Decimal | None = None
    sma: Decimal | None = None
    uband: Decimal | None = None
    wma: Decimal | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class Tenors:
    five_year: Decimal | None = None
    one_year: Decimal | None = None
    ten_year: Decimal | None = None
    thirty_year: Decimal | None = None
    three_month: Decimal | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class TimingEvent:
    as_of: str | None = None
    benchmark: str | None = None
    closes_at: str | None = None
    commodity_key: str | None = None
    event_id: str
    not_within_window: str | None = None
    price_currency: str | None = None
    question: str
    release_id: str | None = None
    resolution: str
    resolves_at: str | None = None
    resolves_with: str | None = None
    result: PredictionResult | None = None
    stale: bool | None = None
    status: str
    steps: list[TimingStep]
    topic_id: str
    unit: str | None = None
    unit_key: str | None = None
    venues: list[PredictionVenue]
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class TimingStep:
    by: str
    key: str
    kind: str
    label: str
    probability: str | None = None
    quotes: list[Quote]


@dataclass(frozen=True, slots=True, kw_only=True)
class TopicCalendar:
    country: str
    family: str


@dataclass(frozen=True, slots=True, kw_only=True)
class TradeChange:
    absolute: str
    percent: Decimal | None = None
    previous_period: str
    previous_release_status: str | None = None
    previous_value: Decimal
    release_status: str | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class TradeCoverage:
    countries: list[TradeCoverageRow]
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class TradeCoverageRow:
    answers_with: str | None = None
    comtrade_latest_period: str | None = None
    comtrade_latest_year: int | None = None
    comtrade_periods: int | None = None
    country: str
    first_period: str | None = None
    has_headline: bool
    has_services: bool
    has_tariff_book: bool
    latest_period: str | None = None
    partner_coverage: str | None = None
    partners_tier: str
    products_tier: str
    third_party_latest_period: str | None = None
    tiers_held: list[str]


@dataclass(frozen=True, slots=True, kw_only=True)
class TradeFlowRow:
    basis: str
    currency: str
    flow: str
    net_weight_kg: str | None = None
    partner: str
    partner_kind: str
    partner_label: str
    period: str
    period_end: str
    period_start: str
    period_type: str
    product_code: str | None = None
    reporter: str
    source: str
    unallocated_reason: str | None = None
    value: Decimal


@dataclass(frozen=True, slots=True, kw_only=True)
class TradeFlows:
    bases: list[str]
    calculated: list[str]
    fx: list[TradeFxRate] | None = None
    latest_period: str | None = None
    next_cursor: str | None = None
    note: str | None = None
    reporters: list[str]
    rows: list[TradeFlowRow]
    scope: str
    total: int
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class TradeFxRate:
    days: int
    from_currency: str
    period: str
    rate: Decimal
    to_currency: str


@dataclass(frozen=True, slots=True, kw_only=True)
class TradeHistory:
    as_of: str | None = None
    country: str
    currency: str
    excludes_precious_metals: bool | None = None
    frequency: str | None = None
    next_cursor: str | None = None
    not_seasonally_adjusted: bool | None = None
    observations: list[TradeHistoryObservation]
    scope: str
    seasonal_adjustment: str | None = None
    seasonally_adjusted: bool | None = None
    source: SeriesSource | None = None
    start: str | None = None
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class TradeHistoryObservation:
    exports: Decimal | None = None
    first_reported_at: str | None = None
    imports: Decimal | None = None
    period: str


@dataclass(frozen=True, slots=True, kw_only=True)
class TradePartnerRow:
    change: TradeChange | None = None
    flow: str
    net_weight_kg: str | None = None
    partner: str
    partner_kind: str
    partner_label: str
    period: str
    period_end: str
    period_start: str
    period_type: str
    rank: int | None = None
    share: str | None = None
    unallocated_reason: str | None = None
    value: Decimal


@dataclass(frozen=True, slots=True, kw_only=True)
class TradePartners:
    basis: str
    calculated: list[str]
    classification: str
    country: str
    coverage: str
    currency: str
    edition: str | None = None
    edition_basis: str
    fx: list[TradeFxRate] | None = None
    latest_period: str
    next_cursor: str | None = None
    note: str | None = None
    partner_basis: str
    partner_coverage: str | None = None
    reporters_included: TradeReporters | None = None
    rows: list[TradePartnerRow]
    scope: str
    source: str
    total: int
    total_basis: str | None = None
    totals: list[TradeTotal]
    trade_scope: str
    trade_system: str
    valuation_basis: str
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class TradePriceIndex:
    calculated: list[str] | None = None
    coverage: str
    index_base: str
    month_over_month: Decimal | None = None
    quarter_over_quarter: Decimal | None = None
    value: Decimal
    year_over_year: Decimal | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class TradePrices:
    country: str
    export_prices: TradePriceIndex | None = None
    import_prices: TradePriceIndex | None = None
    period: str
    source: SeriesSource | None = None
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class TradePricesHistory:
    country: str
    next_cursor: str | None = None
    observations: list[TradePricesObservation]
    source: SeriesSource | None = None
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class TradePricesObservation:
    export_prices: TradePriceIndex | None = None
    import_prices: TradePriceIndex | None = None
    period: str


@dataclass(frozen=True, slots=True, kw_only=True)
class TradeProductPartners:
    basis: str
    calculated: list[str]
    classification: str
    country: str
    coverage: str
    currency: str
    edition: str | None = None
    edition_basis: str
    fx: list[TradeFxRate] | None = None
    latest_period: str
    next_cursor: str | None = None
    note: str | None = None
    partner_basis: str
    partner_coverage: str | None = None
    product_code: str
    product_label: str | None = None
    product_level: int
    reporters_included: TradeReporters | None = None
    rows: list[TradePartnerRow]
    scope: str
    source: str
    total: int
    total_basis: str | None = None
    totals: list[TradeTotal]
    trade_scope: str
    trade_system: str
    valuation_basis: str
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class TradeProductRow:
    change: TradeChange | None = None
    edition: str | None = None
    flow: str
    net_weight_kg: str | None = None
    period: str
    period_end: str
    period_start: str
    period_type: str
    product_code: str
    product_label: str | None = None
    product_level: int
    rank: int | None = None
    share: str | None = None
    value: Decimal


@dataclass(frozen=True, slots=True, kw_only=True)
class TradeProducts:
    basis: str
    calculated: list[str]
    classification: str
    country: str
    coverage: str
    currency: str
    edition: str | None = None
    edition_basis: str
    fx: list[TradeFxRate] | None = None
    latest_period: str
    next_cursor: str | None = None
    note: str | None = None
    partner: str | None = None
    partner_basis: str
    partner_coverage: str | None = None
    reporters_included: TradeReporters | None = None
    rows: list[TradeProductRow]
    scope: str
    source: str
    total: int
    total_basis: str | None = None
    totals: list[TradeTotal]
    trade_scope: str
    trade_system: str
    valuation_basis: str
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class TradeReporters:
    count: int
    countries: list[str]


@dataclass(frozen=True, slots=True, kw_only=True)
class TradeSummary:
    balance: Decimal
    country: str
    currency: str
    excludes_precious_metals: bool | None = None
    exports: Decimal
    imports: Decimal
    not_seasonally_adjusted: bool | None = None
    period: str
    released_on: str
    scope: str
    seasonal_adjustment: str | None = None
    seasonally_adjusted: bool | None = None
    source: SeriesSource | None = None
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class TradeTotal:
    flow: str
    official_total: Decimal | None = None
    period: str
    sum_of_rows: str


@dataclass(frozen=True, slots=True, kw_only=True)
class TraderPositions:
    category: str
    long: int | None = None
    long_change: int | None = None
    net: int | None = None
    net_change: int | None = None
    short: int | None = None
    short_change: int | None = None
    spreading: int | None = None
    spreading_change: int | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class TreasuryAuction:
    announcement_date: str | None = None
    auction_date: str
    bid_to_cover: Decimal | None = None
    closing_time_eastern: str | None = None
    cusip: str
    direct_accepted: Decimal | None = None
    high_discount_margin: Decimal | None = None
    high_discount_rate: Decimal | None = None
    high_price: Decimal | None = None
    high_yield: Decimal | None = None
    indirect_accepted: Decimal | None = None
    interest_rate: Decimal | None = None
    investment_rate: Decimal | None = None
    issue_date: str
    maturity_date: str
    offering_amount: Decimal | None = None
    original_term: str | None = None
    primary_dealer_accepted: Decimal | None = None
    reopening: bool
    term: str
    total_accepted: Decimal | None = None
    total_tendered: Decimal | None = None
    type: str


@dataclass(frozen=True, slots=True, kw_only=True)
class TreasuryAuctions:
    auctions: list[TreasuryAuction]
    next_cursor: str | None = None
    source: str | None = None
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class Unemployment:
    calculated: list[str] | None = None
    country: str
    not_seasonally_adjusted: bool | None = None
    period: str
    provisional: bool | None = None
    published_at: str | None = None
    rate: Decimal
    released_on: str
    seasonal_adjustment: str | None = None
    seasonally_adjusted: bool | None = None
    source: SeriesSource | None = None
    stage: str | None = None
    trend: bool | None = None
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class UnemploymentHistory:
    as_of: str | None = None
    country: str
    frequency: str | None = None
    next_cursor: str | None = None
    not_seasonally_adjusted: bool | None = None
    observations: list[UnemploymentHistoryObservation]
    seasonal_adjustment: str | None = None
    seasonally_adjusted: bool | None = None
    source: SeriesSource | None = None
    start: str | None = None
    trend: bool | None = None
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class UnemploymentHistoryObservation:
    first_reported_at: str | None = None
    not_seasonally_adjusted: bool | None = None
    period: str
    provisional: bool | None = None
    rate: Decimal
    seasonal_adjustment: str | None = None
    seasonally_adjusted: bool | None = None
    source: SeriesSource | None = None
    stage: str | None = None
    trend: bool | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class UpcomingTreasuryAuctions:
    as_of: str
    auctions: list[TreasuryAuction]
    source: str | None = None
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class VenueMatch:
    differences: list[str]
    note: str | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class Wages:
    country: str
    earnings: list[Earnings]
    period: str
    released_on: str | None = None
    source: SeriesSource | None = None
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class WagesHistory:
    country: str
    next_cursor: str | None = None
    observations: list[WagesObservation]
    source: SeriesSource | None = None
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class WagesObservation:
    earnings: list[Earnings]
    period: str


@dataclass(frozen=True, slots=True, kw_only=True)
class WebhookConfigurationHistory:
    config_version: int
    countries: list[str]
    enabled: bool
    families: list[str]
    recorded_at: str
    url: str


@dataclass(frozen=True, slots=True, kw_only=True)
class WebhookDeliveriesResponse:
    deliveries: list[WebhookDelivery]
    next_cursor: str | None = None
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class WebhookDelivery:
    attempts: int
    config_version: int
    created_at: str
    delivery_id: str
    event_cursor: int | None = None
    is_test: bool | None = None
    last_error: str | None = None
    last_status: int | None = None
    next_attempt_at: str | None = None
    replays: int | None = None
    retry_until: str | None = None
    state: str
    updated_at: str


@dataclass(frozen=True, slots=True, kw_only=True)
class WebhookDestinationCreated:
    config_version: int
    countries: list[str]
    created_at: str
    destination_id: str
    disabled_reason: str | None = None
    enabled: bool
    families: list[str]
    secret: str
    secret_version: int
    updated_at: str
    url: str
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class WebhookDestinationInput:
    countries: list[str]
    enabled: bool | None = None
    families: list[str]
    url: str


@dataclass(frozen=True, slots=True, kw_only=True)
class WebhookDestinationList:
    destination_limit: int
    destinations: list[WebhookDestinationResponse]
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class WebhookDestinationResponse:
    config_version: int
    countries: list[str]
    created_at: str
    destination_id: str
    disabled_reason: str | None = None
    enabled: bool
    families: list[str]
    secret_version: int
    updated_at: str
    url: str
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class WebhookEvent:
    country: str | None = None
    cursor: str | None = None
    data: JsonValue | None = None
    decision: RateDecision | None = None
    event_id: str
    family: str | None = None
    operation: str | None = None
    prediction: PredictionWebhookEvent | None = None
    recorded_at: str
    release: ReleaseEventPayload | None = None
    release_id: str | None = None
    resource_id: str | None = None
    resource_version: str | None = None
    schema_version: str
    type: str


@dataclass(frozen=True, slots=True, kw_only=True)
class WebhookHistoryResponse:
    history: list[WebhookConfigurationHistory]
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class WebhookTestResponse:
    delivery_id: str | None = None
    retry_after_seconds: int | None = None
    status: str
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class YieldCurve:
    country: str
    curve_type: str
    date: str
    source: str | None = None
    spreads: YieldSpreads | None = None
    yields: list[YieldPoint]
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class YieldCurveHistoryObservation:
    date: str
    yields: list[YieldPoint]


@dataclass(frozen=True, slots=True, kw_only=True)
class YieldCurveHistoryResponse:
    country: str
    curve_type: str
    next_cursor: str | None = None
    observations: list[YieldCurveHistoryObservation]
    source: str | None = None
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class YieldPoint:
    maturity: str
    tenor: str | None = None
    yield_percent: Decimal


@dataclass(frozen=True, slots=True, kw_only=True)
class YieldSpreads:
    n_2s10s_bp: Decimal | None = None
    n_3m10s_bp: Decimal | None = None
    n_5s30s_bp: Decimal | None = None
    inverted: bool | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class YouthUnemployment:
    age_band: str
    calculated: list[str] | None = None
    change_on_period: Decimal | None = None
    change_on_year: Decimal | None = None
    country: str
    period: str
    released_on: str | None = None
    seasonally_adjusted: bool
    source: SeriesSource | None = None
    value: Decimal
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class YouthUnemploymentHistory:
    age_band: str
    country: str
    next_cursor: str | None = None
    observations: list[YouthUnemploymentObservation]
    seasonally_adjusted: bool
    source: SeriesSource | None = None
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)


@dataclass(frozen=True, slots=True, kw_only=True)
class YouthUnemploymentObservation:
    calculated: list[str] | None = None
    change_on_period: Decimal | None = None
    change_on_year: Decimal | None = None
    period: str
    value: Decimal


@dataclass(frozen=True, slots=True)
class FundPriceUnknown(_FundPrice):
    kind: ClassVar[Literal["unknown"]] = "unknown"
    raw: dict[str, object]
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)
    _raw_body: bytes = field(default=b"", repr=False, compare=False)


FundPrice: TypeAlias = FundEtfPrice | FundNavPrice | FundPriceUnknown


@dataclass(frozen=True, slots=True)
class FundPriceItemUnknown(_FundPriceItem):
    kind: ClassVar[Literal["unknown"]] = "unknown"
    raw: dict[str, object]
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)
    _raw_body: bytes = field(default=b"", repr=False, compare=False)


FundPriceItem: TypeAlias = FundEtfPrice | FundNavPrice | FundPriceItemUnknown


@dataclass(frozen=True, slots=True)
class PalmoilHistoryUnknown(_PalmoilHistory):
    kind: ClassVar[Literal["unknown"]] = "unknown"
    raw: dict[str, object]
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)
    _raw_body: bytes = field(default=b"", repr=False, compare=False)


PalmoilHistory: TypeAlias = (
    PalmoilScheduleHistory
    | PalmoilMarketHistory
    | PalmoilScalarHistory
    | PalmoilFfbMarketHistory
    | PalmoilHistoryUnknown
)


@dataclass(frozen=True, slots=True)
class PalmoilObservationUnknown(_PalmoilObservation):
    kind: ClassVar[Literal["unknown"]] = "unknown"
    raw: dict[str, object]
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)
    _raw_body: bytes = field(default=b"", repr=False, compare=False)


PalmoilObservation: TypeAlias = (
    PalmoilScheduleObservation
    | PalmoilMarketObservation
    | PalmoilScalarObservation
    | PalmoilFfbObservation
    | PalmoilObservationUnknown
)


@dataclass(frozen=True, slots=True)
class PalmoilPriceUnknown(_PalmoilPrice):
    kind: ClassVar[Literal["unknown"]] = "unknown"
    raw: dict[str, object]
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)
    _raw_body: bytes = field(default=b"", repr=False, compare=False)


PalmoilPrice: TypeAlias = (
    PalmoilSchedulePrice
    | PalmoilMarketPrice
    | PalmoilScalarPrice
    | PalmoilFfbMarketPrice
    | PalmoilPriceUnknown
)


@dataclass(frozen=True, slots=True)
class PalmoilSeriesUnknown(_PalmoilSeries):
    kind: ClassVar[Literal["unknown"]] = "unknown"
    raw: dict[str, object]
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)
    _raw_body: bytes = field(default=b"", repr=False, compare=False)


PalmoilSeries: TypeAlias = (
    PalmoilScheduleSeries | PalmoilScalarSeries | PalmoilSeriesUnknown
)


@dataclass(frozen=True, slots=True)
class PolicyRateUnknown(_PolicyRate):
    kind: ClassVar[Literal["unknown"]] = "unknown"
    raw: dict[str, object]
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)
    _raw_body: bytes = field(default=b"", repr=False, compare=False)


PolicyRate: TypeAlias = PointPolicyRate | RangePolicyRate | PolicyRateUnknown


@dataclass(frozen=True, slots=True)
class PolicyRateObservationUnknown(_PolicyRateObservation):
    kind: ClassVar[Literal["unknown"]] = "unknown"
    raw: dict[str, object]
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)
    _raw_body: bytes = field(default=b"", repr=False, compare=False)


PolicyRateObservation: TypeAlias = (
    PointPolicyRate | RangePolicyRate | PolicyRateObservationUnknown
)


@dataclass(frozen=True, slots=True)
class SeriesPageItemUnknown(_SeriesPageItem):
    kind: ClassVar[Literal["unknown"]] = "unknown"
    raw: dict[str, object]
    meta: ResponseMeta = field(default_factory=ResponseMeta, compare=False)
    _raw_body: bytes = field(default=b"", repr=False, compare=False)


SeriesPageItem: TypeAlias = (
    EarningsSeries
    | BusinessConfidenceSeries
    | ConsumerConfidenceSeries
    | CurrentAccountSeries
    | EmploymentSeries
    | DeflatorSeries
    | GovernmentSeries
    | InvestmentSeries
    | HarmonisedInflationSeries
    | HouseholdSeries
    | IndustrialSeries
    | MoneySupplySeries
    | ProducerSeries
    | PropertyPricesSeries
    | RealGdpSeries
    | RetailSeries
    | SeriesPageItemUnknown
)


def decode_AgencyRating(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> AgencyRating:
    data = read_object(value)
    return AgencyRating(
        outlook=read_str(data["outlook"]) if data.get("outlook") is not None else None,
        rated_on=read_str(data["rated_on"]),
        rating=read_str(data["rating"]),
        source_url=read_str(data["source_url"]),
    )


def decode_AgencyRatings(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> AgencyRatings:
    data = read_object(value)
    return AgencyRatings(
        fitch=decode_AgencyRating(data["fitch"])
        if data.get("fitch") is not None
        else None,
        moodys=decode_AgencyRating(data["moodys"])
        if data.get("moodys") is not None
        else None,
        sp=decode_AgencyRating(data["sp"]) if data.get("sp") is not None else None,
    )


def decode_AgentSignupAccepted(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> AgentSignupAccepted:
    data = read_object(value)
    return AgentSignupAccepted(
        api_key=read_str(data["api_key"]),
        expires_at=read_str(data["expires_at"]),
        message=read_str(data["message"]),
        status=read_str(data["status"]),
        trial_credit_micro=read_int(data["trial_credit_micro"]),
        verify_path=read_str(data["verify_path"]),
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_AgentSignupBlockRequest(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> AgentSignupBlockRequest:
    data = read_object(value)
    return AgentSignupBlockRequest(
        token=read_str(data["token"]),
    )


def decode_AgentSignupBlocked(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> AgentSignupBlocked:
    data = read_object(value)
    return AgentSignupBlocked(
        message=read_str(data["message"]),
        status=read_str(data["status"]),
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_AgentSignupNextStep(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> AgentSignupNextStep:
    data = read_object(value)
    return AgentSignupNextStep(
        call=read_str(data["call"]),
        what=read_str(data["what"]),
    )


def decode_AgentSignupRequest(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> AgentSignupRequest:
    data = read_object(value)
    return AgentSignupRequest(
        agent_name=read_str(data["agent_name"]),
        client=read_str(data["client"]) if data.get("client") is not None else None,
        email=read_str(data["email"]),
    )


def decode_AgentSignupStatus(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> AgentSignupStatus:
    data = read_object(value)
    return AgentSignupStatus(
        attempts_left=read_int(data["attempts_left"])
        if data.get("attempts_left") is not None
        else None,
        code_expires_at=read_str(data["code_expires_at"])
        if data.get("code_expires_at") is not None
        else None,
        expires_at=read_str(data["expires_at"])
        if data.get("expires_at") is not None
        else None,
        next=[decode_AgentSignupNextStep(item0) for item0 in read_list(data["next"])]
        if data.get("next") is not None
        else None,
        state=read_str(data["state"]),
        trial_credit_left_micro=read_int(data["trial_credit_left_micro"])
        if data.get("trial_credit_left_micro") is not None
        else None,
        verified_at=read_str(data["verified_at"])
        if data.get("verified_at") is not None
        else None,
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_AgentSignupVerified(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> AgentSignupVerified:
    data = read_object(value)
    return AgentSignupVerified(
        message=read_str(data["message"]),
        next=[decode_AgentSignupNextStep(item0) for item0 in read_list(data["next"])],
        status=read_str(data["status"]),
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_AgentSignupVerifyRequest(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> AgentSignupVerifyRequest:
    data = read_object(value)
    return AgentSignupVerifyRequest(
        code=read_str(data["code"]),
    )


def decode_AsReportedConcept(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> AsReportedConcept:
    data = read_object(value)
    return AsReportedConcept(
        concept=read_str(data["concept"]),
        label=read_str(data["label"]) if data.get("label") is not None else None,
        standard_items=[read_str(item0) for item0 in read_list(data["standard_items"])],
        taxonomy=read_str(data["taxonomy"]),
        unit=read_str(data["unit"]),
        values=[decode_AsReportedValue(item0) for item0 in read_list(data["values"])],
    )


def decode_AsReportedPage(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> AsReportedPage:
    data = read_object(value)
    return AsReportedPage(
        concepts=[
            decode_AsReportedConcept(item0) for item0 in read_list(data["concepts"])
        ],
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_AsReportedValue(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> AsReportedValue:
    data = read_object(value)
    return AsReportedValue(
        end=read_str(data["end"]),
        start=read_str(data["start"]) if data.get("start") is not None else None,
        value=read_decimal(data["value"]),
    )


def decode_AverageWagesHistory(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> AverageWagesHistory:
    data = read_object(value)
    return AverageWagesHistory(
        country=read_str(data["country"]),
        currency=read_str(data["currency"])
        if data.get("currency") is not None
        else None,
        next_cursor=read_cursor(data["next_cursor"])
        if data.get("next_cursor") is not None
        else None,
        observations=[
            decode_AverageWagesObservation(item0)
            for item0 in read_list(data["observations"])
        ],
        series_id=read_str(data["series_id"]),
        source=decode_SeriesSource(data["source"]),
        unit=read_str(data["unit"]),
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_AverageWagesLatest(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> AverageWagesLatest:
    data = read_object(value)
    return AverageWagesLatest(
        calculated=[read_str(item0) for item0 in read_list(data["calculated"])]
        if data.get("calculated") is not None
        else None,
        country=read_str(data["country"]),
        currency=read_str(data["currency"])
        if data.get("currency") is not None
        else None,
        period=read_str(data["period"]),
        release_status=read_str(data["release_status"])
        if data.get("release_status") is not None
        else None,
        released_on=read_str(data["released_on"])
        if data.get("released_on") is not None
        else None,
        series_id=read_str(data["series_id"]),
        source=decode_SeriesSource(data["source"]),
        status=read_str(data["status"]) if data.get("status") is not None else None,
        unit=read_str(data["unit"]),
        value=read_decimal(data["value"]),
        year_over_year=read_decimal(data["year_over_year"])
        if data.get("year_over_year") is not None
        else None,
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_AverageWagesObservation(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> AverageWagesObservation:
    data = read_object(value)
    return AverageWagesObservation(
        calculated=[read_str(item0) for item0 in read_list(data["calculated"])]
        if data.get("calculated") is not None
        else None,
        period=read_str(data["period"]),
        release_status=read_str(data["release_status"])
        if data.get("release_status") is not None
        else None,
        status=read_str(data["status"]) if data.get("status") is not None else None,
        value=read_decimal(data["value"]),
        year_over_year=read_decimal(data["year_over_year"])
        if data.get("year_over_year") is not None
        else None,
    )


def decode_BarIndicator(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> BarIndicator:
    data = read_object(value)
    return BarIndicator(
        adx=read_decimal(data["adx"]) if data.get("adx") is not None else None,
        atr=read_decimal(data["atr"]) if data.get("atr") is not None else None,
        cci=read_decimal(data["cci"]) if data.get("cci") is not None else None,
        d_values=read_decimal(data["d_values"])
        if data.get("d_values") is not None
        else None,
        divergence=read_decimal(data["divergence"])
        if data.get("divergence") is not None
        else None,
        dmi=read_decimal(data["dmi"]) if data.get("dmi") is not None else None,
        ema=read_decimal(data["ema"]) if data.get("ema") is not None else None,
        fastdline=read_decimal(data["fastdline"])
        if data.get("fastdline") is not None
        else None,
        fastkline=read_decimal(data["fastkline"])
        if data.get("fastkline") is not None
        else None,
        k_values=read_decimal(data["k_values"])
        if data.get("k_values") is not None
        else None,
        lband=read_decimal(data["lband"]) if data.get("lband") is not None else None,
        macd=read_decimal(data["macd"]) if data.get("macd") is not None else None,
        mband=read_decimal(data["mband"]) if data.get("mband") is not None else None,
        rsi=read_decimal(data["rsi"]) if data.get("rsi") is not None else None,
        sar=read_decimal(data["sar"]) if data.get("sar") is not None else None,
        signal=read_decimal(data["signal"]) if data.get("signal") is not None else None,
        sma=read_decimal(data["sma"]) if data.get("sma") is not None else None,
        uband=read_decimal(data["uband"]) if data.get("uband") is not None else None,
        wma=read_decimal(data["wma"]) if data.get("wma") is not None else None,
    )


def decode_BarIndicatorParameters(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> BarIndicatorParameters:
    data = read_object(value)
    return BarIndicatorParameters(
        acceleration=read_str(data["acceleration"])
        if data.get("acceleration") is not None
        else None,
        fast_dperiod=read_int(data["fast_dperiod"])
        if data.get("fast_dperiod") is not None
        else None,
        fast_kperiod=read_int(data["fast_kperiod"])
        if data.get("fast_kperiod") is not None
        else None,
        fast_period=read_int(data["fast_period"])
        if data.get("fast_period") is not None
        else None,
        function=read_str(data["function"]),
        maximum=read_str(data["maximum"]) if data.get("maximum") is not None else None,
        methodology_url=read_str(data["methodology_url"])
        if data.get("methodology_url") is not None
        else None,
        period=read_int(data["period"]) if data.get("period") is not None else None,
        signal_period=read_int(data["signal_period"])
        if data.get("signal_period") is not None
        else None,
        slow_dperiod=read_int(data["slow_dperiod"])
        if data.get("slow_dperiod") is not None
        else None,
        slow_kperiod=read_int(data["slow_kperiod"])
        if data.get("slow_kperiod") is not None
        else None,
        slow_period=read_int(data["slow_period"])
        if data.get("slow_period") is not None
        else None,
    )


def decode_BinaryEvent(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> BinaryEvent:
    data = read_object(value)
    return BinaryEvent(
        as_of=read_str(data["as_of"]) if data.get("as_of") is not None else None,
        benchmark=read_str(data["benchmark"])
        if data.get("benchmark") is not None
        else None,
        closes_at=read_str(data["closes_at"])
        if data.get("closes_at") is not None
        else None,
        commodity_key=read_str(data["commodity_key"])
        if data.get("commodity_key") is not None
        else None,
        event_id=read_str(data["event_id"]),
        labels=decode_BinaryLabels(data["labels"])
        if data.get("labels") is not None
        else None,
        price_currency=read_str(data["price_currency"])
        if data.get("price_currency") is not None
        else None,
        probability=read_str(data["probability"])
        if data.get("probability") is not None
        else None,
        question=read_str(data["question"]),
        quotes=[decode_Quote(item0) for item0 in read_list(data["quotes"])],
        release_id=read_str(data["release_id"])
        if data.get("release_id") is not None
        else None,
        resolution=read_str(data["resolution"]),
        resolves_at=read_str(data["resolves_at"])
        if data.get("resolves_at") is not None
        else None,
        resolves_with=read_str(data["resolves_with"])
        if data.get("resolves_with") is not None
        else None,
        result=decode_PredictionResult(data["result"])
        if data.get("result") is not None
        else None,
        stale=read_bool(data["stale"]) if data.get("stale") is not None else None,
        status=read_str(data["status"]),
        topic_id=read_str(data["topic_id"]),
        unit=read_str(data["unit"]) if data.get("unit") is not None else None,
        unit_key=read_str(data["unit_key"])
        if data.get("unit_key") is not None
        else None,
        venues=[decode_PredictionVenue(item0) for item0 in read_list(data["venues"])],
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_BinaryLabels(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> BinaryLabels:
    data = read_object(value)
    return BinaryLabels(
        no=read_str(data["no"]),
        yes=read_str(data["yes"]),
    )


def decode_BusinessAddress(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> BusinessAddress:
    data = read_object(value)
    return BusinessAddress(
        city=read_str(data["city"]) if data.get("city") is not None else None,
        postal_code=read_str(data["postal_code"])
        if data.get("postal_code") is not None
        else None,
        state_or_country=read_str(data["state_or_country"])
        if data.get("state_or_country") is not None
        else None,
        street=read_str(data["street"]) if data.get("street") is not None else None,
        street2=read_str(data["street2"]) if data.get("street2") is not None else None,
    )


def decode_BusinessConfidenceHistory(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> BusinessConfidenceHistory:
    data = read_object(value)
    return BusinessConfidenceHistory(
        country=read_str(data["country"]),
        currency=read_str(data["currency"])
        if data.get("currency") is not None
        else None,
        neutral_value=read_decimal(data["neutral_value"])
        if data.get("neutral_value") is not None
        else None,
        next_cursor=read_cursor(data["next_cursor"])
        if data.get("next_cursor") is not None
        else None,
        observations=[
            decode_SignedDepthObservation(item0)
            for item0 in read_list(data["observations"])
        ],
        population_scope=read_str(data["population_scope"]),
        seasonal_adjustment=read_str(data["seasonal_adjustment"]),
        series_id=read_str(data["series_id"]),
        source=decode_SeriesSource(data["source"]),
        statistic=read_str(data["statistic"]),
        survey_id=read_str(data["survey_id"]),
        unit=read_str(data["unit"]),
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_BusinessConfidenceLatest(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> BusinessConfidenceLatest:
    data = read_object(value)
    return BusinessConfidenceLatest(
        country=read_str(data["country"]),
        currency=read_str(data["currency"])
        if data.get("currency") is not None
        else None,
        neutral_value=read_decimal(data["neutral_value"])
        if data.get("neutral_value") is not None
        else None,
        period=read_str(data["period"]),
        population_scope=read_str(data["population_scope"]),
        release_status=read_str(data["release_status"])
        if data.get("release_status") is not None
        else None,
        released_on=read_str(data["released_on"])
        if data.get("released_on") is not None
        else None,
        seasonal_adjustment=read_str(data["seasonal_adjustment"]),
        series_id=read_str(data["series_id"]),
        source=decode_SeriesSource(data["source"]),
        statistic=read_str(data["statistic"]),
        status=read_str(data["status"]) if data.get("status") is not None else None,
        survey_id=read_str(data["survey_id"]),
        unit=read_str(data["unit"]),
        value=read_decimal(data["value"]),
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_BusinessConfidenceSeries(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> BusinessConfidenceSeries:
    data = read_object(value)
    return BusinessConfidenceSeries(
        country=read_str(data["country"]),
        currency=read_str(data["currency"])
        if data.get("currency") is not None
        else None,
        definition=decode_ConfidenceDefinition(data["definition"]),
        family=read_str(data["family"]),
        first_period=read_str(data["first_period"])
        if data.get("first_period") is not None
        else None,
        frequency=read_str(data["frequency"]),
        is_default=read_bool(data["is_default"])
        if data.get("is_default") is not None
        else None,
        last_period=read_str(data["last_period"])
        if data.get("last_period") is not None
        else None,
        name=read_str(data["name"]),
        series_id=read_str(data["series_id"]),
        unit=read_str(data["unit"]),
    )


def decode_BusinessDays(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> BusinessDays:
    data = read_object(value)
    return BusinessDays(
        add=read_int(data["add"]) if data.get("add") is not None else None,
        business_days=read_int(data["business_days"])
        if data.get("business_days") is not None
        else None,
        country=read_str(data["country"]),
        date=read_str(data["date"]) if data.get("date") is not None else None,
        from_=read_str(data["from"]),
        source=read_str(data["source"]),
        to=read_str(data["to"]) if data.get("to") is not None else None,
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_CalculatorIndex(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> CalculatorIndex:
    data = read_object(value)
    return CalculatorIndex(
        index_base=read_str(data["index_base"]),
        period=read_str(data["period"]),
        value=read_decimal(data["value"]),
    )


def decode_CalculatorSource(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> CalculatorSource:
    data = read_object(value)
    return CalculatorSource(
        distributor=read_str(data["distributor"]),
        publisher=read_str(data["publisher"]),
    )


def decode_CalendarCoverage(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> CalendarCoverage:
    data = read_object(value)
    return CalendarCoverage(
        scope=read_str(data["scope"]),
        subdivision_codes=[
            read_str(item0) for item0 in read_list(data["subdivision_codes"])
        ]
        if data.get("subdivision_codes") is not None
        else None,
    )


def decode_CalendarHoliday(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> CalendarHoliday:
    data = read_object(value)
    return CalendarHoliday(
        date=read_str(data["date"]),
        date_status=read_str(data["date_status"])
        if data.get("date_status") is not None
        else None,
        holiday_key=read_str(data["holiday_key"]),
        local_name=read_str(data["local_name"])
        if data.get("local_name") is not None
        else None,
        name=read_str(data["name"]),
        observed=read_bool(data["observed"])
        if data.get("observed") is not None
        else None,
        scope=read_str(data["scope"]),
        subdivision_codes=[
            read_str(item0) for item0 in read_list(data["subdivision_codes"])
        ]
        if data.get("subdivision_codes") is not None
        else None,
    )


def decode_CalendarHolidays(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> CalendarHolidays:
    data = read_object(value)
    return CalendarHolidays(
        country=read_str(data["country"]),
        coverage=[
            decode_CalendarCoverage(item0) for item0 in read_list(data["coverage"])
        ],
        holidays=[
            decode_CalendarHoliday(item0) for item0 in read_list(data["holidays"])
        ],
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_CalendarHolidaysOnDate(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> CalendarHolidaysOnDate:
    data = read_object(value)
    return CalendarHolidaysOnDate(
        country=read_str(data["country"]),
        coverage=[
            decode_CalendarCoverage(item0) for item0 in read_list(data["coverage"])
        ],
        holidays=[
            decode_CalendarHoliday(item0) for item0 in read_list(data["holidays"])
        ],
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_CalendarNextHoliday(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> CalendarNextHoliday:
    data = read_object(value)
    return CalendarNextHoliday(
        country=read_str(data["country"]),
        coverage=[
            decode_CalendarCoverage(item0) for item0 in read_list(data["coverage"])
        ],
        holiday=decode_CalendarHoliday(data["holiday"])
        if data.get("holiday") is not None
        else None,
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_CalendarSource(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> CalendarSource:
    data = read_object(value)
    return CalendarSource(
        date_basis=read_str(data["date_basis"])
        if data.get("date_basis") is not None
        else None,
        last_attempt_failed=read_bool(data["last_attempt_failed"]),
        last_checked_at=read_str(data["last_checked_at"])
        if data.get("last_checked_at") is not None
        else None,
        publisher=read_str(data["publisher"])
        if data.get("publisher") is not None
        else None,
    )


def decode_CalendarSubscriptionCreated(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> CalendarSubscriptionCreated:
    data = read_object(value)
    return CalendarSubscriptionCreated(
        expires_at=read_str(data["expires_at"]),
        subscription_id=read_str(data["subscription_id"]),
        url=read_str(data["url"]),
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_CalendarSubscriptionInput(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> CalendarSubscriptionInput:
    data = read_object(value)
    return CalendarSubscriptionInput(
        countries=[read_str(item0) for item0 in read_list(data["countries"])],
        end_date=read_str(data["end_date"]),
        families=[read_str(item0) for item0 in read_list(data["families"])]
        if data.get("families") is not None
        else None,
        include_holidays=read_bool(data["include_holidays"])
        if data.get("include_holidays") is not None
        else None,
        include_releases=read_bool(data["include_releases"])
        if data.get("include_releases") is not None
        else None,
        scope=read_str(data["scope"]) if data.get("scope") is not None else None,
        start_date=read_str(data["start_date"]),
    )


def decode_CapitalFlow(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> CapitalFlow:
    data = read_object(value)
    return CapitalFlow(
        country=read_str(data["country"]),
        fetched_at=read_str(data["fetched_at"]),
        indicator=read_str(data["indicator"]),
        licence_url=read_str(data["licence_url"]),
        series_id=read_str(data["series_id"]),
        source=read_str(data["source"]),
        source_updated=read_str(data["source_updated"])
        if data.get("source_updated") is not None
        else None,
        stale=read_bool(data["stale"]),
        unit=read_str(data["unit"]),
        value=read_decimal(data["value"]),
        year=read_int(data["year"]),
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_CapitalFlowHistory(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> CapitalFlowHistory:
    data = read_object(value)
    return CapitalFlowHistory(
        country=read_str(data["country"]),
        fetched_at=read_str(data["fetched_at"]),
        indicator=read_str(data["indicator"]),
        licence_url=read_str(data["licence_url"]),
        observations=[
            decode_CapitalFlowValue(item0) for item0 in read_list(data["observations"])
        ],
        series_id=read_str(data["series_id"]),
        source=read_str(data["source"]),
        source_updated=read_str(data["source_updated"])
        if data.get("source_updated") is not None
        else None,
        stale=read_bool(data["stale"]),
        unit=read_str(data["unit"]),
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_CapitalFlowValue(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> CapitalFlowValue:
    data = read_object(value)
    return CapitalFlowValue(
        value=read_decimal(data["value"]),
        year=read_int(data["year"]),
    )


def decode_CatalogueBulkLatest(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> CatalogueBulkLatest:
    data = read_object(value)
    return CatalogueBulkLatest(
        missing=[read_str(item0) for item0 in read_list(data["missing"])],
        observations=[
            decode_CatalogueLatest(item0) for item0 in read_list(data["observations"])
        ],
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_CatalogueEntry(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> CatalogueEntry:
    data = read_object(value)
    return CatalogueEntry(
        country=read_str(data["country"]) if data.get("country") is not None else None,
        first_period=read_str(data["first_period"])
        if data.get("first_period") is not None
        else None,
        frequency=read_str(data["frequency"])
        if data.get("frequency") is not None
        else None,
        id=read_str(data["id"]) if data.get("id") is not None else None,
        id_template=read_str(data["id_template"])
        if data.get("id_template") is not None
        else None,
        last_period=read_str(data["last_period"])
        if data.get("last_period") is not None
        else None,
        source=read_str(data["source"]),
        title=read_str(data["title"]),
        unit_label=read_str(data["unit_label"])
        if data.get("unit_label") is not None
        else None,
    )


def decode_CatalogueHistory(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> CatalogueHistory:
    data = read_object(value)
    return CatalogueHistory(
        attribution=read_str(data["attribution"]),
        base_period=read_str(data["base_period"])
        if data.get("base_period") is not None
        else None,
        country=read_str(data["country"]) if data.get("country") is not None else None,
        currency=read_str(data["currency"])
        if data.get("currency") is not None
        else None,
        fetched_at=read_str(data["fetched_at"]),
        frequency=read_str(data["frequency"]),
        id=read_str(data["id"]),
        licence_url=read_str(data["licence_url"]),
        next_cursor=read_cursor(data["next_cursor"])
        if data.get("next_cursor") is not None
        else None,
        observations=[
            decode_ResourceObservation(item0)
            for item0 in read_list(data["observations"])
        ],
        scale=read_str(data["scale"]) if data.get("scale") is not None else None,
        seasonal_adjustment=read_str(data["seasonal_adjustment"]),
        stale=read_bool(data["stale"]) if data.get("stale") is not None else None,
        title=read_str(data["title"]),
        unit=read_str(data["unit"]),
        unit_label=read_str(data["unit_label"]),
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_CatalogueLatest(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> CatalogueLatest:
    data = read_object(value)
    return CatalogueLatest(
        attribution=read_str(data["attribution"]),
        base_period=read_str(data["base_period"])
        if data.get("base_period") is not None
        else None,
        country=read_str(data["country"]) if data.get("country") is not None else None,
        currency=read_str(data["currency"])
        if data.get("currency") is not None
        else None,
        fetched_at=read_str(data["fetched_at"]),
        first_reported_at=read_str(data["first_reported_at"])
        if data.get("first_reported_at") is not None
        else None,
        frequency=read_str(data["frequency"]),
        id=read_str(data["id"]),
        licence_url=read_str(data["licence_url"]),
        period=read_str(data["period"]),
        released_on=read_str(data["released_on"])
        if data.get("released_on") is not None
        else None,
        scale=read_str(data["scale"]) if data.get("scale") is not None else None,
        seasonal_adjustment=read_str(data["seasonal_adjustment"]),
        stale=read_bool(data["stale"]) if data.get("stale") is not None else None,
        status=read_str(data["status"]) if data.get("status") is not None else None,
        title=read_str(data["title"]),
        unit=read_str(data["unit"]),
        unit_label=read_str(data["unit_label"]),
        value=read_decimal(data["value"]),
    )


def decode_CatalogueSearchPage(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> CatalogueSearchPage:
    data = read_object(value)
    return CatalogueSearchPage(
        next_cursor=read_cursor(data["next_cursor"])
        if data.get("next_cursor") is not None
        else None,
        results=[decode_CatalogueEntry(item0) for item0 in read_list(data["results"])],
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_CatalogueSeries(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> CatalogueSeries:
    data = read_object(value)
    return CatalogueSeries(
        attribution=read_str(data["attribution"]),
        base_period=read_str(data["base_period"])
        if data.get("base_period") is not None
        else None,
        country=read_str(data["country"]) if data.get("country") is not None else None,
        currency=read_str(data["currency"])
        if data.get("currency") is not None
        else None,
        fetched_at=read_str(data["fetched_at"]),
        first_period=read_str(data["first_period"]),
        frequency=read_str(data["frequency"]),
        id=read_str(data["id"]),
        last_period=read_str(data["last_period"]),
        licence_url=read_str(data["licence_url"]),
        scale=read_str(data["scale"]) if data.get("scale") is not None else None,
        seasonal_adjustment=read_str(data["seasonal_adjustment"]),
        stale=read_bool(data["stale"]) if data.get("stale") is not None else None,
        title=read_str(data["title"]),
        unit=read_str(data["unit"]),
        unit_label=read_str(data["unit_label"]),
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_CentralBankBalanceSheet(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> CentralBankBalanceSheet:
    data = read_object(value)
    return CentralBankBalanceSheet(
        country=read_str(data["country"]),
        currency=read_str(data["currency"]),
        period=read_str(data["period"]),
        released_on=read_str(data["released_on"]),
        scale=read_str(data["scale"]),
        value=read_decimal(data["value"]),
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_CentralBankMeeting(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> CentralBankMeeting:
    data = read_object(value)
    return CentralBankMeeting(
        ends_on=read_str(data["ends_on"]),
        kind=read_str(data["kind"]),
        starts_on=read_str(data["starts_on"])
        if data.get("starts_on") is not None
        else None,
    )


def decode_CentralBankReserves(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> CentralBankReserves:
    data = read_object(value)
    return CentralBankReserves(
        country=read_str(data["country"]),
        currency=read_str(data["currency"]),
        period=read_str(data["period"]),
        released_on=read_str(data["released_on"]),
        scale=read_str(data["scale"]),
        value=read_decimal(data["value"]),
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_CommodityBar(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> CommodityBar:
    data = read_object(value)
    return CommodityBar(
        close=read_decimal(data["close"]),
        high=read_decimal(data["high"]) if data.get("high") is not None else None,
        low=read_decimal(data["low"]) if data.get("low") is not None else None,
        open=read_decimal(data["open"]) if data.get("open") is not None else None,
        timestamp=read_str(data["timestamp"]),
    )


def decode_CommodityBars(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> CommodityBars:
    data = read_object(value)
    return CommodityBars(
        bars=[decode_CommodityBar(item0) for item0 in read_list(data["bars"])],
        benchmark=read_str(data["benchmark"])
        if data.get("benchmark") is not None
        else None,
        commodity_key=read_str(data["commodity_key"]),
        currency=read_str(data["currency"]),
        end=read_str(data["end"]) if data.get("end") is not None else None,
        next_cursor=read_cursor(data["next_cursor"])
        if data.get("next_cursor") is not None
        else None,
        start=read_str(data["start"]) if data.get("start") is not None else None,
        symbol=read_str(data["symbol"]),
        unit=read_str(data["unit"]),
        unit_key=read_str(data["unit_key"]),
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_CommodityOilPalmFfbAgePrice(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> CommodityOilPalmFfbAgePrice:
    data = read_object(value)
    return CommodityOilPalmFfbAgePrice(
        price=read_decimal(data["price"]),
        tree_age_max_years=read_int(data["tree_age_max_years"]),
        tree_age_min_years=read_int(data["tree_age_min_years"]),
    )


def decode_CommoditySpot(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> CommoditySpot:
    data = read_object(value)
    return CommoditySpot(
        benchmark=read_str(data["benchmark"])
        if data.get("benchmark") is not None
        else None,
        commodity_key=read_str(data["commodity_key"]),
        currency=read_str(data["currency"]),
        price=read_decimal(data["price"]),
        stale=read_bool(data["stale"]),
        symbol=read_str(data["symbol"]),
        timestamp=read_str(data["timestamp"]),
        unit=read_str(data["unit"]),
        unit_key=read_str(data["unit_key"]),
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_CompanyFund(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> CompanyFund:
    data = read_object(value)
    return CompanyFund(
        amendment=read_bool(data["amendment"])
        if data.get("amendment") is not None
        else None,
        as_of=read_str(data["as_of"]),
        asset_category=read_str(data["asset_category"]),
        asset_class=read_str(data["asset_class"]),
        balance=read_decimal(data["balance"])
        if data.get("balance") is not None
        else None,
        balance_unit=read_str(data["balance_unit"])
        if data.get("balance_unit") is not None
        else None,
        country=read_str(data["country"]) if data.get("country") is not None else None,
        currency=read_str(data["currency"])
        if data.get("currency") is not None
        else None,
        debt=decode_DebtTerms(data["debt"]) if data.get("debt") is not None else None,
        derivative_type=read_str(data["derivative_type"])
        if data.get("derivative_type") is not None
        else None,
        exchange_rate=read_decimal(data["exchange_rate"])
        if data.get("exchange_rate") is not None
        else None,
        fair_value_level=read_str(data["fair_value_level"])
        if data.get("fair_value_level") is not None
        else None,
        filed=read_str(data["filed"]),
        filing_id=read_str(data["filing_id"]),
        form=read_str(data["form"]),
        fund=read_str(data["fund"]) if data.get("fund") is not None else None,
        fund_id=read_str(data["fund_id"]),
        isin=read_str(data["isin"]) if data.get("isin") is not None else None,
        issuer=read_str(data["issuer"]),
        issuer_type=read_str(data["issuer_type"])
        if data.get("issuer_type") is not None
        else None,
        lei=read_str(data["lei"]) if data.get("lei") is not None else None,
        net_assets=read_decimal(data["net_assets"])
        if data.get("net_assets") is not None
        else None,
        percent_of_net_assets=read_decimal(data["percent_of_net_assets"])
        if data.get("percent_of_net_assets") is not None
        else None,
        position=read_str(data["position"])
        if data.get("position") is not None
        else None,
        registrant=read_str(data["registrant"])
        if data.get("registrant") is not None
        else None,
        restricted=read_bool(data["restricted"])
        if data.get("restricted") is not None
        else None,
        securities_lending=decode_SecuritiesLending(data["securities_lending"])
        if data.get("securities_lending") is not None
        else None,
        tickers=[read_str(item0) for item0 in read_list(data["tickers"])],
        title=read_str(data["title"]) if data.get("title") is not None else None,
        value=read_decimal(data["value"]) if data.get("value") is not None else None,
        value_currency=read_str(data["value_currency"])
        if data.get("value_currency") is not None
        else None,
    )


def decode_CompanyFundsPage(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> CompanyFundsPage:
    data = read_object(value)
    return CompanyFundsPage(
        built_at=read_str(data["built_at"])
        if data.get("built_at") is not None
        else None,
        funds=[decode_CompanyFund(item0) for item0 in read_list(data["funds"])],
        id=read_str(data["id"]),
        next_cursor=read_cursor(data["next_cursor"])
        if data.get("next_cursor") is not None
        else None,
        period=read_str(data["period"]) if data.get("period") is not None else None,
        periods=[read_str(item0) for item0 in read_list(data["periods"])],
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_CompanyIndustry(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> CompanyIndustry:
    data = read_object(value)
    return CompanyIndustry(
        industry=read_str(data["industry"])
        if data.get("industry") is not None
        else None,
        isic=read_str(data["isic"]) if data.get("isic") is not None else None,
        sector=read_str(data["sector"]) if data.get("sector") is not None else None,
        source_code=read_str(data["source_code"])
        if data.get("source_code") is not None
        else None,
        source_scheme=read_str(data["source_scheme"])
        if data.get("source_scheme") is not None
        else None,
    )


def decode_CompanyNameSpan(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> CompanyNameSpan:
    data = read_object(value)
    return CompanyNameSpan(
        from_=read_str(data["from"]) if data.get("from") is not None else None,
        name=read_str(data["name"]),
        to=read_str(data["to"]) if data.get("to") is not None else None,
    )


def decode_CompanyRelation(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> CompanyRelation:
    data = read_object(value)
    return CompanyRelation(
        id=read_str(data["id"]),
        kind=read_str(data["kind"]),
    )


def decode_CompanySearchHit(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> CompanySearchHit:
    data = read_object(value)
    return CompanySearchHit(
        code=read_str(data["code"]) if data.get("code") is not None else None,
        country=read_str(data["country"]) if data.get("country") is not None else None,
        delisted=read_bool(data["delisted"])
        if data.get("delisted") is not None
        else None,
        former_code=read_bool(data["former_code"])
        if data.get("former_code") is not None
        else None,
        former_name=read_str(data["former_name"])
        if data.get("former_name") is not None
        else None,
        id=read_str(data["id"]),
        matched=read_str(data["matched"]) if data.get("matched") is not None else None,
        mic=read_str(data["mic"]) if data.get("mic") is not None else None,
        name=read_str(data["name"]),
    )


def decode_CompanySearchPage(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> CompanySearchPage:
    data = read_object(value)
    return CompanySearchPage(
        companies=[
            decode_CompanySearchHit(item0) for item0 in read_list(data["companies"])
        ],
        coverage=[
            decode_RegistryCoverage(item0) for item0 in read_list(data["coverage"])
        ]
        if data.get("coverage") is not None
        else None,
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_CompanySecurity(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> CompanySecurity:
    data = read_object(value)
    return CompanySecurity(
        adr_ratio=read_decimal(data["adr_ratio"])
        if data.get("adr_ratio") is not None
        else None,
        class_=read_str(data["class"]),
        figi=read_str(data["figi"]) if data.get("figi") is not None else None,
        isin=read_str(data["isin"]) if data.get("isin") is not None else None,
        listings=[
            decode_SecurityListing(item0) for item0 in read_list(data["listings"])
        ],
        primary=read_bool(data["primary"]) if data.get("primary") is not None else None,
        title=read_str(data["title"]) if data.get("title") is not None else None,
        type=read_str(data["type"]),
    )


def decode_CompanyWithListings(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> CompanyWithListings:
    data = read_object(value)
    return CompanyWithListings(
        country=read_str(data["country"]) if data.get("country") is not None else None,
        delisted=read_bool(data["delisted"])
        if data.get("delisted") is not None
        else None,
        fiscal_year_end=read_str(data["fiscal_year_end"])
        if data.get("fiscal_year_end") is not None
        else None,
        id=read_str(data["id"]),
        industry=decode_CompanyIndustry(data["industry"])
        if data.get("industry") is not None
        else None,
        jp_corporate_number=read_str(data["jp_corporate_number"])
        if data.get("jp_corporate_number") is not None
        else None,
        lei=read_str(data["lei"]) if data.get("lei") is not None else None,
        listings=[read_str(item0) for item0 in read_list(data["listings"])]
        if data.get("listings") is not None
        else None,
        name=read_str(data["name"]),
        names=[decode_CompanyNameSpan(item0) for item0 in read_list(data["names"])],
        related=[decode_CompanyRelation(item0) for item0 in read_list(data["related"])],
        securities=[
            decode_CompanySecurity(item0) for item0 in read_list(data["securities"])
        ],
        standard=read_str(data["standard"])
        if data.get("standard") is not None
        else None,
        standard_variant=read_str(data["standard_variant"])
        if data.get("standard_variant") is not None
        else None,
        status_date=read_str(data["status_date"])
        if data.get("status_date") is not None
        else None,
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_Composition(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> Composition:
    data = read_object(value)
    return Composition(
        asset_class=read_str(data["asset_class"]),
        holdings=read_int(data["holdings"]),
        percent_of_net_assets=read_decimal(data["percent_of_net_assets"])
        if data.get("percent_of_net_assets") is not None
        else None,
        value=read_decimal(data["value"]) if data.get("value") is not None else None,
    )


def decode_ConfidenceDefinition(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> ConfidenceDefinition:
    data = read_object(value)
    return ConfidenceDefinition(
        neutral_value=read_decimal(data["neutral_value"])
        if data.get("neutral_value") is not None
        else None,
        population_scope=read_str(data["population_scope"]),
        seasonal_adjustment=read_str(data["seasonal_adjustment"]),
        statistic=read_str(data["statistic"]),
        survey_id=read_str(data["survey_id"]),
    )


def decode_ConsumerConfidenceHistory(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> ConsumerConfidenceHistory:
    data = read_object(value)
    return ConsumerConfidenceHistory(
        country=read_str(data["country"]),
        currency=read_str(data["currency"])
        if data.get("currency") is not None
        else None,
        neutral_value=read_decimal(data["neutral_value"])
        if data.get("neutral_value") is not None
        else None,
        next_cursor=read_cursor(data["next_cursor"])
        if data.get("next_cursor") is not None
        else None,
        observations=[
            decode_SignedDepthObservation(item0)
            for item0 in read_list(data["observations"])
        ],
        population_scope=read_str(data["population_scope"]),
        seasonal_adjustment=read_str(data["seasonal_adjustment"]),
        series_id=read_str(data["series_id"]),
        source=decode_SeriesSource(data["source"]),
        statistic=read_str(data["statistic"]),
        survey_id=read_str(data["survey_id"]),
        unit=read_str(data["unit"]),
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_ConsumerConfidenceLatest(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> ConsumerConfidenceLatest:
    data = read_object(value)
    return ConsumerConfidenceLatest(
        country=read_str(data["country"]),
        currency=read_str(data["currency"])
        if data.get("currency") is not None
        else None,
        neutral_value=read_decimal(data["neutral_value"])
        if data.get("neutral_value") is not None
        else None,
        period=read_str(data["period"]),
        population_scope=read_str(data["population_scope"]),
        release_status=read_str(data["release_status"])
        if data.get("release_status") is not None
        else None,
        released_on=read_str(data["released_on"])
        if data.get("released_on") is not None
        else None,
        seasonal_adjustment=read_str(data["seasonal_adjustment"]),
        series_id=read_str(data["series_id"]),
        source=decode_SeriesSource(data["source"]),
        statistic=read_str(data["statistic"]),
        status=read_str(data["status"]) if data.get("status") is not None else None,
        survey_id=read_str(data["survey_id"]),
        unit=read_str(data["unit"]),
        value=read_decimal(data["value"]),
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_ConsumerConfidenceSeries(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> ConsumerConfidenceSeries:
    data = read_object(value)
    return ConsumerConfidenceSeries(
        country=read_str(data["country"]),
        currency=read_str(data["currency"])
        if data.get("currency") is not None
        else None,
        definition=decode_ConfidenceDefinition(data["definition"]),
        family=read_str(data["family"]),
        first_period=read_str(data["first_period"])
        if data.get("first_period") is not None
        else None,
        frequency=read_str(data["frequency"]),
        is_default=read_bool(data["is_default"])
        if data.get("is_default") is not None
        else None,
        last_period=read_str(data["last_period"])
        if data.get("last_period") is not None
        else None,
        name=read_str(data["name"]),
        series_id=read_str(data["series_id"]),
        unit=read_str(data["unit"]),
    )


def decode_ConvertDatesResponse(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> ConvertDatesResponse:
    data = read_object(value)
    return ConvertDatesResponse(
        bengali=decode_SolarDate(data["bengali"])
        if data.get("bengali") is not None
        else None,
        chinese=decode_LunisolarDate(data["chinese"])
        if data.get("chinese") is not None
        else None,
        date=read_str(data["date"]),
        hijri=decode_HijriDate(data["hijri"])
        if data.get("hijri") is not None
        else None,
        hindu=decode_HinduDate(data["hindu"])
        if data.get("hindu") is not None
        else None,
        indian_national=decode_SolarDate(data["indian_national"])
        if data.get("indian_national") is not None
        else None,
        japanese=decode_JapaneseDate(data["japanese"])
        if data.get("japanese") is not None
        else None,
        korean=decode_LunisolarDate(data["korean"])
        if data.get("korean") is not None
        else None,
        malayalam=decode_SolarDate(data["malayalam"])
        if data.get("malayalam") is not None
        else None,
        nepali=decode_SolarDate(data["nepali"])
        if data.get("nepali") is not None
        else None,
        odia=decode_SolarDate(data["odia"]) if data.get("odia") is not None else None,
        persian=decode_PersianDate(data["persian"])
        if data.get("persian") is not None
        else None,
        tamil=decode_SolarDate(data["tamil"])
        if data.get("tamil") is not None
        else None,
        vietnamese=decode_LunisolarDate(data["vietnamese"])
        if data.get("vietnamese") is not None
        else None,
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_CoreInflation(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> CoreInflation:
    data = read_object(value)
    return CoreInflation(
        calculated=[read_str(item0) for item0 in read_list(data["calculated"])]
        if data.get("calculated") is not None
        else None,
        country=read_str(data["country"]),
        index_base=read_str(data["index_base"]),
        month_over_month=read_decimal(data["month_over_month"])
        if data.get("month_over_month") is not None
        else None,
        month_over_month_seasonally_adjusted=read_bool(
            data["month_over_month_seasonally_adjusted"]
        )
        if data.get("month_over_month_seasonally_adjusted") is not None
        else None,
        period=read_str(data["period"]),
        quarter_over_quarter=read_decimal(data["quarter_over_quarter"])
        if data.get("quarter_over_quarter") is not None
        else None,
        quarter_over_quarter_seasonally_adjusted=read_bool(
            data["quarter_over_quarter_seasonally_adjusted"]
        )
        if data.get("quarter_over_quarter_seasonally_adjusted") is not None
        else None,
        released_on=read_str(data["released_on"]),
        seasonally_adjusted_value=read_decimal(data["seasonally_adjusted_value"])
        if data.get("seasonally_adjusted_value") is not None
        else None,
        source=decode_SeriesSource(data["source"])
        if data.get("source") is not None
        else None,
        value=read_decimal(data["value"]),
        year_over_year=read_decimal(data["year_over_year"])
        if data.get("year_over_year") is not None
        else None,
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_CoreInflationHistory(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> CoreInflationHistory:
    data = read_object(value)
    return CoreInflationHistory(
        country=read_str(data["country"]),
        index_base=read_str(data["index_base"]),
        next_cursor=read_cursor(data["next_cursor"])
        if data.get("next_cursor") is not None
        else None,
        observations=[
            decode_CoreInflationObservation(item0)
            for item0 in read_list(data["observations"])
        ],
        source=decode_SeriesSource(data["source"])
        if data.get("source") is not None
        else None,
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_CoreInflationObservation(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> CoreInflationObservation:
    data = read_object(value)
    return CoreInflationObservation(
        calculated=[read_str(item0) for item0 in read_list(data["calculated"])]
        if data.get("calculated") is not None
        else None,
        month_over_month=read_decimal(data["month_over_month"])
        if data.get("month_over_month") is not None
        else None,
        month_over_month_seasonally_adjusted=read_bool(
            data["month_over_month_seasonally_adjusted"]
        )
        if data.get("month_over_month_seasonally_adjusted") is not None
        else None,
        period=read_str(data["period"]),
        quarter_over_quarter=read_decimal(data["quarter_over_quarter"])
        if data.get("quarter_over_quarter") is not None
        else None,
        quarter_over_quarter_seasonally_adjusted=read_bool(
            data["quarter_over_quarter_seasonally_adjusted"]
        )
        if data.get("quarter_over_quarter_seasonally_adjusted") is not None
        else None,
        seasonally_adjusted_value=read_decimal(data["seasonally_adjusted_value"])
        if data.get("seasonally_adjusted_value") is not None
        else None,
        value=read_decimal(data["value"]),
        year_over_year=read_decimal(data["year_over_year"])
        if data.get("year_over_year") is not None
        else None,
    )


def decode_CostBenchmark(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> CostBenchmark:
    data = read_object(value)
    return CostBenchmark(
        default=read_bool(data["default"]) if data.get("default") is not None else None,
        id=read_str(data["id"]),
    )


def decode_CostBeta(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> CostBeta:
    data = read_object(value)
    return CostBeta(
        adjusted=read_decimal(data["adjusted"]),
        benchmark=decode_CostBenchmark(data["benchmark"]),
        end=read_str(data["end"]),
        frequency=read_str(data["frequency"]),
        observations=read_int(data["observations"]),
        r_squared=read_decimal(data["r_squared"]),
        raw=read_decimal(data["raw"]),
        start=read_str(data["start"]),
        std_error=read_decimal(data["std_error"]),
        used=read_str(data["used"]),
        window=read_str(data["window"]),
    )


def decode_CostEquityRiskPremium(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> CostEquityRiskPremium:
    data = read_object(value)
    return CostEquityRiskPremium(
        as_of=read_str(data["as_of"]) if data.get("as_of") is not None else None,
        basis=read_str(data["basis"]) if data.get("basis") is not None else None,
        country=read_str(data["country"]) if data.get("country") is not None else None,
        rate=read_decimal(data["rate"]),
        source=read_str(data["source"]),
    )


def decode_CostOfDebt(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> CostOfDebt:
    data = read_object(value)
    return CostOfDebt(
        after_tax=read_decimal(data["after_tax"])
        if data.get("after_tax") is not None
        else None,
        average_debt=read_decimal(data["average_debt"]),
        basis=read_str(data["basis"]),
        closing_debt=read_decimal(data["closing_debt"]),
        default_spread=read_decimal(data["default_spread"])
        if data.get("default_spread") is not None
        else None,
        interest_coverage=read_decimal(data["interest_coverage"])
        if data.get("interest_coverage") is not None
        else None,
        interest_expense=read_decimal(data["interest_expense"]),
        opening_debt=read_decimal(data["opening_debt"])
        if data.get("opening_debt") is not None
        else None,
        period=read_str(data["period"]),
        period_end=read_str(data["period_end"]),
        pre_tax=read_decimal(data["pre_tax"]),
        table=read_str(data["table"]) if data.get("table") is not None else None,
        table_update=read_str(data["table_update"])
        if data.get("table_update") is not None
        else None,
        table_url=read_str(data["table_url"])
        if data.get("table_url") is not None
        else None,
    )


def decode_CostRiskFree(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> CostRiskFree:
    data = read_object(value)
    return CostRiskFree(
        as_of=read_str(data["as_of"]) if data.get("as_of") is not None else None,
        basis=read_str(data["basis"]),
        country=read_str(data["country"]) if data.get("country") is not None else None,
        curve_type=read_str(data["curve_type"])
        if data.get("curve_type") is not None
        else None,
        maturity=read_str(data["maturity"])
        if data.get("maturity") is not None
        else None,
        rate=read_decimal(data["rate"]),
        source=read_str(data["source"]),
        tenor=read_str(data["tenor"]) if data.get("tenor") is not None else None,
    )


def decode_CostTaxRate(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> CostTaxRate:
    data = read_object(value)
    return CostTaxRate(
        basis=read_str(data["basis"]),
        country=read_str(data["country"]) if data.get("country") is not None else None,
        rate=read_decimal(data["rate"]),
        source=read_str(data["source"]),
        table=read_str(data["table"]) if data.get("table") is not None else None,
        table_update=read_str(data["table_update"])
        if data.get("table_update") is not None
        else None,
        table_url=read_str(data["table_url"])
        if data.get("table_url") is not None
        else None,
    )


def decode_CostWarning(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> CostWarning:
    data = read_object(value)
    return CostWarning(
        code=read_str(data["code"]),
        message=read_str(data["message"]),
    )


def decode_CostWeights(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> CostWeights:
    data = read_object(value)
    return CostWeights(
        debt=read_decimal(data["debt"]),
        equity=read_decimal(data["equity"]),
        market_cap=read_decimal(data["market_cap"]),
        market_cap_as_of=read_str(data["market_cap_as_of"]),
        total_debt=read_decimal(data["total_debt"]),
        total_debt_as_of=read_str(data["total_debt_as_of"]),
    )


def decode_CountryProfile(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> CountryProfile:
    data = read_object(value)
    return CountryProfile(
        alpha2=read_str(data["alpha2"]),
        corporate_tax_rate=decode_ProfileFigure(data["corporate_tax_rate"])
        if data.get("corporate_tax_rate") is not None
        else None,
        country=read_str(data["country"]),
        credit_rating=decode_ProfileFigure(data["credit_rating"])
        if data.get("credit_rating") is not None
        else None,
        currency=decode_ProfileCurrency(data["currency"])
        if data.get("currency") is not None
        else None,
        gdp=decode_ProfileFigure(data["gdp"]) if data.get("gdp") is not None else None,
        inflation=decode_ProfileFigure(data["inflation"])
        if data.get("inflation") is not None
        else None,
        minimum_wage=decode_ProfileFigure(data["minimum_wage"])
        if data.get("minimum_wage") is not None
        else None,
        name=read_str(data["name"]),
        numeric=read_str(data["numeric"]),
        policy_rate=decode_ProfileFigure(data["policy_rate"])
        if data.get("policy_rate") is not None
        else None,
        population=decode_ProfileFigure(data["population"])
        if data.get("population") is not None
        else None,
        vat_rate=decode_ProfileFigure(data["vat_rate"])
        if data.get("vat_rate") is not None
        else None,
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_Cpi(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> Cpi:
    data = read_object(value)
    return Cpi(
        classification=read_str(data["classification"])
        if data.get("classification") is not None
        else None,
        country=read_str(data["country"]),
        index_base=read_str(data["index_base"]),
        period=read_str(data["period"]),
        released_on=read_str(data["released_on"]),
        source=decode_SeriesSource(data["source"])
        if data.get("source") is not None
        else None,
        value=read_decimal(data["value"]),
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_CpiCategories(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> CpiCategories:
    data = read_object(value)
    return CpiCategories(
        categories=[
            decode_CpiCategory(item0) for item0 in read_list(data["categories"])
        ],
        country=read_str(data["country"]),
        period=read_str(data["period"]),
        released_on=read_str(data["released_on"]),
        source=decode_SeriesSource(data["source"])
        if data.get("source") is not None
        else None,
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_CpiCategoriesHistory(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> CpiCategoriesHistory:
    data = read_object(value)
    return CpiCategoriesHistory(
        country=read_str(data["country"]),
        next_cursor=read_cursor(data["next_cursor"])
        if data.get("next_cursor") is not None
        else None,
        observations=[
            decode_CpiCategoriesMonth(item0)
            for item0 in read_list(data["observations"])
        ],
        source=decode_SeriesSource(data["source"])
        if data.get("source") is not None
        else None,
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_CpiCategoriesMonth(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> CpiCategoriesMonth:
    data = read_object(value)
    return CpiCategoriesMonth(
        categories=[
            decode_CpiCategory(item0) for item0 in read_list(data["categories"])
        ],
        period=read_str(data["period"]),
    )


def decode_CpiCategory(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> CpiCategory:
    data = read_object(value)
    return CpiCategory(
        calculated=[read_str(item0) for item0 in read_list(data["calculated"])]
        if data.get("calculated") is not None
        else None,
        category=read_str(data["category"]),
        index_base=read_str(data["index_base"]),
        value=read_decimal(data["value"]),
        year_over_year=read_decimal(data["year_over_year"])
        if data.get("year_over_year") is not None
        else None,
    )


def decode_CpiHistory(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> CpiHistory:
    data = read_object(value)
    return CpiHistory(
        as_of=read_str(data["as_of"]) if data.get("as_of") is not None else None,
        classification=read_str(data["classification"])
        if data.get("classification") is not None
        else None,
        country=read_str(data["country"]),
        frequency=read_str(data["frequency"])
        if data.get("frequency") is not None
        else None,
        index_base=read_str(data["index_base"]),
        next_cursor=read_cursor(data["next_cursor"])
        if data.get("next_cursor") is not None
        else None,
        observations=[
            decode_CpiHistoryObservation(item0)
            for item0 in read_list(data["observations"])
        ],
        source=decode_SeriesSource(data["source"])
        if data.get("source") is not None
        else None,
        start=read_str(data["start"]) if data.get("start") is not None else None,
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_CpiHistoryObservation(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> CpiHistoryObservation:
    data = read_object(value)
    return CpiHistoryObservation(
        first_reported_at=read_str(data["first_reported_at"])
        if data.get("first_reported_at") is not None
        else None,
        period=read_str(data["period"]),
        value=read_decimal(data["value"]),
    )


def decode_CreditRating(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> CreditRating:
    data = read_object(value)
    return CreditRating(
        agency_ratings=decode_AgencyRatings(data["agency_ratings"]),
        country=read_str(data["country"]),
        default_spread=read_decimal(data["default_spread"]),
        rating=read_str(data["rating"]) if data.get("rating") is not None else None,
        scale=read_str(data["scale"]) if data.get("scale") is not None else None,
        source=read_str(data["source"]) if data.get("source") is not None else None,
        table_update=read_str(data["table_update"]),
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_CreditRatingList(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> CreditRatingList:
    data = read_object(value)
    return CreditRatingList(
        countries=[
            decode_CreditRating(item0) for item0 in read_list(data["countries"])
        ],
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_CurrencyEntry(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> CurrencyEntry:
    data = read_object(value)
    return CurrencyEntry(
        code=read_str(data["code"]),
        countries=[read_str(item0) for item0 in read_list(data["countries"])],
        decimals=read_int(data["decimals"]),
        name=read_str(data["name"]),
        numeric=read_str(data["numeric"]),
        source=read_str(data["source"]),
        symbol=read_str(data["symbol"]),
    )


def decode_CurrencyList(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> CurrencyList:
    data = read_object(value)
    return CurrencyList(
        currencies=[
            decode_CurrencyEntry(item0) for item0 in read_list(data["currencies"])
        ],
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_CurrentAccountDefinition(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> CurrentAccountDefinition:
    data = read_object(value)
    return CurrentAccountDefinition(
        accounting_standard=read_str(data["accounting_standard"]),
        time_basis=read_str(data["time_basis"])
        if data.get("time_basis") is not None
        else None,
    )


def decode_CurrentAccountHistory(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> CurrentAccountHistory:
    data = read_object(value)
    return CurrentAccountHistory(
        accounting_standard=read_str(data["accounting_standard"]),
        country=read_str(data["country"]),
        currency=read_str(data["currency"])
        if data.get("currency") is not None
        else None,
        next_cursor=read_cursor(data["next_cursor"])
        if data.get("next_cursor") is not None
        else None,
        observations=[
            decode_SignedDepthObservation(item0)
            for item0 in read_list(data["observations"])
        ],
        series_id=read_str(data["series_id"]),
        source=decode_SeriesSource(data["source"]),
        time_basis=read_str(data["time_basis"]),
        unit=read_str(data["unit"]),
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_CurrentAccountLatest(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> CurrentAccountLatest:
    data = read_object(value)
    return CurrentAccountLatest(
        accounting_standard=read_str(data["accounting_standard"]),
        country=read_str(data["country"]),
        currency=read_str(data["currency"])
        if data.get("currency") is not None
        else None,
        period=read_str(data["period"]),
        release_status=read_str(data["release_status"])
        if data.get("release_status") is not None
        else None,
        series_id=read_str(data["series_id"]),
        source=decode_SeriesSource(data["source"]),
        status=read_str(data["status"]) if data.get("status") is not None else None,
        time_basis=read_str(data["time_basis"]),
        unit=read_str(data["unit"]),
        value=read_decimal(data["value"]),
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_CurrentAccountSeries(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> CurrentAccountSeries:
    data = read_object(value)
    return CurrentAccountSeries(
        country=read_str(data["country"]),
        currency=read_str(data["currency"])
        if data.get("currency") is not None
        else None,
        definition=decode_CurrentAccountDefinition(data["definition"]),
        family=read_str(data["family"]),
        first_period=read_str(data["first_period"])
        if data.get("first_period") is not None
        else None,
        frequency=read_str(data["frequency"]),
        is_default=read_bool(data["is_default"])
        if data.get("is_default") is not None
        else None,
        last_period=read_str(data["last_period"])
        if data.get("last_period") is not None
        else None,
        name=read_str(data["name"]),
        series_id=read_str(data["series_id"]),
        unit=read_str(data["unit"]),
    )


def decode_DebtTerms(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> DebtTerms:
    data = read_object(value)
    return DebtTerms(
        contingent_convertible=read_bool(data["contingent_convertible"])
        if data.get("contingent_convertible") is not None
        else None,
        coupon_kind=read_str(data["coupon_kind"])
        if data.get("coupon_kind") is not None
        else None,
        coupon_rate=read_decimal(data["coupon_rate"])
        if data.get("coupon_rate") is not None
        else None,
        in_default=read_bool(data["in_default"])
        if data.get("in_default") is not None
        else None,
        interest_in_arrears=read_bool(data["interest_in_arrears"])
        if data.get("interest_in_arrears") is not None
        else None,
        mandatory_convertible=read_bool(data["mandatory_convertible"])
        if data.get("mandatory_convertible") is not None
        else None,
        maturity_date=read_str(data["maturity_date"])
        if data.get("maturity_date") is not None
        else None,
        paid_in_kind=read_bool(data["paid_in_kind"])
        if data.get("paid_in_kind") is not None
        else None,
    )


def decode_DecisionFromUnion(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> DecisionFromUnion:
    data = read_object(value)
    return DecisionFromUnion(
        member_since=read_str(data["member_since"]),
        note=read_str(data["note"]),
        union=read_str(data["union"]),
    )


def decode_DecisionQuote(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> DecisionQuote:
    data = read_object(value)
    return DecisionQuote(
        text=read_str(data["text"]),
        url=read_str(data["url"]),
    )


def decode_DecisionRate(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> DecisionRate:
    data = read_object(value)
    return DecisionRate(
        instrument_label=read_str(data["instrument_label"]),
        lower_bound=read_decimal(data["lower_bound"])
        if data.get("lower_bound") is not None
        else None,
        rate=read_decimal(data["rate"]) if data.get("rate") is not None else None,
        rate_source=read_str(data["rate_source"]),
        role=read_str(data["role"]),
        upper_bound=read_decimal(data["upper_bound"])
        if data.get("upper_bound") is not None
        else None,
    )


def decode_DeflatorSeries(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> DeflatorSeries:
    data = read_object(value)
    return DeflatorSeries(
        country=read_str(data["country"]),
        currency=read_str(data["currency"])
        if data.get("currency") is not None
        else None,
        definition=decode_IndexDefinition(data["definition"]),
        family=read_str(data["family"]),
        first_period=read_str(data["first_period"])
        if data.get("first_period") is not None
        else None,
        frequency=read_str(data["frequency"]),
        is_default=read_bool(data["is_default"])
        if data.get("is_default") is not None
        else None,
        last_period=read_str(data["last_period"])
        if data.get("last_period") is not None
        else None,
        name=read_str(data["name"]),
        series_id=read_str(data["series_id"]),
        unit=read_str(data["unit"]),
    )


def decode_DeliveryEvent(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> DeliveryEvent:
    data = read_object(value)
    return DeliveryEvent(
        country=read_str(data["country"]),
        cursor=read_str(data["cursor"]),
        event_id=read_str(data["event_id"]),
        family=read_str(data["family"]),
        holiday_generation=read_int(data["holiday_generation"])
        if data.get("holiday_generation") is not None
        else None,
        holiday_year=read_int(data["holiday_year"])
        if data.get("holiday_year") is not None
        else None,
        recorded_at=read_str(data["recorded_at"]),
        release_id=read_str(data["release_id"])
        if data.get("release_id") is not None
        else None,
        resource_id=read_str(data["resource_id"])
        if data.get("resource_id") is not None
        else None,
        resource_version=read_str(data["resource_version"])
        if data.get("resource_version") is not None
        else None,
        type=read_str(data["type"]),
    )


def decode_DepthObservation(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> DepthObservation:
    data = read_object(value)
    return DepthObservation(
        period=read_str(data["period"]),
        release_status=read_str(data["release_status"])
        if data.get("release_status") is not None
        else None,
        status=read_str(data["status"]) if data.get("status") is not None else None,
        value=read_decimal(data["value"]),
    )


def decode_DividendsCalendar(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> DividendsCalendar:
    data = read_object(value)
    return DividendsCalendar(
        days_not_loaded=[
            read_str(item0) for item0 in read_list(data["days_not_loaded"])
        ]
        if data.get("days_not_loaded") is not None
        else None,
        entries=[
            decode_DividendsCalendarEntry(item0) for item0 in read_list(data["entries"])
        ],
        next_cursor=read_cursor(data["next_cursor"])
        if data.get("next_cursor") is not None
        else None,
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_DividendsCalendarEntry(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> DividendsCalendarEntry:
    data = read_object(value)
    return DividendsCalendarEntry(
        amount=read_decimal(data["amount"]),
        currency=read_str(data["currency"]),
        declaration_date=read_str(data["declaration_date"])
        if data.get("declaration_date") is not None
        else None,
        ex_date=read_str(data["ex_date"]),
        id=read_str(data["id"]),
        name=read_str(data["name"]),
        pay_date=read_str(data["pay_date"])
        if data.get("pay_date") is not None
        else None,
        symbol=read_str(data["symbol"]),
        type=read_str(data["type"]) if data.get("type") is not None else None,
    )


def decode_Earnings(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> Earnings:
    data = read_object(value)
    return Earnings(
        calculated=[read_str(item0) for item0 in read_list(data["calculated"])]
        if data.get("calculated") is not None
        else None,
        currency=read_str(data["currency"])
        if data.get("currency") is not None
        else None,
        employees=read_str(data["employees"]),
        index_base=read_str(data["index_base"])
        if data.get("index_base") is not None
        else None,
        month_over_month=read_decimal(data["month_over_month"])
        if data.get("month_over_month") is not None
        else None,
        period_basis=read_str(data["period_basis"]),
        quarter_over_quarter=read_decimal(data["quarter_over_quarter"])
        if data.get("quarter_over_quarter") is not None
        else None,
        seasonally_adjusted=read_bool(data["seasonally_adjusted"]),
        sector=read_str(data["sector"]),
        unit=read_str(data["unit"]),
        value=read_decimal(data["value"]),
        year_over_year=read_decimal(data["year_over_year"])
        if data.get("year_over_year") is not None
        else None,
    )


def decode_EarningsCalendar(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> EarningsCalendar:
    data = read_object(value)
    return EarningsCalendar(
        days_not_loaded=[
            read_str(item0) for item0 in read_list(data["days_not_loaded"])
        ]
        if data.get("days_not_loaded") is not None
        else None,
        entries=[
            decode_EarningsCalendarEntry(item0) for item0 in read_list(data["entries"])
        ],
        next_cursor=read_cursor(data["next_cursor"])
        if data.get("next_cursor") is not None
        else None,
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_EarningsCalendarEntry(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> EarningsCalendarEntry:
    data = read_object(value)
    return EarningsCalendarEntry(
        date=read_str(data["date"]),
        eps_estimate=read_decimal(data["eps_estimate"])
        if data.get("eps_estimate") is not None
        else None,
        id=read_str(data["id"]),
        name=read_str(data["name"]),
        revenue_actual=read_decimal(data["revenue_actual"])
        if data.get("revenue_actual") is not None
        else None,
        revenue_estimate=read_decimal(data["revenue_estimate"])
        if data.get("revenue_estimate") is not None
        else None,
        symbol=read_str(data["symbol"]),
    )


def decode_EarningsSeries(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> EarningsSeries:
    data = read_object(value)
    return EarningsSeries(
        country=read_str(data["country"]),
        currency=read_str(data["currency"])
        if data.get("currency") is not None
        else None,
        definition=decode_EarningsSeriesDefinition(data["definition"]),
        family=read_str(data["family"]),
        first_period=read_str(data["first_period"])
        if data.get("first_period") is not None
        else None,
        frequency=read_str(data["frequency"]),
        is_default=read_bool(data["is_default"])
        if data.get("is_default") is not None
        else None,
        last_period=read_str(data["last_period"])
        if data.get("last_period") is not None
        else None,
        name=read_str(data["name"]),
        series_id=read_str(data["series_id"]),
        unit=read_str(data["unit"]),
    )


def decode_EarningsSeriesDefinition(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> EarningsSeriesDefinition:
    data = read_object(value)
    return EarningsSeriesDefinition(
        aggregation=read_str(data["aggregation"])
        if data.get("aggregation") is not None
        else None,
        base_period=read_str(data["base_period"])
        if data.get("base_period") is not None
        else None,
        base_value=read_decimal(data["base_value"])
        if data.get("base_value") is not None
        else None,
        earnings_basis=read_str(data["earnings_basis"]),
        population_scope=read_str(data["population_scope"]),
        price_basis=read_str(data["price_basis"])
        if data.get("price_basis") is not None
        else None,
        reference_period=read_str(data["reference_period"])
        if data.get("reference_period") is not None
        else None,
        seasonal_adjustment=read_str(data["seasonal_adjustment"]),
        statistic=read_str(data["statistic"]),
        time_basis=read_str(data["time_basis"])
        if data.get("time_basis") is not None
        else None,
    )


def decode_EconomicCalendar(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> EconomicCalendar:
    data = read_object(value)
    return EconomicCalendar(
        next_cursor=read_cursor(data["next_cursor"])
        if data.get("next_cursor") is not None
        else None,
        releases=[
            decode_EconomicReleaseSummary(item0)
            for item0 in read_list(data["releases"])
        ],
        sources=[decode_CalendarSource(item0) for item0 in read_list(data["sources"])]
        if data.get("sources") is not None
        else None,
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_EconomicReleaseDetail(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> EconomicReleaseDetail:
    data = read_object(value)
    return EconomicReleaseDetail(
        at=read_str(data["at"]) if data.get("at") is not None else None,
        between=[read_str(item0) for item0 in read_list(data["between"])]
        if data.get("between") is not None
        else None,
        by=read_str(data["by"]) if data.get("by") is not None else None,
        country=read_str(data["country"]),
        date=read_str(data["date"]) if data.get("date") is not None else None,
        date_basis=read_str(data["date_basis"])
        if data.get("date_basis") is not None
        else None,
        family=read_str(data["family"]),
        importance=read_str(data["importance"]),
        last_checked_at=read_str(data["last_checked_at"])
        if data.get("last_checked_at") is not None
        else None,
        meeting=decode_CentralBankMeeting(data["meeting"])
        if data.get("meeting") is not None
        else None,
        name=read_str(data["name"]),
        notice=read_str(data["notice"]) if data.get("notice") is not None else None,
        observed_at=read_str(data["observed_at"])
        if data.get("observed_at") is not None
        else None,
        overdue=read_bool(data["overdue"]) if data.get("overdue") is not None else None,
        period=read_str(data["period"]) if data.get("period") is not None else None,
        publication=read_str(data["publication"])
        if data.get("publication") is not None
        else None,
        release_id=read_str(data["release_id"]),
        rescheduled_from=decode_EconomicReleaseRescheduledFrom(data["rescheduled_from"])
        if data.get("rescheduled_from") is not None
        else None,
        revision=read_int(data["revision"]),
        series_id=read_str(data["series_id"])
        if data.get("series_id") is not None
        else None,
        stage=read_str(data["stage"]) if data.get("stage") is not None else None,
        status=read_str(data["status"]),
        timezone=read_str(data["timezone"])
        if data.get("timezone") is not None
        else None,
        topic=read_str(data["topic"]) if data.get("topic") is not None else None,
        values=[
            decode_EconomicReleaseValue(item0) for item0 in read_list(data["values"])
        ],
        version=read_str(data["version"]),
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_EconomicReleaseIndicator(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> EconomicReleaseIndicator:
    data = read_object(value)
    return EconomicReleaseIndicator(
        actual=read_decimal(data["actual"]) if data.get("actual") is not None else None,
        actual_as_of=read_str(data["actual_as_of"])
        if data.get("actual_as_of") is not None
        else None,
        annualization=read_str(data["annualization"])
        if data.get("annualization") is not None
        else None,
        concept=read_str(data["concept"]) if data.get("concept") is not None else None,
        consensus=read_decimal(data["consensus"])
        if data.get("consensus") is not None
        else None,
        currency=read_str(data["currency"])
        if data.get("currency") is not None
        else None,
        index_base=read_str(data["index_base"])
        if data.get("index_base") is not None
        else None,
        measure=read_str(data["measure"]),
        period=read_str(data["period"]),
        previous=read_decimal(data["previous"])
        if data.get("previous") is not None
        else None,
        previous_as_of=read_str(data["previous_as_of"])
        if data.get("previous_as_of") is not None
        else None,
        previous_before_revision=read_decimal(data["previous_before_revision"])
        if data.get("previous_before_revision") is not None
        else None,
        previous_period=read_str(data["previous_period"]),
        provisional=read_bool(data["provisional"])
        if data.get("provisional") is not None
        else None,
        scale=read_str(data["scale"]) if data.get("scale") is not None else None,
        seasonal_adjustment=read_str(data["seasonal_adjustment"])
        if data.get("seasonal_adjustment") is not None
        else None,
        title=read_str(data["title"]),
        transformation=read_str(data["transformation"]),
        unit=read_str(data["unit"]),
        value_status=read_str(data["value_status"]),
    )


def decode_EconomicReleaseRescheduledFrom(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> EconomicReleaseRescheduledFrom:
    data = read_object(value)
    return EconomicReleaseRescheduledFrom(
        at=read_str(data["at"]) if data.get("at") is not None else None,
        between=[read_str(item0) for item0 in read_list(data["between"])]
        if data.get("between") is not None
        else None,
        by=read_str(data["by"]) if data.get("by") is not None else None,
        date=read_str(data["date"]) if data.get("date") is not None else None,
        timezone=read_str(data["timezone"])
        if data.get("timezone") is not None
        else None,
    )


def decode_EconomicReleaseSchedule(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> EconomicReleaseSchedule:
    data = read_object(value)
    return EconomicReleaseSchedule(
        at=read_str(data["at"]) if data.get("at") is not None else None,
        date=read_str(data["date"]) if data.get("date") is not None else None,
        local_date=read_str(data["local_date"])
        if data.get("local_date") is not None
        else None,
        precision=read_str(data["precision"]),
        time_basis=read_str(data["time_basis"])
        if data.get("time_basis") is not None
        else None,
        timezone=read_str(data["timezone"])
        if data.get("timezone") is not None
        else None,
        until=read_str(data["until"]) if data.get("until") is not None else None,
        until_date=read_str(data["until_date"])
        if data.get("until_date") is not None
        else None,
    )


def decode_EconomicReleaseSummary(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> EconomicReleaseSummary:
    data = read_object(value)
    return EconomicReleaseSummary(
        at=read_str(data["at"]) if data.get("at") is not None else None,
        between=[read_str(item0) for item0 in read_list(data["between"])]
        if data.get("between") is not None
        else None,
        by=read_str(data["by"]) if data.get("by") is not None else None,
        country=read_str(data["country"]),
        date=read_str(data["date"]) if data.get("date") is not None else None,
        date_basis=read_str(data["date_basis"])
        if data.get("date_basis") is not None
        else None,
        family=read_str(data["family"]),
        importance=read_str(data["importance"]),
        last_checked_at=read_str(data["last_checked_at"])
        if data.get("last_checked_at") is not None
        else None,
        meeting=decode_CentralBankMeeting(data["meeting"])
        if data.get("meeting") is not None
        else None,
        name=read_str(data["name"]),
        notice=read_str(data["notice"]) if data.get("notice") is not None else None,
        overdue=read_bool(data["overdue"]) if data.get("overdue") is not None else None,
        period=read_str(data["period"]) if data.get("period") is not None else None,
        publication=read_str(data["publication"])
        if data.get("publication") is not None
        else None,
        release_id=read_str(data["release_id"]),
        rescheduled_from=decode_EconomicReleaseRescheduledFrom(data["rescheduled_from"])
        if data.get("rescheduled_from") is not None
        else None,
        revision=read_int(data["revision"]),
        series_id=read_str(data["series_id"])
        if data.get("series_id") is not None
        else None,
        stage=read_str(data["stage"]) if data.get("stage") is not None else None,
        status=read_str(data["status"]),
        timezone=read_str(data["timezone"])
        if data.get("timezone") is not None
        else None,
        topic=read_str(data["topic"]) if data.get("topic") is not None else None,
        values=[
            decode_EconomicReleaseValue(item0) for item0 in read_list(data["values"])
        ],
    )


def decode_EconomicReleaseValue(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> EconomicReleaseValue:
    data = read_object(value)
    return EconomicReleaseValue(
        actual=read_decimal(data["actual"]) if data.get("actual") is not None else None,
        annualized=read_bool(data["annualized"])
        if data.get("annualized") is not None
        else None,
        concept=read_str(data["concept"]) if data.get("concept") is not None else None,
        consensus=read_decimal(data["consensus"])
        if data.get("consensus") is not None
        else None,
        currency=read_str(data["currency"])
        if data.get("currency") is not None
        else None,
        index_base=read_str(data["index_base"])
        if data.get("index_base") is not None
        else None,
        measure=read_str(data["measure"]),
        not_seasonally_adjusted=read_bool(data["not_seasonally_adjusted"])
        if data.get("not_seasonally_adjusted") is not None
        else None,
        period=read_str(data["period"]) if data.get("period") is not None else None,
        previous=read_decimal(data["previous"])
        if data.get("previous") is not None
        else None,
        previous_revised_from=read_decimal(data["previous_revised_from"])
        if data.get("previous_revised_from") is not None
        else None,
        provisional=read_bool(data["provisional"])
        if data.get("provisional") is not None
        else None,
        scale=read_str(data["scale"]) if data.get("scale") is not None else None,
        transformation=read_str(data["transformation"])
        if data.get("transformation") is not None
        else None,
        unit=read_str(data["unit"]),
        value_status=read_str(data["value_status"])
        if data.get("value_status") is not None
        else None,
    )


def decode_EffectiveRate(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> EffectiveRate:
    data = read_object(value)
    return EffectiveRate(
        basket=read_str(data["basket"]),
        country=read_str(data["country"]),
        frequency=read_str(data["frequency"]),
        period=read_str(data["period"]),
        previous=decode_EffectiveRatePoint(data["previous"])
        if data.get("previous") is not None
        else None,
        source=read_str(data["source"]) if data.get("source") is not None else None,
        type=read_str(data["type"]),
        unit=read_str(data["unit"]),
        value=read_decimal(data["value"]),
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_EffectiveRateHistory(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> EffectiveRateHistory:
    data = read_object(value)
    return EffectiveRateHistory(
        basket=read_str(data["basket"]),
        country=read_str(data["country"]),
        frequency=read_str(data["frequency"]),
        next_cursor=read_cursor(data["next_cursor"])
        if data.get("next_cursor") is not None
        else None,
        observations=[
            decode_EffectiveRatePoint(item0)
            for item0 in read_list(data["observations"])
        ],
        source=read_str(data["source"]) if data.get("source") is not None else None,
        type=read_str(data["type"]),
        unit=read_str(data["unit"]),
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_EffectiveRatePoint(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> EffectiveRatePoint:
    data = read_object(value)
    return EffectiveRatePoint(
        period=read_str(data["period"]),
        value=read_decimal(data["value"]),
    )


def decode_Employment(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> Employment:
    data = read_object(value)
    return Employment(
        calculated=[read_str(item0) for item0 in read_list(data["calculated"])]
        if data.get("calculated") is not None
        else None,
        country=read_str(data["country"]),
        employed_persons=read_decimal(data["employed_persons"])
        if data.get("employed_persons") is not None
        else None,
        employment_change=read_decimal(data["employment_change"])
        if data.get("employment_change") is not None
        else None,
        employment_rate=read_decimal(data["employment_rate"])
        if data.get("employment_rate") is not None
        else None,
        employment_rate_age_band=read_str(data["employment_rate_age_band"])
        if data.get("employment_rate_age_band") is not None
        else None,
        employment_year_over_year=read_decimal(data["employment_year_over_year"])
        if data.get("employment_year_over_year") is not None
        else None,
        full_time_employment=read_decimal(data["full_time_employment"])
        if data.get("full_time_employment") is not None
        else None,
        nonfarm_payrolls=decode_Payrolls(data["nonfarm_payrolls"])
        if data.get("nonfarm_payrolls") is not None
        else None,
        part_time_employment=read_decimal(data["part_time_employment"])
        if data.get("part_time_employment") is not None
        else None,
        payrolls_survey=read_str(data["payrolls_survey"])
        if data.get("payrolls_survey") is not None
        else None,
        period=read_str(data["period"]),
        released_on=read_str(data["released_on"])
        if data.get("released_on") is not None
        else None,
        seasonally_adjusted=read_bool(data["seasonally_adjusted"]),
        source=decode_SeriesSource(data["source"])
        if data.get("source") is not None
        else None,
        survey=read_str(data["survey"]) if data.get("survey") is not None else None,
        unemployed_persons=read_decimal(data["unemployed_persons"])
        if data.get("unemployed_persons") is not None
        else None,
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_EmploymentDefinition(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> EmploymentDefinition:
    data = read_object(value)
    return EmploymentDefinition(
        employment_basis=read_str(data["employment_basis"]),
        population_scope=read_str(data["population_scope"]),
        seasonal_adjustment=read_str(data["seasonal_adjustment"]),
        survey_basis=read_str(data["survey_basis"]),
        time_basis=read_str(data["time_basis"]),
    )


def decode_EmploymentHistory(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> EmploymentHistory:
    data = read_object(value)
    return EmploymentHistory(
        country=read_str(data["country"]),
        employment_rate_age_band=read_str(data["employment_rate_age_band"])
        if data.get("employment_rate_age_band") is not None
        else None,
        next_cursor=read_cursor(data["next_cursor"])
        if data.get("next_cursor") is not None
        else None,
        observations=[
            decode_EmploymentObservation(item0)
            for item0 in read_list(data["observations"])
        ],
        payrolls_survey=read_str(data["payrolls_survey"])
        if data.get("payrolls_survey") is not None
        else None,
        seasonally_adjusted=read_bool(data["seasonally_adjusted"]),
        source=decode_SeriesSource(data["source"])
        if data.get("source") is not None
        else None,
        survey=read_str(data["survey"]) if data.get("survey") is not None else None,
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_EmploymentObservation(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> EmploymentObservation:
    data = read_object(value)
    return EmploymentObservation(
        calculated=[read_str(item0) for item0 in read_list(data["calculated"])]
        if data.get("calculated") is not None
        else None,
        employed_persons=read_decimal(data["employed_persons"])
        if data.get("employed_persons") is not None
        else None,
        employment_change=read_decimal(data["employment_change"])
        if data.get("employment_change") is not None
        else None,
        employment_rate=read_decimal(data["employment_rate"])
        if data.get("employment_rate") is not None
        else None,
        employment_year_over_year=read_decimal(data["employment_year_over_year"])
        if data.get("employment_year_over_year") is not None
        else None,
        full_time_employment=read_decimal(data["full_time_employment"])
        if data.get("full_time_employment") is not None
        else None,
        nonfarm_payrolls=decode_Payrolls(data["nonfarm_payrolls"])
        if data.get("nonfarm_payrolls") is not None
        else None,
        part_time_employment=read_decimal(data["part_time_employment"])
        if data.get("part_time_employment") is not None
        else None,
        period=read_str(data["period"]),
        unemployed_persons=read_decimal(data["unemployed_persons"])
        if data.get("unemployed_persons") is not None
        else None,
    )


def decode_EmploymentSeries(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> EmploymentSeries:
    data = read_object(value)
    return EmploymentSeries(
        country=read_str(data["country"]),
        currency=read_str(data["currency"])
        if data.get("currency") is not None
        else None,
        definition=decode_EmploymentDefinition(data["definition"]),
        family=read_str(data["family"]),
        first_period=read_str(data["first_period"])
        if data.get("first_period") is not None
        else None,
        frequency=read_str(data["frequency"]),
        is_default=read_bool(data["is_default"])
        if data.get("is_default") is not None
        else None,
        last_period=read_str(data["last_period"])
        if data.get("last_period") is not None
        else None,
        name=read_str(data["name"]),
        series_id=read_str(data["series_id"]),
        unit=read_str(data["unit"]),
    )


def decode_EquityBar(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> EquityBar:
    data = read_object(value)
    return EquityBar(
        close=read_decimal(data["close"]),
        date=read_str(data["date"]) if data.get("date") is not None else None,
        high=read_decimal(data["high"]),
        low=read_decimal(data["low"]),
        open=read_decimal(data["open"]),
        timestamp=read_str(data["timestamp"]),
        volume=read_decimal(data["volume"]) if data.get("volume") is not None else None,
    )


def decode_EquityBars(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> EquityBars:
    data = read_object(value)
    return EquityBars(
        adjusted=read_bool(data["adjusted"]),
        bars=[decode_EquityBar(item0) for item0 in read_list(data["bars"])],
        currency=read_str(data["currency"]),
        end=read_str(data["end"]) if data.get("end") is not None else None,
        id=read_str(data["id"]),
        next_cursor=read_cursor(data["next_cursor"])
        if data.get("next_cursor") is not None
        else None,
        split_adjusted=read_bool(data["split_adjusted"])
        if data.get("split_adjusted") is not None
        else None,
        start=read_str(data["start"]) if data.get("start") is not None else None,
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_EquityCostOfCapital(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> EquityCostOfCapital:
    data = read_object(value)
    return EquityCostOfCapital(
        beta=decode_CostBeta(data["beta"]),
        company_id=read_str(data["company_id"]),
        cost_of_debt=decode_CostOfDebt(data["cost_of_debt"])
        if data.get("cost_of_debt") is not None
        else None,
        cost_of_equity=read_decimal(data["cost_of_equity"]),
        currency=read_str(data["currency"]),
        equity_risk_premium=decode_CostEquityRiskPremium(data["equity_risk_premium"]),
        id=read_str(data["id"]),
        methodology_url=read_str(data["methodology_url"]),
        risk_free=decode_CostRiskFree(data["risk_free"]),
        tax_rate=decode_CostTaxRate(data["tax_rate"])
        if data.get("tax_rate") is not None
        else None,
        wacc=read_decimal(data["wacc"]) if data.get("wacc") is not None else None,
        warnings=[decode_CostWarning(item0) for item0 in read_list(data["warnings"])],
        weights=decode_CostWeights(data["weights"]),
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_EquityDividend(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> EquityDividend:
    data = read_object(value)
    return EquityDividend(
        amount=read_decimal(data["amount"]),
        currency=read_str(data["currency"]),
        declaration_date=read_str(data["declaration_date"])
        if data.get("declaration_date") is not None
        else None,
        ex_date=read_str(data["ex_date"]),
        pay_date=read_str(data["pay_date"])
        if data.get("pay_date") is not None
        else None,
        record_date=read_str(data["record_date"])
        if data.get("record_date") is not None
        else None,
        type=read_str(data["type"]) if data.get("type") is not None else None,
    )


def decode_EquityDividends(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> EquityDividends:
    data = read_object(value)
    return EquityDividends(
        dividends=[
            decode_EquityDividend(item0) for item0 in read_list(data["dividends"])
        ],
        frequency=read_str(data["frequency"])
        if data.get("frequency") is not None
        else None,
        id=read_str(data["id"]),
        next_cursor=read_cursor(data["next_cursor"])
        if data.get("next_cursor") is not None
        else None,
        start=read_str(data["start"]) if data.get("start") is not None else None,
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_EquityEarning(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> EquityEarning:
    data = read_object(value)
    return EquityEarning(
        date=read_str(data["date"]),
        eps_actual=read_decimal(data["eps_actual"])
        if data.get("eps_actual") is not None
        else None,
        eps_estimate=read_decimal(data["eps_estimate"])
        if data.get("eps_estimate") is not None
        else None,
        filing_id=read_str(data["filing_id"])
        if data.get("filing_id") is not None
        else None,
        surprise=read_decimal(data["surprise"])
        if data.get("surprise") is not None
        else None,
        surprise_percent=read_decimal(data["surprise_percent"])
        if data.get("surprise_percent") is not None
        else None,
        time=read_str(data["time"]) if data.get("time") is not None else None,
    )


def decode_EquityEarnings(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> EquityEarnings:
    data = read_object(value)
    return EquityEarnings(
        earnings=[decode_EquityEarning(item0) for item0 in read_list(data["earnings"])],
        id=read_str(data["id"]),
        next_cursor=read_cursor(data["next_cursor"])
        if data.get("next_cursor") is not None
        else None,
        start=read_str(data["start"]) if data.get("start") is not None else None,
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_EquityFailsToDeliverPoint(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> EquityFailsToDeliverPoint:
    data = read_object(value)
    return EquityFailsToDeliverPoint(
        cusip=read_str(data["cusip"]),
        description=read_str(data["description"]),
        price=read_decimal(data["price"]) if data.get("price") is not None else None,
        quantity=read_decimal(data["quantity"]),
        settlement_date=read_str(data["settlement_date"]),
    )


def decode_EquityMover(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> EquityMover:
    data = read_object(value)
    return EquityMover(
        change_percent=read_decimal(data["change_percent"]),
        id=read_str(data["id"]),
        name=read_str(data["name"]),
        price=read_decimal(data["price"]),
        symbol=read_str(data["symbol"]),
        volume=read_decimal(data["volume"]),
    )


def decode_EquityMovers(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> EquityMovers:
    data = read_object(value)
    return EquityMovers(
        direction=read_str(data["direction"]),
        market=read_str(data["market"]),
        movers=[decode_EquityMover(item0) for item0 in read_list(data["movers"])],
        timestamp=read_str(data["timestamp"]),
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_EquityPeer(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> EquityPeer:
    data = read_object(value)
    return EquityPeer(
        id=read_str(data["id"]),
        name=read_str(data["name"]),
        symbol=read_str(data["symbol"]),
    )


def decode_EquityPrice(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> EquityPrice:
    data = read_object(value)
    return EquityPrice(
        avg_volume_30d=read_decimal(data["avg_volume_30d"])
        if data.get("avg_volume_30d") is not None
        else None,
        change=read_decimal(data["change"]) if data.get("change") is not None else None,
        change_percent=read_decimal(data["change_percent"])
        if data.get("change_percent") is not None
        else None,
        currency=read_str(data["currency"]),
        day_high=read_decimal(data["day_high"])
        if data.get("day_high") is not None
        else None,
        day_low=read_decimal(data["day_low"])
        if data.get("day_low") is not None
        else None,
        day_open=read_decimal(data["day_open"])
        if data.get("day_open") is not None
        else None,
        high_52w=read_decimal(data["high_52w"])
        if data.get("high_52w") is not None
        else None,
        id=read_str(data["id"]),
        low_52w=read_decimal(data["low_52w"])
        if data.get("low_52w") is not None
        else None,
        market_session=read_str(data["market_session"]),
        previous_close=read_decimal(data["previous_close"])
        if data.get("previous_close") is not None
        else None,
        price=read_decimal(data["price"]),
        stale=read_bool(data["stale"]),
        symbol=read_str(data["symbol"]),
        timestamp=read_str(data["timestamp"]),
        volume=read_decimal(data["volume"]) if data.get("volume") is not None else None,
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_EquityPriceError(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> EquityPriceError:
    data = read_object(value)
    return EquityPriceError(
        code=read_str(data["code"]),
        id=read_str(data["id"]),
    )


def decode_EquityPrices(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> EquityPrices:
    data = read_object(value)
    return EquityPrices(
        errors=[decode_EquityPriceError(item0) for item0 in read_list(data["errors"])],
        prices=[decode_EquityPrice(item0) for item0 in read_list(data["prices"])],
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_EquityProfile(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> EquityProfile:
    data = read_object(value)
    return EquityProfile(
        address=decode_BusinessAddress(data["address"])
        if data.get("address") is not None
        else None,
        cik=read_str(data["cik"]) if data.get("cik") is not None else None,
        company_id=read_str(data["company_id"])
        if data.get("company_id") is not None
        else None,
        composite_figi=read_str(data["composite_figi"])
        if data.get("composite_figi") is not None
        else None,
        country=read_str(data["country"]) if data.get("country") is not None else None,
        currency=read_str(data["currency"]),
        figi=read_str(data["figi"]) if data.get("figi") is not None else None,
        id=read_str(data["id"]),
        industry=read_str(data["industry"])
        if data.get("industry") is not None
        else None,
        isin=read_str(data["isin"]) if data.get("isin") is not None else None,
        last_listed_on=read_str(data["last_listed_on"])
        if data.get("last_listed_on") is not None
        else None,
        logo_url=read_str(data["logo_url"])
        if data.get("logo_url") is not None
        else None,
        mic=read_str(data["mic"]),
        name=read_str(data["name"]),
        peers=[decode_EquityPeer(item0) for item0 in read_list(data["peers"])]
        if data.get("peers") is not None
        else None,
        sector=read_str(data["sector"]) if data.get("sector") is not None else None,
        share_class_figi=read_str(data["share_class_figi"])
        if data.get("share_class_figi") is not None
        else None,
        sic_code=read_str(data["sic_code"])
        if data.get("sic_code") is not None
        else None,
        sic_description=read_str(data["sic_description"])
        if data.get("sic_description") is not None
        else None,
        sic_sector=read_str(data["sic_sector"])
        if data.get("sic_sector") is not None
        else None,
        status=read_str(data["status"]) if data.get("status") is not None else None,
        symbol=read_str(data["symbol"]),
        type=read_str(data["type"]),
        website=read_str(data["website"]) if data.get("website") is not None else None,
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_EquityRiskPremium(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> EquityRiskPremium:
    data = read_object(value)
    return EquityRiskPremium(
        as_of=read_str(data["as_of"]),
        basis=decode_EquityRiskPremiumBasis(data["basis"]),
        country=read_str(data["country"]),
        country_default_spread=read_decimal(data["country_default_spread"]),
        country_risk_premium=read_decimal(data["country_risk_premium"]),
        mature_erp=read_decimal(data["mature_erp"]),
        methodology_url=read_str(data["methodology_url"])
        if data.get("methodology_url") is not None
        else None,
        total_erp=read_decimal(data["total_erp"]),
        unit=read_str(data["unit"]),
        volatility_ratio=read_decimal(data["volatility_ratio"])
        if data.get("volatility_ratio") is not None
        else None,
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_EquityRiskPremiumBasis(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> EquityRiskPremiumBasis:
    data = read_object(value)
    return EquityRiskPremiumBasis(
        country_default_spread=read_str(data["country_default_spread"]),
        country_risk_premium=read_str(data["country_risk_premium"]),
        mature_erp=read_str(data["mature_erp"]),
        total_erp=read_str(data["total_erp"]),
        volatility_ratio=read_str(data["volatility_ratio"]),
    )


def decode_EquityRiskPremiumHistoryResponse(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> EquityRiskPremiumHistoryResponse:
    data = read_object(value)
    return EquityRiskPremiumHistoryResponse(
        country=read_str(data["country"]),
        next_cursor=read_cursor(data["next_cursor"])
        if data.get("next_cursor") is not None
        else None,
        observations=[
            decode_EquityRiskPremium(item0) for item0 in read_list(data["observations"])
        ],
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_EquityRiskPremiumList(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> EquityRiskPremiumList:
    data = read_object(value)
    return EquityRiskPremiumList(
        countries=[
            decode_EquityRiskPremium(item0) for item0 in read_list(data["countries"])
        ],
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_EquitySearchResult(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> EquitySearchResult:
    data = read_object(value)
    return EquitySearchResult(
        cik=read_str(data["cik"]) if data.get("cik") is not None else None,
        company_id=read_str(data["company_id"])
        if data.get("company_id") is not None
        else None,
        composite_figi=read_str(data["composite_figi"])
        if data.get("composite_figi") is not None
        else None,
        country=read_str(data["country"]) if data.get("country") is not None else None,
        currency=read_str(data["currency"]),
        figi=read_str(data["figi"]) if data.get("figi") is not None else None,
        id=read_str(data["id"]),
        isin=read_str(data["isin"]) if data.get("isin") is not None else None,
        mic=read_str(data["mic"]),
        name=read_str(data["name"]),
        share_class_figi=read_str(data["share_class_figi"])
        if data.get("share_class_figi") is not None
        else None,
        status=read_str(data["status"]) if data.get("status") is not None else None,
        symbol=read_str(data["symbol"]),
        type=read_str(data["type"]),
    )


def decode_EquitySearchResults(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> EquitySearchResults:
    data = read_object(value)
    return EquitySearchResults(
        next_cursor=read_cursor(data["next_cursor"])
        if data.get("next_cursor") is not None
        else None,
        results=[
            decode_EquitySearchResult(item0) for item0 in read_list(data["results"])
        ],
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_EquityShortHistory(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> EquityShortHistory:
    data = read_object(value)
    return EquityShortHistory(
        dataset=read_str(data["dataset"]) if data.get("dataset") is not None else None,
        fails_to_deliver=[
            decode_EquityFailsToDeliverPoint(item0)
            for item0 in read_list(data["fails_to_deliver"])
        ]
        if data.get("fails_to_deliver") is not None
        else None,
        id=read_str(data["id"]),
        next_cursor=read_cursor(data["next_cursor"])
        if data.get("next_cursor") is not None
        else None,
        short_interest=[
            decode_EquityShortInterestPoint(item0)
            for item0 in read_list(data["short_interest"])
        ]
        if data.get("short_interest") is not None
        else None,
        short_volume=[
            decode_EquityShortVolumePoint(item0)
            for item0 in read_list(data["short_volume"])
        ]
        if data.get("short_volume") is not None
        else None,
        source=read_str(data["source"]) if data.get("source") is not None else None,
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_EquityShortInterest(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> EquityShortInterest:
    data = read_object(value)
    return EquityShortInterest(
        average_daily_volume=read_decimal(data["average_daily_volume"])
        if data.get("average_daily_volume") is not None
        else None,
        change_percent=read_decimal(data["change_percent"])
        if data.get("change_percent") is not None
        else None,
        days_to_cover=read_decimal(data["days_to_cover"])
        if data.get("days_to_cover") is not None
        else None,
        id=read_str(data["id"]),
        previous_short_shares=read_decimal(data["previous_short_shares"]),
        revised=read_bool(data["revised"]),
        settlement_date=read_str(data["settlement_date"]),
        short_shares=read_decimal(data["short_shares"]),
        source=read_str(data["source"]) if data.get("source") is not None else None,
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_EquityShortInterestPoint(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> EquityShortInterestPoint:
    data = read_object(value)
    return EquityShortInterestPoint(
        average_daily_volume=read_decimal(data["average_daily_volume"])
        if data.get("average_daily_volume") is not None
        else None,
        change_percent=read_decimal(data["change_percent"])
        if data.get("change_percent") is not None
        else None,
        days_to_cover=read_decimal(data["days_to_cover"])
        if data.get("days_to_cover") is not None
        else None,
        previous_short_shares=read_decimal(data["previous_short_shares"]),
        revised=read_bool(data["revised"]),
        settlement_date=read_str(data["settlement_date"]),
        short_shares=read_decimal(data["short_shares"]),
    )


def decode_EquityShortVolumePoint(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> EquityShortVolumePoint:
    data = read_object(value)
    return EquityShortVolumePoint(
        markets=read_str(data["markets"]),
        short_exempt_volume=read_decimal(data["short_exempt_volume"]),
        short_volume=read_decimal(data["short_volume"]),
        short_volume_percent=read_decimal(data["short_volume_percent"])
        if data.get("short_volume_percent") is not None
        else None,
        total_volume=read_decimal(data["total_volume"]),
        trade_date=read_str(data["trade_date"]),
    )


def decode_EquitySplit(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> EquitySplit:
    data = read_object(value)
    return EquitySplit(
        date=read_str(data["date"]),
        factor=read_decimal(data["factor"]) if data.get("factor") is not None else None,
        ratio=read_str(data["ratio"]),
    )


def decode_EquitySplits(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> EquitySplits:
    data = read_object(value)
    return EquitySplits(
        id=read_str(data["id"]),
        splits=[decode_EquitySplit(item0) for item0 in read_list(data["splits"])],
        start=read_str(data["start"]) if data.get("start") is not None else None,
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_EquitySymbolList(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> EquitySymbolList:
    data = read_object(value)
    return EquitySymbolList(
        mic=read_str(data["mic"]),
        next_cursor=read_cursor(data["next_cursor"])
        if data.get("next_cursor") is not None
        else None,
        symbols=[decode_ListedSecurity(item0) for item0 in read_list(data["symbols"])],
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_EquityTechnicals(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> EquityTechnicals:
    data = read_object(value)
    return EquityTechnicals(
        acceleration=read_str(data["acceleration"])
        if data.get("acceleration") is not None
        else None,
        adjusted=read_bool(data["adjusted"]),
        fast_dperiod=read_int(data["fast_dperiod"])
        if data.get("fast_dperiod") is not None
        else None,
        fast_kperiod=read_int(data["fast_kperiod"])
        if data.get("fast_kperiod") is not None
        else None,
        fast_period=read_int(data["fast_period"])
        if data.get("fast_period") is not None
        else None,
        function=read_str(data["function"]),
        id=read_str(data["id"]),
        maximum=read_str(data["maximum"]) if data.get("maximum") is not None else None,
        methodology_url=read_str(data["methodology_url"])
        if data.get("methodology_url") is not None
        else None,
        next_cursor=read_cursor(data["next_cursor"])
        if data.get("next_cursor") is not None
        else None,
        period=read_int(data["period"]) if data.get("period") is not None else None,
        signal_period=read_int(data["signal_period"])
        if data.get("signal_period") is not None
        else None,
        slow_dperiod=read_int(data["slow_dperiod"])
        if data.get("slow_dperiod") is not None
        else None,
        slow_kperiod=read_int(data["slow_kperiod"])
        if data.get("slow_kperiod") is not None
        else None,
        slow_period=read_int(data["slow_period"])
        if data.get("slow_period") is not None
        else None,
        start=read_str(data["start"]) if data.get("start") is not None else None,
        values=[decode_TechnicalValue(item0) for item0 in read_list(data["values"])],
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_EquityValuation(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> EquityValuation:
    data = read_object(value)
    return EquityValuation(
        cash=read_decimal(data["cash"]) if data.get("cash") is not None else None,
        company_id=read_str(data["company_id"]),
        currency=read_str(data["currency"]),
        debt_as_of=read_str(data["debt_as_of"])
        if data.get("debt_as_of") is not None
        else None,
        dividend_per_share_ttm=read_decimal(data["dividend_per_share_ttm"])
        if data.get("dividend_per_share_ttm") is not None
        else None,
        dividend_yield=read_decimal(data["dividend_yield"])
        if data.get("dividend_yield") is not None
        else None,
        dividends_period_end=read_str(data["dividends_period_end"])
        if data.get("dividends_period_end") is not None
        else None,
        enterprise_value=read_decimal(data["enterprise_value"])
        if data.get("enterprise_value") is not None
        else None,
        eps_period_end=read_str(data["eps_period_end"])
        if data.get("eps_period_end") is not None
        else None,
        eps_ttm=read_decimal(data["eps_ttm"])
        if data.get("eps_ttm") is not None
        else None,
        equity_as_of=read_str(data["equity_as_of"])
        if data.get("equity_as_of") is not None
        else None,
        id=read_str(data["id"]),
        market_cap=read_decimal(data["market_cap"])
        if data.get("market_cap") is not None
        else None,
        pb_ratio=read_decimal(data["pb_ratio"])
        if data.get("pb_ratio") is not None
        else None,
        pe_ratio=read_decimal(data["pe_ratio"])
        if data.get("pe_ratio") is not None
        else None,
        ps_ratio=read_decimal(data["ps_ratio"])
        if data.get("ps_ratio") is not None
        else None,
        revenue_period_end=read_str(data["revenue_period_end"])
        if data.get("revenue_period_end") is not None
        else None,
        revenue_ttm=read_decimal(data["revenue_ttm"])
        if data.get("revenue_ttm") is not None
        else None,
        shares_as_of=read_str(data["shares_as_of"])
        if data.get("shares_as_of") is not None
        else None,
        shares_outstanding=read_decimal(data["shares_outstanding"])
        if data.get("shares_outstanding") is not None
        else None,
        timestamp=read_str(data["timestamp"]),
        total_debt=read_decimal(data["total_debt"])
        if data.get("total_debt") is not None
        else None,
        total_equity=read_decimal(data["total_equity"])
        if data.get("total_equity") is not None
        else None,
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_EquityValuationHistory(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> EquityValuationHistory:
    data = read_object(value)
    return EquityValuationHistory(
        company_id=read_str(data["company_id"]),
        currency=read_str(data["currency"]),
        id=read_str(data["id"]),
        points=[
            decode_EquityValuationPoint(item0) for item0 in read_list(data["points"])
        ],
        start=read_str(data["start"]) if data.get("start") is not None else None,
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_EquityValuationPoint(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> EquityValuationPoint:
    data = read_object(value)
    return EquityValuationPoint(
        date=read_str(data["date"]),
        dividend_yield=read_decimal(data["dividend_yield"])
        if data.get("dividend_yield") is not None
        else None,
        market_cap=read_decimal(data["market_cap"])
        if data.get("market_cap") is not None
        else None,
        pb_ratio=read_decimal(data["pb_ratio"])
        if data.get("pb_ratio") is not None
        else None,
        pe_ratio=read_decimal(data["pe_ratio"])
        if data.get("pe_ratio") is not None
        else None,
        price=read_decimal(data["price"]) if data.get("price") is not None else None,
        price_date=read_str(data["price_date"])
        if data.get("price_date") is not None
        else None,
        ps_ratio=read_decimal(data["ps_ratio"])
        if data.get("ps_ratio") is not None
        else None,
    )


def decode_EventDetail(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> EventDetail:
    data = read_object(value)
    return EventDetail(
        country=read_str(data["country"]),
        cursor=read_str(data["cursor"]),
        event_id=read_str(data["event_id"]),
        family=read_str(data["family"]),
        holiday_generation=read_int(data["holiday_generation"])
        if data.get("holiday_generation") is not None
        else None,
        holiday_year=read_int(data["holiday_year"])
        if data.get("holiday_year") is not None
        else None,
        recorded_at=read_str(data["recorded_at"]),
        release_id=read_str(data["release_id"])
        if data.get("release_id") is not None
        else None,
        resource_id=read_str(data["resource_id"])
        if data.get("resource_id") is not None
        else None,
        resource_version=read_str(data["resource_version"])
        if data.get("resource_version") is not None
        else None,
        type=read_str(data["type"]),
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_EventsPage(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> EventsPage:
    data = read_object(value)
    return EventsPage(
        cursor=read_str(data["cursor"]),
        events=[decode_DeliveryEvent(item0) for item0 in read_list(data["events"])],
        next_cursor=read_cursor(data["next_cursor"])
        if data.get("next_cursor") is not None
        else None,
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_ExchangeClosure(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> ExchangeClosure:
    data = read_object(value)
    return ExchangeClosure(
        closes_at=read_str(data["closes_at"])
        if data.get("closes_at") is not None
        else None,
        date=read_str(data["date"]),
        day_type=read_str(data["day_type"]),
        holiday_key=read_str(data["holiday_key"]),
        local_name=read_str(data["local_name"])
        if data.get("local_name") is not None
        else None,
        mic=read_str(data["mic"]),
        name=read_str(data["name"]),
        opens_at=read_str(data["opens_at"])
        if data.get("opens_at") is not None
        else None,
        segment=read_str(data["segment"]) if data.get("segment") is not None else None,
        status=read_str(data["status"]),
        type=read_str(data["type"]) if data.get("type") is not None else None,
    )


def decode_ExchangeClosures(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> ExchangeClosures:
    data = read_object(value)
    return ExchangeClosures(
        closures=[
            decode_ExchangeClosure(item0) for item0 in read_list(data["closures"])
        ],
        mic=read_str(data["mic"]),
        name=read_str(data["name"]),
        sessions=[
            decode_ExchangeSession(item0) for item0 in read_list(data["sessions"])
        ],
        timezone=read_str(data["timezone"]),
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_ExchangeList(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> ExchangeList:
    data = read_object(value)
    return ExchangeList(
        exchanges=[
            decode_ExchangeListing(item0) for item0 in read_list(data["exchanges"])
        ],
        source=read_str(data["source"]),
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_ExchangeListing(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> ExchangeListing:
    data = read_object(value)
    return ExchangeListing(
        calendar_years=[read_int(item0) for item0 in read_list(data["calendar_years"])],
        mic=read_str(data["mic"]),
        name=read_str(data["name"]),
        sessions=[
            decode_ExchangeSession(item0) for item0 in read_list(data["sessions"])
        ],
        timezone=read_str(data["timezone"]),
    )


def decode_ExchangeSession(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> ExchangeSession:
    data = read_object(value)
    return ExchangeSession(
        closes_at=read_str(data["closes_at"]),
        days=[read_str(item0) for item0 in read_list(data["days"])],
        name=read_str(data["name"]),
        opens_at=read_str(data["opens_at"]),
        phase=read_str(data["phase"]),
        valid_from=read_str(data["valid_from"]),
    )


def decode_ExchangeStatusAnswer(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> ExchangeStatusAnswer:
    data = read_object(value)
    return ExchangeStatusAnswer(
        at=read_str(data["at"]) if data.get("at") is not None else None,
        closes_at=read_str(data["closes_at"])
        if data.get("closes_at") is not None
        else None,
        day_type=read_str(data["day_type"])
        if data.get("day_type") is not None
        else None,
        exchanges=[
            decode_ExchangeStatusItem(item0) for item0 in read_list(data["exchanges"])
        ]
        if data.get("exchanges") is not None
        else None,
        holiday_calendar=read_str(data["holiday_calendar"])
        if data.get("holiday_calendar") is not None
        else None,
        holiday_key=read_str(data["holiday_key"])
        if data.get("holiday_key") is not None
        else None,
        mic=read_str(data["mic"]) if data.get("mic") is not None else None,
        name=read_str(data["name"]) if data.get("name") is not None else None,
        next_open_at=read_str(data["next_open_at"])
        if data.get("next_open_at") is not None
        else None,
        reason=read_str(data["reason"]) if data.get("reason") is not None else None,
        session=read_str(data["session"]) if data.get("session") is not None else None,
        source=read_str(data["source"]),
        status=read_str(data["status"]) if data.get("status") is not None else None,
        timezone=read_str(data["timezone"])
        if data.get("timezone") is not None
        else None,
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_ExchangeStatusItem(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> ExchangeStatusItem:
    data = read_object(value)
    return ExchangeStatusItem(
        at=read_str(data["at"]),
        closes_at=read_str(data["closes_at"])
        if data.get("closes_at") is not None
        else None,
        day_type=read_str(data["day_type"]),
        holiday_calendar=read_str(data["holiday_calendar"]),
        holiday_key=read_str(data["holiday_key"])
        if data.get("holiday_key") is not None
        else None,
        mic=read_str(data["mic"]),
        name=read_str(data["name"]),
        next_open_at=read_str(data["next_open_at"])
        if data.get("next_open_at") is not None
        else None,
        reason=read_str(data["reason"]) if data.get("reason") is not None else None,
        session=read_str(data["session"]) if data.get("session") is not None else None,
        status=read_str(data["status"]),
        timezone=read_str(data["timezone"]),
    )


def decode_ExtremeEvent(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> ExtremeEvent:
    data = read_object(value)
    return ExtremeEvent(
        as_of=read_str(data["as_of"]) if data.get("as_of") is not None else None,
        benchmark=read_str(data["benchmark"])
        if data.get("benchmark") is not None
        else None,
        closes_at=read_str(data["closes_at"])
        if data.get("closes_at") is not None
        else None,
        commodity_key=read_str(data["commodity_key"])
        if data.get("commodity_key") is not None
        else None,
        down=[decode_ExtremeLevel(item0) for item0 in read_list(data["down"])],
        event_id=read_str(data["event_id"]),
        observation=read_str(data["observation"]),
        price_currency=read_str(data["price_currency"])
        if data.get("price_currency") is not None
        else None,
        question=read_str(data["question"]),
        release_id=read_str(data["release_id"])
        if data.get("release_id") is not None
        else None,
        resolution=read_str(data["resolution"]),
        resolves_at=read_str(data["resolves_at"])
        if data.get("resolves_at") is not None
        else None,
        resolves_with=read_str(data["resolves_with"])
        if data.get("resolves_with") is not None
        else None,
        result=decode_PredictionResult(data["result"])
        if data.get("result") is not None
        else None,
        stale=read_bool(data["stale"]) if data.get("stale") is not None else None,
        status=read_str(data["status"]),
        topic_id=read_str(data["topic_id"]),
        unit=read_str(data["unit"]) if data.get("unit") is not None else None,
        unit_key=read_str(data["unit_key"])
        if data.get("unit_key") is not None
        else None,
        up=[decode_ExtremeLevel(item0) for item0 in read_list(data["up"])],
        venues=[decode_PredictionVenue(item0) for item0 in read_list(data["venues"])],
        window=decode_ExtremeWindow(data["window"]),
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_ExtremeLevel(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> ExtremeLevel:
    data = read_object(value)
    return ExtremeLevel(
        key=read_str(data["key"]),
        level=read_decimal(data["level"]),
        probability=read_str(data["probability"])
        if data.get("probability") is not None
        else None,
        quotes=[decode_Quote(item0) for item0 in read_list(data["quotes"])],
    )


def decode_ExtremeWindow(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> ExtremeWindow:
    data = read_object(value)
    return ExtremeWindow(
        end=read_str(data["end"]),
        start=read_str(data["start"]),
    )


def decode_FedProjection(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> FedProjection:
    data = read_object(value)
    return FedProjection(
        central_tendency_high=read_decimal(data["central_tendency_high"]),
        central_tendency_low=read_decimal(data["central_tendency_low"]),
        median=read_decimal(data["median"]),
        period=read_str(data["period"]),
        range_high=read_decimal(data["range_high"]),
        range_low=read_decimal(data["range_low"]),
        variable=read_str(data["variable"]),
    )


def decode_FedProjectionMeeting(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> FedProjectionMeeting:
    data = read_object(value)
    return FedProjectionMeeting(
        meeting_date=read_str(data["meeting_date"]),
        projections=[
            decode_FedProjection(item0) for item0 in read_list(data["projections"])
        ],
        source_url=read_str(data["source_url"]),
    )


def decode_FedProjections(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> FedProjections:
    data = read_object(value)
    return FedProjections(
        country=read_str(data["country"]),
        meeting_date=read_str(data["meeting_date"]),
        projections=[
            decode_FedProjection(item0) for item0 in read_list(data["projections"])
        ],
        source=read_str(data["source"]),
        source_url=read_str(data["source_url"]),
        unit=read_str(data["unit"]),
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_FedProjectionsHistory(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> FedProjectionsHistory:
    data = read_object(value)
    return FedProjectionsHistory(
        country=read_str(data["country"]),
        meetings=[
            decode_FedProjectionMeeting(item0) for item0 in read_list(data["meetings"])
        ],
        source=read_str(data["source"]),
        unit=read_str(data["unit"]),
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_FinancialRow(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> FinancialRow:
    data = read_object(value)
    return FinancialRow(
        currency=read_str(data["currency"])
        if data.get("currency") is not None
        else None,
        derived=[read_str(item0) for item0 in read_list(data["derived"])]
        if data.get("derived") is not None
        else None,
        end=read_str(data["end"]),
        fh=read_int(data["fh"]) if data.get("fh") is not None else None,
        filed=read_str(data["filed"]) if data.get("filed") is not None else None,
        form=read_str(data["form"]) if data.get("form") is not None else None,
        fq=read_int(data["fq"]) if data.get("fq") is not None else None,
        fy=read_int(data["fy"]),
        growth={
            key0: read_str(item0) for key0, item0 in read_object(data["growth"]).items()
        }
        if data.get("growth") is not None
        else None,
        restated={
            key0: decode_RestatedFigure(item0)
            for key0, item0 in read_object(data["restated"]).items()
        }
        if data.get("restated") is not None
        else None,
        units={
            key0: read_str(item0) for key0, item0 in read_object(data["units"]).items()
        }
        if data.get("units") is not None
        else None,
        items={
            key: read_decimal(item)
            for key, item in data.items()
            if item is not None
            and key
            not in [
                "currency",
                "derived",
                "end",
                "fh",
                "filed",
                "form",
                "fq",
                "fy",
                "growth",
                "restated",
                "units",
            ]
        },
    )


def decode_Financials(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> Financials:
    data = read_object(value)
    return Financials(
        annual=[decode_FinancialRow(item0) for item0 in read_list(data["annual"])]
        if data.get("annual") is not None
        else None,
        as_of=read_str(data["as_of"]) if data.get("as_of") is not None else None,
        basis=read_str(data["basis"]) if data.get("basis") is not None else None,
        currency=read_str(data["currency"])
        if data.get("currency") is not None
        else None,
        from_fy=read_int(data["from_fy"]) if data.get("from_fy") is not None else None,
        id=read_str(data["id"]),
        quarterly=[decode_FinancialRow(item0) for item0 in read_list(data["quarterly"])]
        if data.get("quarterly") is not None
        else None,
        segments=[decode_SegmentValue(item0) for item0 in read_list(data["segments"])]
        if data.get("segments") is not None
        else None,
        segments_unread=[
            read_str(item0) for item0 in read_list(data["segments_unread"])
        ]
        if data.get("segments_unread") is not None
        else None,
        semiannual=[
            decode_FinancialRow(item0) for item0 in read_list(data["semiannual"])
        ]
        if data.get("semiannual") is not None
        else None,
        ttm=[decode_FinancialRow(item0) for item0 in read_list(data["ttm"])]
        if data.get("ttm") is not None
        else None,
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_FindDatesOfficial(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> FindDatesOfficial:
    data = read_object(value)
    return FindDatesOfficial(
        country=read_str(data["country"]),
        dates=[read_str(item0) for item0 in read_list(data["dates"])],
        status=read_str(data["status"]),
    )


def decode_FindDatesResponse(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> FindDatesResponse:
    data = read_object(value)
    return FindDatesResponse(
        calendar=read_str(data["calendar"]),
        dates=[read_str(item0) for item0 in read_list(data["dates"])],
        kshaya=read_bool(data["kshaya"]) if data.get("kshaya") is not None else None,
        method=read_str(data["method"]),
        official=decode_FindDatesOfficial(data["official"])
        if data.get("official") is not None
        else None,
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_ForecastValue(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> ForecastValue:
    data = read_object(value)
    return ForecastValue(
        value=read_decimal(data["value"]),
        year=read_int(data["year"]),
    )


def decode_Forecasts(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> Forecasts:
    data = read_object(value)
    return Forecasts(
        country=read_str(data["country"]),
        edition=read_str(data["edition"]),
        indicator=read_str(data["indicator"]),
        publisher=read_str(data["publisher"])
        if data.get("publisher") is not None
        else None,
        unit=read_str(data["unit"]),
        values=[decode_ForecastValue(item0) for item0 in read_list(data["values"])],
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_FundAssetClassWeight(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> FundAssetClassWeight:
    data = read_object(value)
    return FundAssetClassWeight(
        asset_class=read_str(data["asset_class"]),
        percent_of_net_assets=read_decimal(data["percent_of_net_assets"]),
    )


def decode_FundCountryWeight(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> FundCountryWeight:
    data = read_object(value)
    return FundCountryWeight(
        country=read_str(data["country"]),
        percent_of_net_assets=read_decimal(data["percent_of_net_assets"]),
    )


def decode_FundDistribution(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> FundDistribution:
    data = read_object(value)
    return FundDistribution(
        amount=read_decimal(data["amount"]),
        currency=read_str(data["currency"]),
        derived=[read_str(item0) for item0 in read_list(data["derived"])]
        if data.get("derived") is not None
        else None,
        ex_date=read_str(data["ex_date"]),
        kind=read_str(data["kind"]) if data.get("kind") is not None else None,
        pay_date=read_str(data["pay_date"])
        if data.get("pay_date") is not None
        else None,
        record_date=read_str(data["record_date"])
        if data.get("record_date") is not None
        else None,
    )


def decode_FundDistributions(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> FundDistributions:
    data = read_object(value)
    return FundDistributions(
        distributions=[
            decode_FundDistribution(item0) for item0 in read_list(data["distributions"])
        ],
        frequency=read_str(data["frequency"])
        if data.get("frequency") is not None
        else None,
        id=read_str(data["id"]),
        next_cursor=read_cursor(data["next_cursor"])
        if data.get("next_cursor") is not None
        else None,
        start=read_str(data["start"]) if data.get("start") is not None else None,
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_FundEtfPrice(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> FundEtfPrice:
    data = read_object(value)
    return FundEtfPrice(
        change=read_decimal(data["change"]) if data.get("change") is not None else None,
        change_percent=read_decimal(data["change_percent"])
        if data.get("change_percent") is not None
        else None,
        currency=read_str(data["currency"]),
        id=read_str(data["id"]),
        market_session=read_str(data["market_session"]),
        previous_close=read_decimal(data["previous_close"])
        if data.get("previous_close") is not None
        else None,
        price=read_decimal(data["price"]),
        stale=read_bool(data["stale"]),
        symbol=read_str(data["symbol"]),
        timestamp=read_str(data["timestamp"]),
        type=read_str(data["type"]),
        volume=read_decimal(data["volume"]) if data.get("volume") is not None else None,
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_FundHolding(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> FundHolding:
    data = read_object(value)
    return FundHolding(
        amendment=read_bool(data["amendment"])
        if data.get("amendment") is not None
        else None,
        as_of=read_str(data["as_of"]),
        asset_category=read_str(data["asset_category"]),
        asset_class=read_str(data["asset_class"]),
        balance=read_decimal(data["balance"])
        if data.get("balance") is not None
        else None,
        balance_unit=read_str(data["balance_unit"])
        if data.get("balance_unit") is not None
        else None,
        company=read_str(data["company"]) if data.get("company") is not None else None,
        company_id=read_str(data["company_id"])
        if data.get("company_id") is not None
        else None,
        country=read_str(data["country"]) if data.get("country") is not None else None,
        currency=read_str(data["currency"])
        if data.get("currency") is not None
        else None,
        debt=decode_DebtTerms(data["debt"]) if data.get("debt") is not None else None,
        derivative_type=read_str(data["derivative_type"])
        if data.get("derivative_type") is not None
        else None,
        exchange_rate=read_decimal(data["exchange_rate"])
        if data.get("exchange_rate") is not None
        else None,
        fair_value_level=read_str(data["fair_value_level"])
        if data.get("fair_value_level") is not None
        else None,
        filed=read_str(data["filed"]),
        filing_id=read_str(data["filing_id"]),
        form=read_str(data["form"]),
        isin=read_str(data["isin"]) if data.get("isin") is not None else None,
        issuer=read_str(data["issuer"]),
        issuer_type=read_str(data["issuer_type"])
        if data.get("issuer_type") is not None
        else None,
        lei=read_str(data["lei"]) if data.get("lei") is not None else None,
        percent_of_net_assets=read_decimal(data["percent_of_net_assets"])
        if data.get("percent_of_net_assets") is not None
        else None,
        position=read_str(data["position"])
        if data.get("position") is not None
        else None,
        restricted=read_bool(data["restricted"])
        if data.get("restricted") is not None
        else None,
        securities_lending=decode_SecuritiesLending(data["securities_lending"])
        if data.get("securities_lending") is not None
        else None,
        ticker=read_str(data["ticker"]) if data.get("ticker") is not None else None,
        title=read_str(data["title"]) if data.get("title") is not None else None,
        value=read_decimal(data["value"]) if data.get("value") is not None else None,
        value_currency=read_str(data["value_currency"])
        if data.get("value_currency") is not None
        else None,
    )


def decode_FundHoldingsPage(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> FundHoldingsPage:
    data = read_object(value)
    return FundHoldingsPage(
        as_of=read_str(data["as_of"]) if data.get("as_of") is not None else None,
        built_at=read_str(data["built_at"])
        if data.get("built_at") is not None
        else None,
        composition=[
            decode_Composition(item0) for item0 in read_list(data["composition"])
        ],
        currency=read_str(data["currency"])
        if data.get("currency") is not None
        else None,
        fund=decode_FundTotals(data["fund"]) if data.get("fund") is not None else None,
        holdings=[decode_FundHolding(item0) for item0 in read_list(data["holdings"])],
        id=read_str(data["id"]),
        listings=[read_str(item0) for item0 in read_list(data["listings"])],
        name=read_str(data["name"]) if data.get("name") is not None else None,
        net_assets=read_decimal(data["net_assets"])
        if data.get("net_assets") is not None
        else None,
        next_cursor=read_cursor(data["next_cursor"])
        if data.get("next_cursor") is not None
        else None,
        period=read_str(data["period"]) if data.get("period") is not None else None,
        periods=[read_str(item0) for item0 in read_list(data["periods"])],
        registrant=read_str(data["registrant"])
        if data.get("registrant") is not None
        else None,
        registrant_id=read_str(data["registrant_id"])
        if data.get("registrant_id") is not None
        else None,
        returned=read_int(data["returned"]),
        tickers=[read_str(item0) for item0 in read_list(data["tickers"])],
        total_holdings=read_int(data["total_holdings"])
        if data.get("total_holdings") is not None
        else None,
        truncated=read_bool(data["truncated"])
        if data.get("truncated") is not None
        else None,
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_FundNavPrice(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> FundNavPrice:
    data = read_object(value)
    return FundNavPrice(
        change=read_decimal(data["change"]) if data.get("change") is not None else None,
        change_percent=read_decimal(data["change_percent"])
        if data.get("change_percent") is not None
        else None,
        currency=read_str(data["currency"]),
        date=read_str(data["date"]),
        id=read_str(data["id"]),
        nav=read_decimal(data["nav"]),
        previous_nav=read_decimal(data["previous_nav"])
        if data.get("previous_nav") is not None
        else None,
        stale=read_bool(data["stale"]),
        symbol=read_str(data["symbol"]),
        type=read_str(data["type"]),
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_FundPerformance(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> FundPerformance:
    data = read_object(value)
    return FundPerformance(
        as_of=read_str(data["as_of"]),
        currency=read_str(data["currency"]),
        derived=[read_str(item0) for item0 in read_list(data["derived"])],
        five_year_annualized=read_decimal(data["five_year_annualized"])
        if data.get("five_year_annualized") is not None
        else None,
        one_month=read_decimal(data["one_month"])
        if data.get("one_month") is not None
        else None,
        one_year=read_decimal(data["one_year"])
        if data.get("one_year") is not None
        else None,
        start_dates={
            key0: read_str(item0)
            for key0, item0 in read_object(data["start_dates"]).items()
        },
        three_month=read_decimal(data["three_month"])
        if data.get("three_month") is not None
        else None,
        three_year_annualized=read_decimal(data["three_year_annualized"])
        if data.get("three_year_annualized") is not None
        else None,
        year_to_date=read_decimal(data["year_to_date"])
        if data.get("year_to_date") is not None
        else None,
    )


def decode_FundPortfolio(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> FundPortfolio:
    data = read_object(value)
    return FundPortfolio(
        as_of=read_str(data["as_of"]),
        asset_class_weights=[
            decode_FundAssetClassWeight(item0)
            for item0 in read_list(data["asset_class_weights"])
        ]
        if data.get("asset_class_weights") is not None
        else None,
        country_weights=[
            decode_FundCountryWeight(item0)
            for item0 in read_list(data["country_weights"])
        ]
        if data.get("country_weights") is not None
        else None,
        currency=read_str(data["currency"])
        if data.get("currency") is not None
        else None,
        derived=[read_str(item0) for item0 in read_list(data["derived"])],
        filed=read_str(data["filed"]),
        filing_id=read_str(data["filing_id"]),
        holdings_count=read_int(data["holdings_count"]),
        net_assets=read_decimal(data["net_assets"])
        if data.get("net_assets") is not None
        else None,
        sector_unclassified_percent=read_decimal(data["sector_unclassified_percent"])
        if data.get("sector_unclassified_percent") is not None
        else None,
        sector_weights=[
            decode_FundSectorWeight(item0)
            for item0 in read_list(data["sector_weights"])
        ]
        if data.get("sector_weights") is not None
        else None,
        top_holdings=[
            decode_FundTopHolding(item0) for item0 in read_list(data["top_holdings"])
        ],
    )


def decode_FundPriceError(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> FundPriceError:
    data = read_object(value)
    return FundPriceError(
        code=read_str(data["code"]),
        id=read_str(data["id"]),
    )


def decode_FundPrices(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> FundPrices:
    data = read_object(value)
    return FundPrices(
        errors=[decode_FundPriceError(item0) for item0 in read_list(data["errors"])],
        prices=[decode_FundPriceItem(item0) for item0 in read_list(data["prices"])],
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_FundProfile(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> FundProfile:
    data = read_object(value)
    return FundProfile(
        country=read_str(data["country"]) if data.get("country") is not None else None,
        currency=read_str(data["currency"]),
        id=read_str(data["id"]),
        mic=read_str(data["mic"]) if data.get("mic") is not None else None,
        name=read_str(data["name"]),
        performance=decode_FundPerformance(data["performance"])
        if data.get("performance") is not None
        else None,
        portfolio=decode_FundPortfolio(data["portfolio"])
        if data.get("portfolio") is not None
        else None,
        prospectus=decode_FundProspectus(data["prospectus"])
        if data.get("prospectus") is not None
        else None,
        registration=decode_FundRegistration(data["registration"])
        if data.get("registration") is not None
        else None,
        symbol=read_str(data["symbol"]),
        type=read_str(data["type"]),
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_FundProspectus(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> FundProspectus:
    data = read_object(value)
    return FundProspectus(
        acquired_fund_fees=read_decimal(data["acquired_fund_fees"])
        if data.get("acquired_fund_fees") is not None
        else None,
        as_of=read_str(data["as_of"]),
        distribution_fee=read_decimal(data["distribution_fee"])
        if data.get("distribution_fee") is not None
        else None,
        expense_ratio=read_decimal(data["expense_ratio"]),
        fee_waiver=read_decimal(data["fee_waiver"])
        if data.get("fee_waiver") is not None
        else None,
        filing_id=read_str(data["filing_id"]),
        inception_date=read_str(data["inception_date"])
        if data.get("inception_date") is not None
        else None,
        management_fee=read_decimal(data["management_fee"])
        if data.get("management_fee") is not None
        else None,
        max_deferred_sales_charge=read_decimal(data["max_deferred_sales_charge"])
        if data.get("max_deferred_sales_charge") is not None
        else None,
        max_sales_charge=read_decimal(data["max_sales_charge"])
        if data.get("max_sales_charge") is not None
        else None,
        net_expense_ratio=read_decimal(data["net_expense_ratio"])
        if data.get("net_expense_ratio") is not None
        else None,
        other_expenses=read_decimal(data["other_expenses"])
        if data.get("other_expenses") is not None
        else None,
        portfolio_turnover=read_decimal(data["portfolio_turnover"])
        if data.get("portfolio_turnover") is not None
        else None,
        redemption_fee=read_decimal(data["redemption_fee"])
        if data.get("redemption_fee") is not None
        else None,
    )


def decode_FundRegistration(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> FundRegistration:
    data = read_object(value)
    return FundRegistration(
        as_of=read_str(data["as_of"]),
        categories=[read_str(item0) for item0 in read_list(data["categories"])],
        family=read_str(data["family"]) if data.get("family") is not None else None,
        filing_id=read_str(data["filing_id"]),
    )


def decode_FundReturn(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> FundReturn:
    data = read_object(value)
    return FundReturn(
        class_id=read_str(data["class_id"]),
        month_1=read_decimal(data["month_1"])
        if data.get("month_1") is not None
        else None,
        month_2=read_decimal(data["month_2"])
        if data.get("month_2") is not None
        else None,
        month_3=read_decimal(data["month_3"])
        if data.get("month_3") is not None
        else None,
    )


def decode_FundSearchResult(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> FundSearchResult:
    data = read_object(value)
    return FundSearchResult(
        country=read_str(data["country"]) if data.get("country") is not None else None,
        currency=read_str(data["currency"]),
        id=read_str(data["id"]),
        mic=read_str(data["mic"]) if data.get("mic") is not None else None,
        name=read_str(data["name"]),
        symbol=read_str(data["symbol"]),
        type=read_str(data["type"]),
    )


def decode_FundSearchResults(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> FundSearchResults:
    data = read_object(value)
    return FundSearchResults(
        next_cursor=read_cursor(data["next_cursor"])
        if data.get("next_cursor") is not None
        else None,
        results=[
            decode_FundSearchResult(item0) for item0 in read_list(data["results"])
        ],
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_FundSectorWeight(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> FundSectorWeight:
    data = read_object(value)
    return FundSectorWeight(
        isic_section=read_str(data["isic_section"]),
        percent_of_net_assets=read_decimal(data["percent_of_net_assets"]),
        sector=read_str(data["sector"]),
    )


def decode_FundSplits(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> FundSplits:
    data = read_object(value)
    return FundSplits(
        id=read_str(data["id"]),
        splits=[decode_EquitySplit(item0) for item0 in read_list(data["splits"])],
        start=read_str(data["start"]) if data.get("start") is not None else None,
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_FundTopHolding(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> FundTopHolding:
    data = read_object(value)
    return FundTopHolding(
        asset_class=read_str(data["asset_class"]),
        company_id=read_str(data["company_id"])
        if data.get("company_id") is not None
        else None,
        country=read_str(data["country"]) if data.get("country") is not None else None,
        coupon_rate=read_decimal(data["coupon_rate"])
        if data.get("coupon_rate") is not None
        else None,
        issuer=read_str(data["issuer"]),
        maturity_date=read_str(data["maturity_date"])
        if data.get("maturity_date") is not None
        else None,
        percent_of_net_assets=read_decimal(data["percent_of_net_assets"]),
        ticker=read_str(data["ticker"]) if data.get("ticker") is not None else None,
        title=read_str(data["title"]) if data.get("title") is not None else None,
        value=read_decimal(data["value"]) if data.get("value") is not None else None,
    )


def decode_FundTotals(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> FundTotals:
    data = read_object(value)
    return FundTotals(
        borrowings_after_year=read_decimal(data["borrowings_after_year"])
        if data.get("borrowings_after_year") is not None
        else None,
        borrowings_within_year=read_decimal(data["borrowings_within_year"])
        if data.get("borrowings_within_year") is not None
        else None,
        cash_not_in_holdings=read_decimal(data["cash_not_in_holdings"])
        if data.get("cash_not_in_holdings") is not None
        else None,
        credit_spread_risk_investment_grade=decode_Tenors(
            data["credit_spread_risk_investment_grade"]
        )
        if data.get("credit_spread_risk_investment_grade") is not None
        else None,
        credit_spread_risk_non_investment_grade=decode_Tenors(
            data["credit_spread_risk_non_investment_grade"]
        )
        if data.get("credit_spread_risk_non_investment_grade") is not None
        else None,
        delayed_delivery_payables=read_decimal(data["delayed_delivery_payables"])
        if data.get("delayed_delivery_payables") is not None
        else None,
        interest_rate_risk=[
            decode_RateRisk(item0) for item0 in read_list(data["interest_rate_risk"])
        ],
        liquidation_preference=read_decimal(data["liquidation_preference"])
        if data.get("liquidation_preference") is not None
        else None,
        net_assets=read_decimal(data["net_assets"])
        if data.get("net_assets") is not None
        else None,
        returns=[decode_FundReturn(item0) for item0 in read_list(data["returns"])],
        securities_lending_borrowers=[
            decode_LendingBorrower(item0)
            for item0 in read_list(data["securities_lending_borrowers"])
        ],
        standby_commitment_payables=read_decimal(data["standby_commitment_payables"])
        if data.get("standby_commitment_payables") is not None
        else None,
        total_assets=read_decimal(data["total_assets"])
        if data.get("total_assets") is not None
        else None,
        total_liabilities=read_decimal(data["total_liabilities"])
        if data.get("total_liabilities") is not None
        else None,
    )


def decode_FxBar(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> FxBar:
    data = read_object(value)
    return FxBar(
        close=read_decimal(data["close"]),
        high=read_decimal(data["high"]) if data.get("high") is not None else None,
        indicator=decode_BarIndicator(data["indicator"])
        if data.get("indicator") is not None
        else None,
        low=read_decimal(data["low"]) if data.get("low") is not None else None,
        open=read_decimal(data["open"]) if data.get("open") is not None else None,
        timestamp=read_str(data["timestamp"]),
    )


def decode_FxBars(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> FxBars:
    data = read_object(value)
    return FxBars(
        bars=[decode_FxBar(item0) for item0 in read_list(data["bars"])],
        base=read_str(data["base"]),
        currency=read_str(data["currency"]),
        end=read_str(data["end"]) if data.get("end") is not None else None,
        indicator_parameters=decode_BarIndicatorParameters(data["indicator_parameters"])
        if data.get("indicator_parameters") is not None
        else None,
        next_cursor=read_cursor(data["next_cursor"])
        if data.get("next_cursor") is not None
        else None,
        start=read_str(data["start"]) if data.get("start") is not None else None,
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_FxConversion(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> FxConversion:
    data = read_object(value)
    return FxConversion(
        converted=read_decimal(data["converted"]),
        from_=read_str(data["from"]),
        market_session=read_str(data["market_session"]),
        rate=read_decimal(data["rate"]),
        stale=read_bool(data["stale"]),
        timestamp=read_str(data["timestamp"]),
        to=read_str(data["to"]),
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_FxHistoricalObservation(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> FxHistoricalObservation:
    data = read_object(value)
    return FxHistoricalObservation(
        date=read_str(data["date"]),
        rates=[decode_FxHistoricalRate(item0) for item0 in read_list(data["rates"])],
    )


def decode_FxHistoricalRate(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> FxHistoricalRate:
    data = read_object(value)
    return FxHistoricalRate(
        currency=read_str(data["currency"]),
        rate=read_decimal(data["rate"]),
    )


def decode_FxHistory(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> FxHistory:
    data = read_object(value)
    return FxHistory(
        base=read_str(data["base"]),
        end_date=read_str(data["end_date"])
        if data.get("end_date") is not None
        else None,
        next_cursor=read_cursor(data["next_cursor"])
        if data.get("next_cursor") is not None
        else None,
        observations=[
            decode_FxHistoricalObservation(item0)
            for item0 in read_list(data["observations"])
        ],
        start_date=read_str(data["start_date"])
        if data.get("start_date") is not None
        else None,
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_FxRate(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> FxRate:
    data = read_object(value)
    return FxRate(
        currency=read_str(data["currency"]),
        rate=read_decimal(data["rate"]),
        stale=read_bool(data["stale"]),
        timestamp=read_str(data["timestamp"]),
    )


def decode_FxRates(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> FxRates:
    data = read_object(value)
    return FxRates(
        base=read_str(data["base"]),
        market_session=read_str(data["market_session"]),
        rates=[decode_FxRate(item0) for item0 in read_list(data["rates"])],
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_Gdp(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> Gdp:
    data = read_object(value)
    return Gdp(
        annualized=read_bool(data["annualized"])
        if data.get("annualized") is not None
        else None,
        country=read_str(data["country"]),
        currency=read_str(data["currency"]),
        not_seasonally_adjusted=read_bool(data["not_seasonally_adjusted"])
        if data.get("not_seasonally_adjusted") is not None
        else None,
        period=read_str(data["period"]),
        price_basis=read_str(data["price_basis"])
        if data.get("price_basis") is not None
        else None,
        released_on=read_str(data["released_on"]),
        seasonal_adjustment=read_str(data["seasonal_adjustment"])
        if data.get("seasonal_adjustment") is not None
        else None,
        source=decode_SeriesSource(data["source"])
        if data.get("source") is not None
        else None,
        value=read_decimal(data["value"]),
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_GdpDeflatorHistory(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> GdpDeflatorHistory:
    data = read_object(value)
    return GdpDeflatorHistory(
        country=read_str(data["country"]),
        currency=read_str(data["currency"])
        if data.get("currency") is not None
        else None,
        next_cursor=read_cursor(data["next_cursor"])
        if data.get("next_cursor") is not None
        else None,
        observations=[
            decode_DepthObservation(item0) for item0 in read_list(data["observations"])
        ],
        series_id=read_str(data["series_id"]),
        source=decode_SeriesSource(data["source"]),
        unit=read_str(data["unit"]),
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_GdpDeflatorLatest(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> GdpDeflatorLatest:
    data = read_object(value)
    return GdpDeflatorLatest(
        country=read_str(data["country"]),
        currency=read_str(data["currency"])
        if data.get("currency") is not None
        else None,
        period=read_str(data["period"]),
        release_status=read_str(data["release_status"])
        if data.get("release_status") is not None
        else None,
        released_on=read_str(data["released_on"])
        if data.get("released_on") is not None
        else None,
        series_id=read_str(data["series_id"]),
        source=decode_SeriesSource(data["source"]),
        status=read_str(data["status"]) if data.get("status") is not None else None,
        unit=read_str(data["unit"]),
        value=read_decimal(data["value"]),
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_GdpGrowth(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> GdpGrowth:
    data = read_object(value)
    return GdpGrowth(
        annualization=read_str(data["annualization"])
        if data.get("annualization") is not None
        else None,
        annualized=read_bool(data["annualized"])
        if data.get("annualized") is not None
        else None,
        calculated=[read_str(item0) for item0 in read_list(data["calculated"])]
        if data.get("calculated") is not None
        else None,
        country=read_str(data["country"]),
        not_seasonally_adjusted=read_bool(data["not_seasonally_adjusted"])
        if data.get("not_seasonally_adjusted") is not None
        else None,
        period=read_str(data["period"]),
        provisional=read_bool(data["provisional"])
        if data.get("provisional") is not None
        else None,
        published_at=read_str(data["published_at"])
        if data.get("published_at") is not None
        else None,
        quarter_over_quarter=read_decimal(data["quarter_over_quarter"])
        if data.get("quarter_over_quarter") is not None
        else None,
        quarter_over_quarter_not_seasonally_adjusted=read_bool(
            data["quarter_over_quarter_not_seasonally_adjusted"]
        )
        if data.get("quarter_over_quarter_not_seasonally_adjusted") is not None
        else None,
        quarter_over_quarter_seasonal_adjustment=read_str(
            data["quarter_over_quarter_seasonal_adjustment"]
        )
        if data.get("quarter_over_quarter_seasonal_adjustment") is not None
        else None,
        quarter_over_quarter_seasonally_adjusted=read_bool(
            data["quarter_over_quarter_seasonally_adjusted"]
        )
        if data.get("quarter_over_quarter_seasonally_adjusted") is not None
        else None,
        released_on=read_str(data["released_on"]),
        seasonal_adjustment=read_str(data["seasonal_adjustment"])
        if data.get("seasonal_adjustment") is not None
        else None,
        seasonally_adjusted=read_bool(data["seasonally_adjusted"])
        if data.get("seasonally_adjusted") is not None
        else None,
        source=decode_SeriesSource(data["source"])
        if data.get("source") is not None
        else None,
        stage=read_str(data["stage"]) if data.get("stage") is not None else None,
        year_over_year=read_decimal(data["year_over_year"]),
        year_over_year_not_seasonally_adjusted=read_bool(
            data["year_over_year_not_seasonally_adjusted"]
        )
        if data.get("year_over_year_not_seasonally_adjusted") is not None
        else None,
        year_over_year_seasonal_adjustment=read_str(
            data["year_over_year_seasonal_adjustment"]
        )
        if data.get("year_over_year_seasonal_adjustment") is not None
        else None,
        year_over_year_seasonally_adjusted=read_bool(
            data["year_over_year_seasonally_adjusted"]
        )
        if data.get("year_over_year_seasonally_adjusted") is not None
        else None,
        year_to_date=read_decimal(data["year_to_date"])
        if data.get("year_to_date") is not None
        else None,
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_GdpGrowthHistory(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> GdpGrowthHistory:
    data = read_object(value)
    return GdpGrowthHistory(
        annualization=read_str(data["annualization"])
        if data.get("annualization") is not None
        else None,
        annualized=read_bool(data["annualized"])
        if data.get("annualized") is not None
        else None,
        as_of=read_str(data["as_of"]) if data.get("as_of") is not None else None,
        country=read_str(data["country"]),
        frequency=read_str(data["frequency"])
        if data.get("frequency") is not None
        else None,
        next_cursor=read_cursor(data["next_cursor"])
        if data.get("next_cursor") is not None
        else None,
        not_seasonally_adjusted=read_bool(data["not_seasonally_adjusted"])
        if data.get("not_seasonally_adjusted") is not None
        else None,
        observations=[
            decode_GdpGrowthHistoryObservation(item0)
            for item0 in read_list(data["observations"])
        ],
        quarter_over_quarter_not_seasonally_adjusted=read_bool(
            data["quarter_over_quarter_not_seasonally_adjusted"]
        )
        if data.get("quarter_over_quarter_not_seasonally_adjusted") is not None
        else None,
        quarter_over_quarter_seasonal_adjustment=read_str(
            data["quarter_over_quarter_seasonal_adjustment"]
        )
        if data.get("quarter_over_quarter_seasonal_adjustment") is not None
        else None,
        quarter_over_quarter_seasonally_adjusted=read_bool(
            data["quarter_over_quarter_seasonally_adjusted"]
        )
        if data.get("quarter_over_quarter_seasonally_adjusted") is not None
        else None,
        seasonal_adjustment=read_str(data["seasonal_adjustment"])
        if data.get("seasonal_adjustment") is not None
        else None,
        seasonally_adjusted=read_bool(data["seasonally_adjusted"])
        if data.get("seasonally_adjusted") is not None
        else None,
        source=decode_SeriesSource(data["source"])
        if data.get("source") is not None
        else None,
        start=read_str(data["start"]) if data.get("start") is not None else None,
        year_over_year_not_seasonally_adjusted=read_bool(
            data["year_over_year_not_seasonally_adjusted"]
        )
        if data.get("year_over_year_not_seasonally_adjusted") is not None
        else None,
        year_over_year_seasonal_adjustment=read_str(
            data["year_over_year_seasonal_adjustment"]
        )
        if data.get("year_over_year_seasonal_adjustment") is not None
        else None,
        year_over_year_seasonally_adjusted=read_bool(
            data["year_over_year_seasonally_adjusted"]
        )
        if data.get("year_over_year_seasonally_adjusted") is not None
        else None,
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_GdpGrowthHistoryObservation(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> GdpGrowthHistoryObservation:
    data = read_object(value)
    return GdpGrowthHistoryObservation(
        annualization=read_str(data["annualization"])
        if data.get("annualization") is not None
        else None,
        annualized=read_bool(data["annualized"])
        if data.get("annualized") is not None
        else None,
        calculated=[read_str(item0) for item0 in read_list(data["calculated"])]
        if data.get("calculated") is not None
        else None,
        first_reported_at=read_str(data["first_reported_at"])
        if data.get("first_reported_at") is not None
        else None,
        not_seasonally_adjusted=read_bool(data["not_seasonally_adjusted"])
        if data.get("not_seasonally_adjusted") is not None
        else None,
        period=read_str(data["period"]),
        provisional=read_bool(data["provisional"])
        if data.get("provisional") is not None
        else None,
        quarter_over_quarter=read_decimal(data["quarter_over_quarter"])
        if data.get("quarter_over_quarter") is not None
        else None,
        quarter_over_quarter_not_seasonally_adjusted=read_bool(
            data["quarter_over_quarter_not_seasonally_adjusted"]
        )
        if data.get("quarter_over_quarter_not_seasonally_adjusted") is not None
        else None,
        quarter_over_quarter_seasonal_adjustment=read_str(
            data["quarter_over_quarter_seasonal_adjustment"]
        )
        if data.get("quarter_over_quarter_seasonal_adjustment") is not None
        else None,
        quarter_over_quarter_seasonally_adjusted=read_bool(
            data["quarter_over_quarter_seasonally_adjusted"]
        )
        if data.get("quarter_over_quarter_seasonally_adjusted") is not None
        else None,
        seasonal_adjustment=read_str(data["seasonal_adjustment"])
        if data.get("seasonal_adjustment") is not None
        else None,
        seasonally_adjusted=read_bool(data["seasonally_adjusted"])
        if data.get("seasonally_adjusted") is not None
        else None,
        source=decode_SeriesSource(data["source"])
        if data.get("source") is not None
        else None,
        stage=read_str(data["stage"]) if data.get("stage") is not None else None,
        year_over_year=read_decimal(data["year_over_year"])
        if data.get("year_over_year") is not None
        else None,
        year_over_year_not_seasonally_adjusted=read_bool(
            data["year_over_year_not_seasonally_adjusted"]
        )
        if data.get("year_over_year_not_seasonally_adjusted") is not None
        else None,
        year_over_year_seasonal_adjustment=read_str(
            data["year_over_year_seasonal_adjustment"]
        )
        if data.get("year_over_year_seasonal_adjustment") is not None
        else None,
        year_over_year_seasonally_adjusted=read_bool(
            data["year_over_year_seasonally_adjusted"]
        )
        if data.get("year_over_year_seasonally_adjusted") is not None
        else None,
        year_to_date=read_decimal(data["year_to_date"])
        if data.get("year_to_date") is not None
        else None,
    )


def decode_GdpHistory(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> GdpHistory:
    data = read_object(value)
    return GdpHistory(
        annualized=read_bool(data["annualized"])
        if data.get("annualized") is not None
        else None,
        as_of=read_str(data["as_of"]) if data.get("as_of") is not None else None,
        country=read_str(data["country"]),
        currency=read_str(data["currency"]),
        frequency=read_str(data["frequency"])
        if data.get("frequency") is not None
        else None,
        next_cursor=read_cursor(data["next_cursor"])
        if data.get("next_cursor") is not None
        else None,
        not_seasonally_adjusted=read_bool(data["not_seasonally_adjusted"])
        if data.get("not_seasonally_adjusted") is not None
        else None,
        observations=[
            decode_GdpHistoryObservation(item0)
            for item0 in read_list(data["observations"])
        ],
        price_basis=read_str(data["price_basis"])
        if data.get("price_basis") is not None
        else None,
        seasonal_adjustment=read_str(data["seasonal_adjustment"])
        if data.get("seasonal_adjustment") is not None
        else None,
        source=decode_SeriesSource(data["source"])
        if data.get("source") is not None
        else None,
        start=read_str(data["start"]) if data.get("start") is not None else None,
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_GdpHistoryObservation(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> GdpHistoryObservation:
    data = read_object(value)
    return GdpHistoryObservation(
        first_reported_at=read_str(data["first_reported_at"])
        if data.get("first_reported_at") is not None
        else None,
        period=read_str(data["period"]),
        value=read_decimal(data["value"]),
    )


def decode_GovernmentConsumptionHistory(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> GovernmentConsumptionHistory:
    data = read_object(value)
    return GovernmentConsumptionHistory(
        country=read_str(data["country"]),
        currency=read_str(data["currency"])
        if data.get("currency") is not None
        else None,
        next_cursor=read_cursor(data["next_cursor"])
        if data.get("next_cursor") is not None
        else None,
        observations=[
            decode_DepthObservation(item0) for item0 in read_list(data["observations"])
        ],
        price_basis=read_str(data["price_basis"]),
        series_id=read_str(data["series_id"]),
        source=decode_SeriesSource(data["source"]),
        unit=read_str(data["unit"]),
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_GovernmentConsumptionLatest(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> GovernmentConsumptionLatest:
    data = read_object(value)
    return GovernmentConsumptionLatest(
        country=read_str(data["country"]),
        currency=read_str(data["currency"])
        if data.get("currency") is not None
        else None,
        period=read_str(data["period"]),
        price_basis=read_str(data["price_basis"]),
        release_status=read_str(data["release_status"])
        if data.get("release_status") is not None
        else None,
        released_on=read_str(data["released_on"])
        if data.get("released_on") is not None
        else None,
        series_id=read_str(data["series_id"]),
        source=decode_SeriesSource(data["source"]),
        status=read_str(data["status"]) if data.get("status") is not None else None,
        unit=read_str(data["unit"]),
        value=read_decimal(data["value"]),
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_GovernmentDefinition(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> GovernmentDefinition:
    data = read_object(value)
    return GovernmentDefinition(
        annualization=read_str(data["annualization"]),
        government_scope=read_str(data["government_scope"]),
        price_basis=read_str(data["price_basis"]),
        reference_period=read_str(data["reference_period"])
        if data.get("reference_period") is not None
        else None,
        seasonal_adjustment=read_str(data["seasonal_adjustment"]),
    )


def decode_GovernmentFinance(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> GovernmentFinance:
    data = read_object(value)
    return GovernmentFinance(
        country=read_str(data["country"]),
        edition=read_str(data["edition"]),
        indicator=read_str(data["indicator"]),
        kind=read_str(data["kind"]),
        source=read_str(data["source"]) if data.get("source") is not None else None,
        unit=read_str(data["unit"]),
        value=read_decimal(data["value"]),
        year=read_int(data["year"]),
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_GovernmentFinanceHistory(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> GovernmentFinanceHistory:
    data = read_object(value)
    return GovernmentFinanceHistory(
        country=read_str(data["country"]),
        edition=read_str(data["edition"]),
        indicator=read_str(data["indicator"]),
        observations=[
            decode_GovernmentFinanceValue(item0)
            for item0 in read_list(data["observations"])
        ],
        source=read_str(data["source"]) if data.get("source") is not None else None,
        unit=read_str(data["unit"]),
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_GovernmentFinanceValue(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> GovernmentFinanceValue:
    data = read_object(value)
    return GovernmentFinanceValue(
        kind=read_str(data["kind"]),
        value=read_decimal(data["value"]),
        year=read_int(data["year"]),
    )


def decode_GovernmentSeries(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> GovernmentSeries:
    data = read_object(value)
    return GovernmentSeries(
        country=read_str(data["country"]),
        currency=read_str(data["currency"])
        if data.get("currency") is not None
        else None,
        definition=decode_GovernmentDefinition(data["definition"]),
        family=read_str(data["family"]),
        first_period=read_str(data["first_period"])
        if data.get("first_period") is not None
        else None,
        frequency=read_str(data["frequency"]),
        is_default=read_bool(data["is_default"])
        if data.get("is_default") is not None
        else None,
        last_period=read_str(data["last_period"])
        if data.get("last_period") is not None
        else None,
        name=read_str(data["name"]),
        series_id=read_str(data["series_id"]),
        unit=read_str(data["unit"]),
    )


def decode_HarmonisedDefinition(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> HarmonisedDefinition:
    data = read_object(value)
    return HarmonisedDefinition(
        annualization=read_str(data["annualization"])
        if data.get("annualization") is not None
        else None,
        base_period=read_str(data["base_period"])
        if data.get("base_period") is not None
        else None,
        base_value=read_decimal(data["base_value"])
        if data.get("base_value") is not None
        else None,
        classification=read_str(data["classification"]),
        measure=read_str(data["measure"]),
        seasonal_adjustment=read_str(data["seasonal_adjustment"]),
    )


def decode_HarmonisedInflationHistory(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> HarmonisedInflationHistory:
    data = read_object(value)
    return HarmonisedInflationHistory(
        base_period=read_str(data["base_period"])
        if data.get("base_period") is not None
        else None,
        base_value=read_decimal(data["base_value"])
        if data.get("base_value") is not None
        else None,
        classification=read_str(data["classification"]),
        country=read_str(data["country"]),
        currency=read_str(data["currency"])
        if data.get("currency") is not None
        else None,
        measure=read_str(data["measure"]),
        next_cursor=read_cursor(data["next_cursor"])
        if data.get("next_cursor") is not None
        else None,
        observations=[
            decode_SignedDepthObservation(item0)
            for item0 in read_list(data["observations"])
        ],
        seasonal_adjustment=read_str(data["seasonal_adjustment"]),
        series_id=read_str(data["series_id"]),
        source=decode_SeriesSource(data["source"]),
        unit=read_str(data["unit"]),
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_HarmonisedInflationLatest(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> HarmonisedInflationLatest:
    data = read_object(value)
    return HarmonisedInflationLatest(
        base_period=read_str(data["base_period"])
        if data.get("base_period") is not None
        else None,
        base_value=read_decimal(data["base_value"])
        if data.get("base_value") is not None
        else None,
        classification=read_str(data["classification"]),
        country=read_str(data["country"]),
        currency=read_str(data["currency"])
        if data.get("currency") is not None
        else None,
        measure=read_str(data["measure"]),
        period=read_str(data["period"]),
        release_status=read_str(data["release_status"])
        if data.get("release_status") is not None
        else None,
        seasonal_adjustment=read_str(data["seasonal_adjustment"]),
        series_id=read_str(data["series_id"]),
        source=decode_SeriesSource(data["source"]),
        status=read_str(data["status"]) if data.get("status") is not None else None,
        unit=read_str(data["unit"]),
        value=read_decimal(data["value"]),
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_HarmonisedInflationSeries(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> HarmonisedInflationSeries:
    data = read_object(value)
    return HarmonisedInflationSeries(
        country=read_str(data["country"]),
        currency=read_str(data["currency"])
        if data.get("currency") is not None
        else None,
        definition=decode_HarmonisedDefinition(data["definition"]),
        family=read_str(data["family"]),
        first_period=read_str(data["first_period"])
        if data.get("first_period") is not None
        else None,
        frequency=read_str(data["frequency"]),
        is_default=read_bool(data["is_default"])
        if data.get("is_default") is not None
        else None,
        last_period=read_str(data["last_period"])
        if data.get("last_period") is not None
        else None,
        name=read_str(data["name"]),
        series_id=read_str(data["series_id"]),
        unit=read_str(data["unit"]),
    )


def decode_HijriDate(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> HijriDate:
    data = read_object(value)
    return HijriDate(
        adjustment=read_int(data["adjustment"]),
        after_sunset=read_bool(data["after_sunset"]),
        day=read_int(data["day"]),
        days_in_month=read_int(data["days_in_month"]),
        method=read_str(data["method"]),
        month=read_int(data["month"]),
        official=decode_HijriOfficial(data["official"])
        if data.get("official") is not None
        else None,
        year=read_int(data["year"]),
    )


def decode_HijriOfficial(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> HijriOfficial:
    data = read_object(value)
    return HijriOfficial(
        country=read_str(data["country"]),
        day=read_int(data["day"]) if data.get("day") is not None else None,
        status=read_str(data["status"]),
    )


def decode_HijriOfficialMonth(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> HijriOfficialMonth:
    data = read_object(value)
    return HijriOfficialMonth(
        announced_on=read_str(data["announced_on"])
        if data.get("announced_on") is not None
        else None,
        authority=read_str(data["authority"])
        if data.get("authority") is not None
        else None,
        calculated_start=read_str(data["calculated_start"]),
        decision_expected_on=read_str(data["decision_expected_on"])
        if data.get("decision_expected_on") is not None
        else None,
        month=read_int(data["month"]),
        no_feed=read_bool(data["no_feed"]) if data.get("no_feed") is not None else None,
        official_start=read_str(data["official_start"])
        if data.get("official_start") is not None
        else None,
        revised=read_bool(data["revised"]),
        source=read_str(data["source"]) if data.get("source") is not None else None,
        source_url=read_str(data["source_url"])
        if data.get("source_url") is not None
        else None,
        status=read_str(data["status"]),
        updated_at=read_str(data["updated_at"]),
    )


def decode_HijriYearResponse(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> HijriYearResponse:
    data = read_object(value)
    return HijriYearResponse(
        country=read_str(data["country"]),
        months=[
            decode_HijriOfficialMonth(item0) for item0 in read_list(data["months"])
        ],
        year=read_int(data["year"]),
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_HinduDate(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> HinduDate:
    data = read_object(value)
    return HinduDate(
        adhika=read_bool(data["adhika"]),
        days_in_month=read_int(data["days_in_month"]),
        location=decode_HinduLocation(data["location"]),
        method=read_str(data["method"]),
        month=read_str(data["month"]),
        month_number=read_int(data["month_number"]),
        paksha=read_str(data["paksha"]),
        scheme=read_str(data["scheme"]),
        shaka_samvat=read_int(data["shaka_samvat"]),
        tithi=read_int(data["tithi"]),
        vikram_samvat=read_int(data["vikram_samvat"]),
    )


def decode_HinduLocation(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> HinduLocation:
    data = read_object(value)
    return HinduLocation(
        lat=read_decimal_number(data["lat"]),
        lon=read_decimal_number(data["lon"]),
        timezone=read_str(data["timezone"]),
    )


def decode_HouseholdConsumptionHistory(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> HouseholdConsumptionHistory:
    data = read_object(value)
    return HouseholdConsumptionHistory(
        country=read_str(data["country"]),
        currency=read_str(data["currency"])
        if data.get("currency") is not None
        else None,
        household_scope=read_str(data["household_scope"]),
        next_cursor=read_cursor(data["next_cursor"])
        if data.get("next_cursor") is not None
        else None,
        observations=[
            decode_DepthObservation(item0) for item0 in read_list(data["observations"])
        ],
        price_basis=read_str(data["price_basis"]),
        series_id=read_str(data["series_id"]),
        source=decode_SeriesSource(data["source"]),
        unit=read_str(data["unit"]),
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_HouseholdConsumptionLatest(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> HouseholdConsumptionLatest:
    data = read_object(value)
    return HouseholdConsumptionLatest(
        country=read_str(data["country"]),
        currency=read_str(data["currency"])
        if data.get("currency") is not None
        else None,
        household_scope=read_str(data["household_scope"]),
        period=read_str(data["period"]),
        price_basis=read_str(data["price_basis"]),
        release_status=read_str(data["release_status"])
        if data.get("release_status") is not None
        else None,
        released_on=read_str(data["released_on"])
        if data.get("released_on") is not None
        else None,
        series_id=read_str(data["series_id"]),
        source=decode_SeriesSource(data["source"]),
        status=read_str(data["status"]) if data.get("status") is not None else None,
        unit=read_str(data["unit"]),
        value=read_decimal(data["value"]),
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_HouseholdDefinition(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> HouseholdDefinition:
    data = read_object(value)
    return HouseholdDefinition(
        annualization=read_str(data["annualization"]),
        household_scope=read_str(data["household_scope"]),
        price_basis=read_str(data["price_basis"]),
        reference_period=read_str(data["reference_period"])
        if data.get("reference_period") is not None
        else None,
        seasonal_adjustment=read_str(data["seasonal_adjustment"]),
    )


def decode_HouseholdSeries(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> HouseholdSeries:
    data = read_object(value)
    return HouseholdSeries(
        country=read_str(data["country"]),
        currency=read_str(data["currency"])
        if data.get("currency") is not None
        else None,
        definition=decode_HouseholdDefinition(data["definition"]),
        family=read_str(data["family"]),
        first_period=read_str(data["first_period"])
        if data.get("first_period") is not None
        else None,
        frequency=read_str(data["frequency"]),
        is_default=read_bool(data["is_default"])
        if data.get("is_default") is not None
        else None,
        last_period=read_str(data["last_period"])
        if data.get("last_period") is not None
        else None,
        name=read_str(data["name"]),
        series_id=read_str(data["series_id"]),
        unit=read_str(data["unit"]),
    )


def decode_HsCode(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> HsCode:
    data = read_object(value)
    return HsCode(
        code=read_str(data["code"]),
        label=read_str(data["label"]),
        level=read_int(data["level"]),
        parent=read_str(data["parent"]) if data.get("parent") is not None else None,
    )


def decode_HsCodeDetail(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> HsCodeDetail:
    data = read_object(value)
    return HsCodeDetail(
        children=[decode_HsCode(item0) for item0 in read_list(data["children"])],
        classification=read_str(data["classification"]),
        code=read_str(data["code"]),
        edition=read_str(data["edition"]),
        label=read_str(data["label"]),
        level=read_int(data["level"]),
        parent=read_str(data["parent"]) if data.get("parent") is not None else None,
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_HsCodeList(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> HsCodeList:
    data = read_object(value)
    return HsCodeList(
        classification=read_str(data["classification"]),
        codes=[decode_HsCode(item0) for item0 in read_list(data["codes"])],
        edition=read_str(data["edition"]),
        next_cursor=read_cursor(data["next_cursor"])
        if data.get("next_cursor") is not None
        else None,
        total=read_int(data["total"]),
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_IndexDefinition(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> IndexDefinition:
    data = read_object(value)
    return IndexDefinition(
        base_period=read_str(data["base_period"]),
        base_value=read_decimal(data["base_value"]),
        seasonal_adjustment=read_str(data["seasonal_adjustment"]),
    )


def decode_IndustrialDefinition(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> IndustrialDefinition:
    data = read_object(value)
    return IndustrialDefinition(
        base_period=read_str(data["base_period"]),
        base_value=read_decimal(data["base_value"]),
        classification=read_str(data["classification"]),
        industry_scope=read_str(data["industry_scope"]),
        seasonal_adjustment=read_str(data["seasonal_adjustment"]),
    )


def decode_IndustrialObservation(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> IndustrialObservation:
    data = read_object(value)
    return IndustrialObservation(
        calculated=[read_str(item0) for item0 in read_list(data["calculated"])]
        if data.get("calculated") is not None
        else None,
        month_over_month=read_decimal(data["month_over_month"])
        if data.get("month_over_month") is not None
        else None,
        period=read_str(data["period"]),
        release_status=read_str(data["release_status"])
        if data.get("release_status") is not None
        else None,
        status=read_str(data["status"]) if data.get("status") is not None else None,
        value=read_decimal(data["value"]),
        year_over_year=read_decimal(data["year_over_year"])
        if data.get("year_over_year") is not None
        else None,
    )


def decode_IndustrialProductionHistory(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> IndustrialProductionHistory:
    data = read_object(value)
    return IndustrialProductionHistory(
        base_period=read_str(data["base_period"]),
        base_value=read_decimal(data["base_value"]),
        country=read_str(data["country"]),
        currency=read_str(data["currency"])
        if data.get("currency") is not None
        else None,
        next_cursor=read_cursor(data["next_cursor"])
        if data.get("next_cursor") is not None
        else None,
        observations=[
            decode_IndustrialObservation(item0)
            for item0 in read_list(data["observations"])
        ],
        seasonal_adjustment=read_str(data["seasonal_adjustment"]),
        series_id=read_str(data["series_id"]),
        source=decode_SeriesSource(data["source"]),
        unit=read_str(data["unit"]),
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_IndustrialProductionLatest(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> IndustrialProductionLatest:
    data = read_object(value)
    return IndustrialProductionLatest(
        base_period=read_str(data["base_period"]),
        base_value=read_decimal(data["base_value"]),
        calculated=[read_str(item0) for item0 in read_list(data["calculated"])]
        if data.get("calculated") is not None
        else None,
        country=read_str(data["country"]),
        currency=read_str(data["currency"])
        if data.get("currency") is not None
        else None,
        month_over_month=read_decimal(data["month_over_month"])
        if data.get("month_over_month") is not None
        else None,
        period=read_str(data["period"]),
        release_status=read_str(data["release_status"])
        if data.get("release_status") is not None
        else None,
        seasonal_adjustment=read_str(data["seasonal_adjustment"]),
        series_id=read_str(data["series_id"]),
        source=decode_SeriesSource(data["source"]),
        status=read_str(data["status"]) if data.get("status") is not None else None,
        unit=read_str(data["unit"]),
        value=read_decimal(data["value"]),
        year_over_year=read_decimal(data["year_over_year"])
        if data.get("year_over_year") is not None
        else None,
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_IndustrialSeries(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> IndustrialSeries:
    data = read_object(value)
    return IndustrialSeries(
        country=read_str(data["country"]),
        currency=read_str(data["currency"])
        if data.get("currency") is not None
        else None,
        definition=decode_IndustrialDefinition(data["definition"]),
        family=read_str(data["family"]),
        first_period=read_str(data["first_period"])
        if data.get("first_period") is not None
        else None,
        frequency=read_str(data["frequency"]),
        is_default=read_bool(data["is_default"])
        if data.get("is_default") is not None
        else None,
        last_period=read_str(data["last_period"])
        if data.get("last_period") is not None
        else None,
        name=read_str(data["name"]),
        series_id=read_str(data["series_id"]),
        unit=read_str(data["unit"]),
    )


def decode_Inflation(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> Inflation:
    data = read_object(value)
    return Inflation(
        calculated=[read_str(item0) for item0 in read_list(data["calculated"])]
        if data.get("calculated") is not None
        else None,
        country=read_str(data["country"]),
        month_over_month=read_decimal(data["month_over_month"])
        if data.get("month_over_month") is not None
        else None,
        month_over_month_seasonally_adjusted=read_bool(
            data["month_over_month_seasonally_adjusted"]
        )
        if data.get("month_over_month_seasonally_adjusted") is not None
        else None,
        note=read_str(data["note"]) if data.get("note") is not None else None,
        period=read_str(data["period"]),
        provisional=read_bool(data["provisional"])
        if data.get("provisional") is not None
        else None,
        published_at=read_str(data["published_at"])
        if data.get("published_at") is not None
        else None,
        quarter_over_quarter=read_decimal(data["quarter_over_quarter"])
        if data.get("quarter_over_quarter") is not None
        else None,
        released_on=read_str(data["released_on"]),
        source=decode_SeriesSource(data["source"])
        if data.get("source") is not None
        else None,
        stage=read_str(data["stage"]) if data.get("stage") is not None else None,
        year_over_year=read_decimal(data["year_over_year"])
        if data.get("year_over_year") is not None
        else None,
        year_to_date=read_decimal(data["year_to_date"])
        if data.get("year_to_date") is not None
        else None,
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_InflationCalculator(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> InflationCalculator:
    data = read_object(value)
    return InflationCalculator(
        amount=read_decimal(data["amount"]),
        country=read_str(data["country"]),
        cumulative_inflation_percent=read_decimal(data["cumulative_inflation_percent"]),
        from_=read_str(data["from"]),
        from_index=decode_CalculatorIndex(data["from_index"]),
        result=read_decimal(data["result"]),
        source=decode_CalculatorSource(data["source"])
        if data.get("source") is not None
        else None,
        to=read_str(data["to"]),
        to_index=decode_CalculatorIndex(data["to_index"]),
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_InflationExpectation(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> InflationExpectation:
    data = read_object(value)
    return InflationExpectation(
        country=read_str(data["country"]),
        horizon_years=read_int(data["horizon_years"]),
        kind=read_str(data["kind"]),
        measure=read_str(data["measure"]),
        method=read_str(data["method"]),
        nominal_yield_percent=read_decimal(data["nominal_yield_percent"])
        if data.get("nominal_yield_percent") is not None
        else None,
        period=read_str(data["period"]),
        real_yield_percent=read_decimal(data["real_yield_percent"])
        if data.get("real_yield_percent") is not None
        else None,
        source=read_str(data["source"]),
        value_percent=read_decimal(data["value_percent"]),
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_InflationExpectationHistory(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> InflationExpectationHistory:
    data = read_object(value)
    return InflationExpectationHistory(
        country=read_str(data["country"]),
        horizon_years=read_int(data["horizon_years"]),
        kind=read_str(data["kind"]),
        measure=read_str(data["measure"]),
        method=read_str(data["method"]),
        next_cursor=read_cursor(data["next_cursor"])
        if data.get("next_cursor") is not None
        else None,
        observations=[
            decode_InflationExpectationPoint(item0)
            for item0 in read_list(data["observations"])
        ],
        source=read_str(data["source"]),
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_InflationExpectationPoint(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> InflationExpectationPoint:
    data = read_object(value)
    return InflationExpectationPoint(
        nominal_yield_percent=read_decimal(data["nominal_yield_percent"])
        if data.get("nominal_yield_percent") is not None
        else None,
        period=read_str(data["period"]),
        real_yield_percent=read_decimal(data["real_yield_percent"])
        if data.get("real_yield_percent") is not None
        else None,
        value_percent=read_decimal(data["value_percent"]),
    )


def decode_InflationHistory(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> InflationHistory:
    data = read_object(value)
    return InflationHistory(
        as_of=read_str(data["as_of"]) if data.get("as_of") is not None else None,
        country=read_str(data["country"]),
        frequency=read_str(data["frequency"])
        if data.get("frequency") is not None
        else None,
        month_over_month_seasonally_adjusted=read_bool(
            data["month_over_month_seasonally_adjusted"]
        )
        if data.get("month_over_month_seasonally_adjusted") is not None
        else None,
        next_cursor=read_cursor(data["next_cursor"])
        if data.get("next_cursor") is not None
        else None,
        observations=[
            decode_InflationHistoryObservation(item0)
            for item0 in read_list(data["observations"])
        ],
        source=decode_SeriesSource(data["source"])
        if data.get("source") is not None
        else None,
        start=read_str(data["start"]) if data.get("start") is not None else None,
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_InflationHistoryObservation(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> InflationHistoryObservation:
    data = read_object(value)
    return InflationHistoryObservation(
        calculated=[read_str(item0) for item0 in read_list(data["calculated"])]
        if data.get("calculated") is not None
        else None,
        first_reported_at=read_str(data["first_reported_at"])
        if data.get("first_reported_at") is not None
        else None,
        month_over_month=read_decimal(data["month_over_month"])
        if data.get("month_over_month") is not None
        else None,
        month_over_month_seasonally_adjusted=read_bool(
            data["month_over_month_seasonally_adjusted"]
        )
        if data.get("month_over_month_seasonally_adjusted") is not None
        else None,
        period=read_str(data["period"]),
        provisional=read_bool(data["provisional"])
        if data.get("provisional") is not None
        else None,
        quarter_over_quarter=read_decimal(data["quarter_over_quarter"])
        if data.get("quarter_over_quarter") is not None
        else None,
        source=decode_SeriesSource(data["source"])
        if data.get("source") is not None
        else None,
        stage=read_str(data["stage"]) if data.get("stage") is not None else None,
        year_over_year=read_decimal(data["year_over_year"])
        if data.get("year_over_year") is not None
        else None,
        year_to_date=read_decimal(data["year_to_date"])
        if data.get("year_to_date") is not None
        else None,
    )


def decode_InvestmentHistory(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> InvestmentHistory:
    data = read_object(value)
    return InvestmentHistory(
        country=read_str(data["country"]),
        currency=read_str(data["currency"])
        if data.get("currency") is not None
        else None,
        next_cursor=read_cursor(data["next_cursor"])
        if data.get("next_cursor") is not None
        else None,
        observations=[
            decode_DepthObservation(item0) for item0 in read_list(data["observations"])
        ],
        price_basis=read_str(data["price_basis"]),
        series_id=read_str(data["series_id"]),
        source=decode_SeriesSource(data["source"]),
        unit=read_str(data["unit"]),
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_InvestmentLatest(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> InvestmentLatest:
    data = read_object(value)
    return InvestmentLatest(
        country=read_str(data["country"]),
        currency=read_str(data["currency"])
        if data.get("currency") is not None
        else None,
        period=read_str(data["period"]),
        price_basis=read_str(data["price_basis"]),
        release_status=read_str(data["release_status"])
        if data.get("release_status") is not None
        else None,
        released_on=read_str(data["released_on"])
        if data.get("released_on") is not None
        else None,
        series_id=read_str(data["series_id"]),
        source=decode_SeriesSource(data["source"]),
        status=read_str(data["status"]) if data.get("status") is not None else None,
        unit=read_str(data["unit"]),
        value=read_decimal(data["value"]),
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_InvestmentSeries(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> InvestmentSeries:
    data = read_object(value)
    return InvestmentSeries(
        country=read_str(data["country"]),
        currency=read_str(data["currency"])
        if data.get("currency") is not None
        else None,
        definition=decode_MoneyDefinition(data["definition"]),
        family=read_str(data["family"]),
        first_period=read_str(data["first_period"])
        if data.get("first_period") is not None
        else None,
        frequency=read_str(data["frequency"]),
        is_default=read_bool(data["is_default"])
        if data.get("is_default") is not None
        else None,
        last_period=read_str(data["last_period"])
        if data.get("last_period") is not None
        else None,
        name=read_str(data["name"]),
        series_id=read_str(data["series_id"]),
        unit=read_str(data["unit"]),
    )


def decode_JapaneseDate(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> JapaneseDate:
    data = read_object(value)
    return JapaneseDate(
        day=read_int(data["day"]),
        day_pillar=read_str(data["day_pillar"]),
        days_in_month=read_int(data["days_in_month"]),
        era=decode_JapaneseEra(data["era"]),
        leap_month=read_bool(data["leap_month"]),
        method=read_str(data["method"]),
        month=read_int(data["month"]),
        year=read_int(data["year"]),
        year_pillar=read_str(data["year_pillar"]),
        zodiac=read_str(data["zodiac"]),
    )


def decode_JapaneseEra(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> JapaneseEra:
    data = read_object(value)
    return JapaneseEra(
        key=read_str(data["key"]),
        year=read_int(data["year"]),
    )


def decode_JobVacancies(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> JobVacancies:
    data = read_object(value)
    return JobVacancies(
        calculated=[read_str(item0) for item0 in read_list(data["calculated"])]
        if data.get("calculated") is not None
        else None,
        country=read_str(data["country"]),
        month_over_month=read_decimal(data["month_over_month"])
        if data.get("month_over_month") is not None
        else None,
        new_openings=read_decimal(data["new_openings"])
        if data.get("new_openings") is not None
        else None,
        new_openings_not_seasonally_adjusted=read_decimal(
            data["new_openings_not_seasonally_adjusted"]
        )
        if data.get("new_openings_not_seasonally_adjusted") is not None
        else None,
        openings=read_decimal(data["openings"])
        if data.get("openings") is not None
        else None,
        openings_not_seasonally_adjusted=read_decimal(
            data["openings_not_seasonally_adjusted"]
        )
        if data.get("openings_not_seasonally_adjusted") is not None
        else None,
        openings_per_applicant=read_decimal(data["openings_per_applicant"])
        if data.get("openings_per_applicant") is not None
        else None,
        openings_per_applicant_not_seasonally_adjusted=read_decimal(
            data["openings_per_applicant_not_seasonally_adjusted"]
        )
        if data.get("openings_per_applicant_not_seasonally_adjusted") is not None
        else None,
        openings_rate=read_decimal(data["openings_rate"])
        if data.get("openings_rate") is not None
        else None,
        openings_rate_not_seasonally_adjusted=read_decimal(
            data["openings_rate_not_seasonally_adjusted"]
        )
        if data.get("openings_rate_not_seasonally_adjusted") is not None
        else None,
        period=read_str(data["period"]),
        quarter_over_quarter=read_decimal(data["quarter_over_quarter"])
        if data.get("quarter_over_quarter") is not None
        else None,
        released_on=read_str(data["released_on"])
        if data.get("released_on") is not None
        else None,
        seasonally_adjusted=read_bool(data["seasonally_adjusted"]),
        sector=read_str(data["sector"]),
        source=decode_SeriesSource(data["source"])
        if data.get("source") is not None
        else None,
        year_over_year=read_decimal(data["year_over_year"])
        if data.get("year_over_year") is not None
        else None,
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_JobVacanciesHistory(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> JobVacanciesHistory:
    data = read_object(value)
    return JobVacanciesHistory(
        country=read_str(data["country"]),
        next_cursor=read_cursor(data["next_cursor"])
        if data.get("next_cursor") is not None
        else None,
        observations=[
            decode_JobVacanciesObservation(item0)
            for item0 in read_list(data["observations"])
        ],
        seasonally_adjusted=read_bool(data["seasonally_adjusted"]),
        sector=read_str(data["sector"]),
        source=decode_SeriesSource(data["source"])
        if data.get("source") is not None
        else None,
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_JobVacanciesObservation(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> JobVacanciesObservation:
    data = read_object(value)
    return JobVacanciesObservation(
        calculated=[read_str(item0) for item0 in read_list(data["calculated"])]
        if data.get("calculated") is not None
        else None,
        month_over_month=read_decimal(data["month_over_month"])
        if data.get("month_over_month") is not None
        else None,
        new_openings=read_decimal(data["new_openings"])
        if data.get("new_openings") is not None
        else None,
        new_openings_not_seasonally_adjusted=read_decimal(
            data["new_openings_not_seasonally_adjusted"]
        )
        if data.get("new_openings_not_seasonally_adjusted") is not None
        else None,
        openings=read_decimal(data["openings"])
        if data.get("openings") is not None
        else None,
        openings_not_seasonally_adjusted=read_decimal(
            data["openings_not_seasonally_adjusted"]
        )
        if data.get("openings_not_seasonally_adjusted") is not None
        else None,
        openings_per_applicant=read_decimal(data["openings_per_applicant"])
        if data.get("openings_per_applicant") is not None
        else None,
        openings_per_applicant_not_seasonally_adjusted=read_decimal(
            data["openings_per_applicant_not_seasonally_adjusted"]
        )
        if data.get("openings_per_applicant_not_seasonally_adjusted") is not None
        else None,
        openings_rate=read_decimal(data["openings_rate"])
        if data.get("openings_rate") is not None
        else None,
        openings_rate_not_seasonally_adjusted=read_decimal(
            data["openings_rate_not_seasonally_adjusted"]
        )
        if data.get("openings_rate_not_seasonally_adjusted") is not None
        else None,
        period=read_str(data["period"]),
        quarter_over_quarter=read_decimal(data["quarter_over_quarter"])
        if data.get("quarter_over_quarter") is not None
        else None,
        year_over_year=read_decimal(data["year_over_year"])
        if data.get("year_over_year") is not None
        else None,
    )


def decode_LabourCosts(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> LabourCosts:
    data = read_object(value)
    return LabourCosts(
        country=read_str(data["country"]),
        labour_cost_index=decode_LabourIndex(data["labour_cost_index"])
        if data.get("labour_cost_index") is not None
        else None,
        labour_productivity=decode_LabourIndex(data["labour_productivity"])
        if data.get("labour_productivity") is not None
        else None,
        period=read_str(data["period"]),
        released_on=read_str(data["released_on"])
        if data.get("released_on") is not None
        else None,
        source=decode_SeriesSource(data["source"])
        if data.get("source") is not None
        else None,
        unit_labour_costs=decode_LabourIndex(data["unit_labour_costs"])
        if data.get("unit_labour_costs") is not None
        else None,
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_LabourCostsHistory(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> LabourCostsHistory:
    data = read_object(value)
    return LabourCostsHistory(
        country=read_str(data["country"]),
        next_cursor=read_cursor(data["next_cursor"])
        if data.get("next_cursor") is not None
        else None,
        observations=[
            decode_LabourCostsObservation(item0)
            for item0 in read_list(data["observations"])
        ],
        source=decode_SeriesSource(data["source"])
        if data.get("source") is not None
        else None,
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_LabourCostsObservation(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> LabourCostsObservation:
    data = read_object(value)
    return LabourCostsObservation(
        labour_cost_index=decode_LabourIndex(data["labour_cost_index"])
        if data.get("labour_cost_index") is not None
        else None,
        labour_productivity=decode_LabourIndex(data["labour_productivity"])
        if data.get("labour_productivity") is not None
        else None,
        period=read_str(data["period"]),
        unit_labour_costs=decode_LabourIndex(data["unit_labour_costs"])
        if data.get("unit_labour_costs") is not None
        else None,
    )


def decode_LabourForceParticipation(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> LabourForceParticipation:
    data = read_object(value)
    return LabourForceParticipation(
        country=read_str(data["country"]),
        period=read_str(data["period"]),
        rate=read_decimal(data["rate"]),
        released_on=read_str(data["released_on"]),
        source=decode_SeriesSource(data["source"])
        if data.get("source") is not None
        else None,
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_LabourIndex(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> LabourIndex:
    data = read_object(value)
    return LabourIndex(
        annualized_change=read_decimal(data["annualized_change"])
        if data.get("annualized_change") is not None
        else None,
        calculated=[read_str(item0) for item0 in read_list(data["calculated"])]
        if data.get("calculated") is not None
        else None,
        index_base=read_str(data["index_base"]),
        month_over_month=read_decimal(data["month_over_month"])
        if data.get("month_over_month") is not None
        else None,
        quarter_over_quarter=read_decimal(data["quarter_over_quarter"])
        if data.get("quarter_over_quarter") is not None
        else None,
        seasonally_adjusted=read_bool(data["seasonally_adjusted"]),
        sector=read_str(data["sector"]),
        value=read_decimal(data["value"]),
        year_over_year=read_decimal(data["year_over_year"])
        if data.get("year_over_year") is not None
        else None,
    )


def decode_LendingBorrower(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> LendingBorrower:
    data = read_object(value)
    return LendingBorrower(
        lei=read_str(data["lei"]) if data.get("lei") is not None else None,
        name=read_str(data["name"]),
        value=read_decimal(data["value"]) if data.get("value") is not None else None,
    )


def decode_LineItemsInput(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> LineItemsInput:
    data = read_object(value)
    return LineItemsInput(
        end_date=read_str(data["end_date"])
        if data.get("end_date") is not None
        else None,
        limit=read_int(data["limit"]) if data.get("limit") is not None else None,
        line_items=[read_str(item0) for item0 in read_list(data["line_items"])],
        period=read_str(data["period"]) if data.get("period") is not None else None,
        start_date=read_str(data["start_date"])
        if data.get("start_date") is not None
        else None,
        tickers=[read_str(item0) for item0 in read_list(data["tickers"])],
    )


def decode_LineItemsPage(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> LineItemsPage:
    data = read_object(value)
    return LineItemsPage(
        not_found=[read_str(item0) for item0 in read_list(data["not_found"])]
        if data.get("not_found") is not None
        else None,
        results=[decode_LineItemsResult(item0) for item0 in read_list(data["results"])],
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_LineItemsResult(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> LineItemsResult:
    data = read_object(value)
    return LineItemsResult(
        annual=[decode_FinancialRow(item0) for item0 in read_list(data["annual"])]
        if data.get("annual") is not None
        else None,
        as_of=read_str(data["as_of"]) if data.get("as_of") is not None else None,
        basis=read_str(data["basis"]) if data.get("basis") is not None else None,
        currency=read_str(data["currency"])
        if data.get("currency") is not None
        else None,
        from_fy=read_int(data["from_fy"]) if data.get("from_fy") is not None else None,
        id=read_str(data["id"]),
        quarterly=[decode_FinancialRow(item0) for item0 in read_list(data["quarterly"])]
        if data.get("quarterly") is not None
        else None,
        semiannual=[
            decode_FinancialRow(item0) for item0 in read_list(data["semiannual"])
        ]
        if data.get("semiannual") is not None
        else None,
        ttm=[decode_FinancialRow(item0) for item0 in read_list(data["ttm"])]
        if data.get("ttm") is not None
        else None,
    )


def decode_ListedSecurity(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> ListedSecurity:
    data = read_object(value)
    return ListedSecurity(
        cik=read_str(data["cik"]) if data.get("cik") is not None else None,
        composite_figi=read_str(data["composite_figi"])
        if data.get("composite_figi") is not None
        else None,
        country=read_str(data["country"]) if data.get("country") is not None else None,
        currency=read_str(data["currency"]),
        figi=read_str(data["figi"]) if data.get("figi") is not None else None,
        id=read_str(data["id"]),
        isin=read_str(data["isin"]) if data.get("isin") is not None else None,
        last_listed_on=read_str(data["last_listed_on"])
        if data.get("last_listed_on") is not None
        else None,
        mic=read_str(data["mic"]),
        name=read_str(data["name"]),
        share_class_figi=read_str(data["share_class_figi"])
        if data.get("share_class_figi") is not None
        else None,
        symbol=read_str(data["symbol"]),
        type=read_str(data["type"]),
    )


def decode_LunisolarDate(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> LunisolarDate:
    data = read_object(value)
    return LunisolarDate(
        day=read_int(data["day"]),
        day_pillar=read_str(data["day_pillar"]),
        days_in_month=read_int(data["days_in_month"]),
        leap_month=read_bool(data["leap_month"]),
        method=read_str(data["method"]),
        month=read_int(data["month"]),
        year=read_int(data["year"]),
        year_pillar=read_str(data["year_pillar"]),
        zodiac=read_str(data["zodiac"]),
    )


def decode_MoneyDefinition(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> MoneyDefinition:
    data = read_object(value)
    return MoneyDefinition(
        annualization=read_str(data["annualization"]),
        price_basis=read_str(data["price_basis"]),
        reference_period=read_str(data["reference_period"])
        if data.get("reference_period") is not None
        else None,
        seasonal_adjustment=read_str(data["seasonal_adjustment"]),
    )


def decode_MoneySupplyDefinition(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> MoneySupplyDefinition:
    data = read_object(value)
    return MoneySupplyDefinition(
        aggregate=read_str(data["aggregate"]),
        definition_label=read_str(data["definition_label"]),
        seasonal_adjustment=read_str(data["seasonal_adjustment"]),
    )


def decode_MoneySupplyHistory(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> MoneySupplyHistory:
    data = read_object(value)
    return MoneySupplyHistory(
        aggregate=read_str(data["aggregate"]),
        country=read_str(data["country"]),
        currency=read_str(data["currency"])
        if data.get("currency") is not None
        else None,
        definition_label=read_str(data["definition_label"]),
        next_cursor=read_cursor(data["next_cursor"])
        if data.get("next_cursor") is not None
        else None,
        observations=[
            decode_DepthObservation(item0) for item0 in read_list(data["observations"])
        ],
        seasonal_adjustment=read_str(data["seasonal_adjustment"]),
        series_id=read_str(data["series_id"]),
        source=decode_SeriesSource(data["source"]),
        unit=read_str(data["unit"]),
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_MoneySupplyLatest(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> MoneySupplyLatest:
    data = read_object(value)
    return MoneySupplyLatest(
        aggregate=read_str(data["aggregate"]),
        country=read_str(data["country"]),
        currency=read_str(data["currency"])
        if data.get("currency") is not None
        else None,
        definition_label=read_str(data["definition_label"]),
        period=read_str(data["period"]),
        release_status=read_str(data["release_status"])
        if data.get("release_status") is not None
        else None,
        seasonal_adjustment=read_str(data["seasonal_adjustment"]),
        series_id=read_str(data["series_id"]),
        source=decode_SeriesSource(data["source"]),
        status=read_str(data["status"]) if data.get("status") is not None else None,
        unit=read_str(data["unit"]),
        value=read_decimal(data["value"]),
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_MoneySupplySeries(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> MoneySupplySeries:
    data = read_object(value)
    return MoneySupplySeries(
        country=read_str(data["country"]),
        currency=read_str(data["currency"])
        if data.get("currency") is not None
        else None,
        definition=decode_MoneySupplyDefinition(data["definition"]),
        family=read_str(data["family"]),
        first_period=read_str(data["first_period"])
        if data.get("first_period") is not None
        else None,
        frequency=read_str(data["frequency"]),
        is_default=read_bool(data["is_default"])
        if data.get("is_default") is not None
        else None,
        last_period=read_str(data["last_period"])
        if data.get("last_period") is not None
        else None,
        name=read_str(data["name"]),
        series_id=read_str(data["series_id"]),
        unit=read_str(data["unit"]),
    )


def decode_NoContent(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> NoContent:
    read_object(value)
    return NoContent(
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_PalmoilFfbMarketHistory(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> PalmoilFfbMarketHistory:
    data = read_object(value)
    return PalmoilFfbMarketHistory(
        currency=read_str(data["currency"]),
        next_cursor=read_cursor(data["next_cursor"])
        if data.get("next_cursor") is not None
        else None,
        observations=[
            decode_PalmoilFfbObservation(item0)
            for item0 in read_list(data["observations"])
        ],
        series_id=read_str(data["series_id"]),
        unit=read_str(data["unit"]),
        unit_key=read_str(data["unit_key"]),
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_PalmoilFfbMarketPrice(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> PalmoilFfbMarketPrice:
    data = read_object(value)
    return PalmoilFfbMarketPrice(
        currency=read_str(data["currency"]),
        period_end=read_str(data["period_end"]),
        period_start=read_str(data["period_start"]),
        price=read_decimal(data["price"]),
        revision=read_int(data["revision"]),
        series_id=read_str(data["series_id"]),
        unit=read_str(data["unit"]),
        unit_key=read_str(data["unit_key"]),
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_PalmoilFfbObservation(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> PalmoilFfbObservation:
    data = read_object(value)
    return PalmoilFfbObservation(
        period_end=read_str(data["period_end"]),
        period_start=read_str(data["period_start"]),
        price=read_decimal(data["price"]),
        revision=read_int(data["revision"]),
    )


def decode_PalmoilMarketHistory(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> PalmoilMarketHistory:
    data = read_object(value)
    return PalmoilMarketHistory(
        currency=read_str(data["currency"]),
        next_cursor=read_cursor(data["next_cursor"])
        if data.get("next_cursor") is not None
        else None,
        observations=[
            decode_PalmoilMarketObservation(item0)
            for item0 in read_list(data["observations"])
        ],
        series_id=read_str(data["series_id"]),
        unit=read_str(data["unit"]),
        unit_key=read_str(data["unit_key"]),
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_PalmoilMarketObservation(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> PalmoilMarketObservation:
    data = read_object(value)
    return PalmoilMarketObservation(
        period_end=read_str(data["period_end"]),
        period_start=read_str(data["period_start"]),
        price=read_decimal(data["price"]),
        price_month=read_str(data["price_month"]),
        revision=read_int(data["revision"]),
    )


def decode_PalmoilMarketPrice(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> PalmoilMarketPrice:
    data = read_object(value)
    return PalmoilMarketPrice(
        currency=read_str(data["currency"]),
        period_end=read_str(data["period_end"]),
        period_start=read_str(data["period_start"]),
        price=read_decimal(data["price"]),
        price_month=read_str(data["price_month"]),
        revision=read_int(data["revision"]),
        series_id=read_str(data["series_id"]),
        unit=read_str(data["unit"]),
        unit_key=read_str(data["unit_key"]),
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_PalmoilScalarHistory(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> PalmoilScalarHistory:
    data = read_object(value)
    return PalmoilScalarHistory(
        currency=read_str(data["currency"]),
        next_cursor=read_cursor(data["next_cursor"])
        if data.get("next_cursor") is not None
        else None,
        observations=[
            decode_PalmoilScalarObservation(item0)
            for item0 in read_list(data["observations"])
        ],
        series_id=read_str(data["series_id"]),
        unit=read_str(data["unit"]),
        unit_key=read_str(data["unit_key"]),
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_PalmoilScalarObservation(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> PalmoilScalarObservation:
    data = read_object(value)
    return PalmoilScalarObservation(
        period_end=read_str(data["period_end"]),
        period_start=read_str(data["period_start"]),
        price=read_decimal(data["price"]),
        revision=read_int(data["revision"]),
    )


def decode_PalmoilScalarPrice(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> PalmoilScalarPrice:
    data = read_object(value)
    return PalmoilScalarPrice(
        currency=read_str(data["currency"]),
        period_end=read_str(data["period_end"]),
        period_start=read_str(data["period_start"]),
        price=read_decimal(data["price"]),
        revision=read_int(data["revision"]),
        series_id=read_str(data["series_id"]),
        unit=read_str(data["unit"]),
        unit_key=read_str(data["unit_key"]),
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_PalmoilScalarSeries(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> PalmoilScalarSeries:
    data = read_object(value)
    return PalmoilScalarSeries(
        area=read_str(data["area"]) if data.get("area") is not None else None,
        country=read_str(data["country"]),
        coverage_end=read_str(data["coverage_end"]),
        coverage_start=read_str(data["coverage_start"]),
        currency=read_str(data["currency"]),
        frequency=read_str(data["frequency"]),
        observation_type=read_str(data["observation_type"]),
        period_type=read_str(data["period_type"]),
        price_type=read_str(data["price_type"]),
        product=read_str(data["product"]),
        series_id=read_str(data["series_id"]),
        status=read_str(data["status"]),
        unit=read_str(data["unit"]),
        unit_key=read_str(data["unit_key"]),
    )


def decode_PalmoilScheduleHistory(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> PalmoilScheduleHistory:
    data = read_object(value)
    return PalmoilScheduleHistory(
        currency=read_str(data["currency"]),
        next_cursor=read_cursor(data["next_cursor"])
        if data.get("next_cursor") is not None
        else None,
        observations=[
            decode_PalmoilScheduleObservation(item0)
            for item0 in read_list(data["observations"])
        ],
        series_id=read_str(data["series_id"]),
        unit=read_str(data["unit"]),
        unit_key=read_str(data["unit_key"]),
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_PalmoilScheduleObservation(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> PalmoilScheduleObservation:
    data = read_object(value)
    return PalmoilScheduleObservation(
        period_end=read_str(data["period_end"]),
        period_start=read_str(data["period_start"]),
        prices=[
            decode_CommodityOilPalmFfbAgePrice(item0)
            for item0 in read_list(data["prices"])
        ],
        revision=read_int(data["revision"]),
    )


def decode_PalmoilSchedulePrice(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> PalmoilSchedulePrice:
    data = read_object(value)
    return PalmoilSchedulePrice(
        currency=read_str(data["currency"]),
        period_end=read_str(data["period_end"]),
        period_start=read_str(data["period_start"]),
        prices=[
            decode_CommodityOilPalmFfbAgePrice(item0)
            for item0 in read_list(data["prices"])
        ],
        revision=read_int(data["revision"]),
        series_id=read_str(data["series_id"]),
        unit=read_str(data["unit"]),
        unit_key=read_str(data["unit_key"]),
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_PalmoilScheduleSeries(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> PalmoilScheduleSeries:
    data = read_object(value)
    return PalmoilScheduleSeries(
        area=read_str(data["area"]) if data.get("area") is not None else None,
        country=read_str(data["country"]),
        coverage_end=read_str(data["coverage_end"]),
        coverage_start=read_str(data["coverage_start"]),
        currency=read_str(data["currency"]),
        frequency=read_str(data["frequency"]),
        observation_type=read_str(data["observation_type"]),
        period_type=read_str(data["period_type"]),
        price_type=read_str(data["price_type"]),
        producer_arrangement=read_str(data["producer_arrangement"])
        if data.get("producer_arrangement") is not None
        else None,
        product=read_str(data["product"]),
        series_id=read_str(data["series_id"]),
        status=read_str(data["status"]),
        unit=read_str(data["unit"]),
        unit_key=read_str(data["unit_key"]),
    )


def decode_PalmoilSeriesDiscovery(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> PalmoilSeriesDiscovery:
    data = read_object(value)
    return PalmoilSeriesDiscovery(
        next_cursor=read_cursor(data["next_cursor"])
        if data.get("next_cursor") is not None
        else None,
        series=[decode_PalmoilSeries(item0) for item0 in read_list(data["series"])],
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_Payrolls(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> Payrolls:
    data = read_object(value)
    return Payrolls(
        calculated=[read_str(item0) for item0 in read_list(data["calculated"])]
        if data.get("calculated") is not None
        else None,
        change=read_decimal(data["change"]) if data.get("change") is not None else None,
        value=read_decimal(data["value"]),
    )


def decode_PersianDate(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> PersianDate:
    data = read_object(value)
    return PersianDate(
        day=read_int(data["day"]),
        days_in_month=read_int(data["days_in_month"]),
        method=read_str(data["method"]),
        month=read_int(data["month"]),
        year=read_int(data["year"]),
    )


def decode_PhysicalLatest(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> PhysicalLatest:
    data = read_object(value)
    return PhysicalLatest(
        attribution=read_str(data["attribution"]),
        currency=read_str(data["currency"]),
        period_end=read_str(data["period_end"]),
        period_start=read_str(data["period_start"]),
        price=read_decimal(data["price"]),
        published_on=read_str(data["published_on"])
        if data.get("published_on") is not None
        else None,
        revision=read_int(data["revision"]),
        series_id=read_str(data["series_id"]),
        unit=read_str(data["unit"]),
        unit_key=read_str(data["unit_key"])
        if data.get("unit_key") is not None
        else None,
        unit_quantity=read_decimal(data["unit_quantity"]),
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_PhysicalObservation(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> PhysicalObservation:
    data = read_object(value)
    return PhysicalObservation(
        period_end=read_str(data["period_end"]),
        period_start=read_str(data["period_start"]),
        price=read_decimal(data["price"]),
        published_on=read_str(data["published_on"])
        if data.get("published_on") is not None
        else None,
        revision=read_int(data["revision"]),
    )


def decode_PhysicalObservations(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> PhysicalObservations:
    data = read_object(value)
    return PhysicalObservations(
        attribution=read_str(data["attribution"]),
        currency=read_str(data["currency"]),
        next_cursor=read_cursor(data["next_cursor"])
        if data.get("next_cursor") is not None
        else None,
        observations=[
            decode_PhysicalObservation(item0)
            for item0 in read_list(data["observations"])
        ],
        series_id=read_str(data["series_id"]),
        unit=read_str(data["unit"]),
        unit_key=read_str(data["unit_key"])
        if data.get("unit_key") is not None
        else None,
        unit_quantity=read_decimal(data["unit_quantity"]),
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_PhysicalSeries(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> PhysicalSeries:
    data = read_object(value)
    return PhysicalSeries(
        area=read_str(data["area"]) if data.get("area") is not None else None,
        attribution=read_str(data["attribution"]),
        basis=read_str(data["basis"]) if data.get("basis") is not None else None,
        benchmark=read_str(data["benchmark"])
        if data.get("benchmark") is not None
        else None,
        category=read_str(data["category"]),
        commodity=read_str(data["commodity"]),
        commodity_key=read_str(data["commodity_key"])
        if data.get("commodity_key") is not None
        else None,
        country=read_str(data["country"]),
        coverage_end=read_str(data["coverage_end"]),
        coverage_start=read_str(data["coverage_start"]),
        currency=read_str(data["currency"]),
        description=read_str(data["description"]),
        frequency=read_str(data["frequency"]),
        price_type=read_str(data["price_type"]),
        product=read_str(data["product"]),
        series_id=read_str(data["series_id"]),
        status=read_str(data["status"]),
        tax_included=read_bool(data["tax_included"])
        if data.get("tax_included") is not None
        else None,
        unit=read_str(data["unit"]),
        unit_key=read_str(data["unit_key"])
        if data.get("unit_key") is not None
        else None,
        unit_quantity=read_decimal(data["unit_quantity"]),
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_PhysicalSeriesPage(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> PhysicalSeriesPage:
    data = read_object(value)
    return PhysicalSeriesPage(
        next_cursor=read_cursor(data["next_cursor"])
        if data.get("next_cursor") is not None
        else None,
        series=[decode_PhysicalSeries(item0) for item0 in read_list(data["series"])],
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_PointPolicyRate(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> PointPolicyRate:
    data = read_object(value)
    return PointPolicyRate(
        announced_on=read_str(data["announced_on"])
        if data.get("announced_on") is not None
        else None,
        authority=read_str(data["authority"]),
        country=read_str(data["country"]),
        currency=read_str(data["currency"]),
        effective_on=read_str(data["effective_on"])
        if data.get("effective_on") is not None
        else None,
        instrument=read_str(data["instrument"]),
        observed_on=read_str(data["observed_on"])
        if data.get("observed_on") is not None
        else None,
        qualifier=read_str(data["qualifier"]),
        rate=read_decimal(data["rate"]),
        rate_type=read_str(data["rate_type"]),
        unit=read_str(data["unit"]),
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_PolicyPath(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> PolicyPath:
    data = read_object(value)
    return PolicyPath(
        as_of=read_str(data["as_of"]) if data.get("as_of") is not None else None,
        meetings=[
            decode_PolicyPathMeeting(item0) for item0 in read_list(data["meetings"])
        ],
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_PolicyPathDay(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> PolicyPathDay:
    data = read_object(value)
    return PolicyPathDay(
        date=read_str(data["date"]),
        meetings=[
            decode_PolicyPathOdds(item0) for item0 in read_list(data["meetings"])
        ],
    )


def decode_PolicyPathHistory(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> PolicyPathHistory:
    data = read_object(value)
    return PolicyPathHistory(
        days=[decode_PolicyPathDay(item0) for item0 in read_list(data["days"])],
        meeting_dates=[
            decode_PolicyPathMeetingDate(item0)
            for item0 in read_list(data["meeting_dates"])
        ],
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_PolicyPathMeeting(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> PolicyPathMeeting:
    data = read_object(value)
    return PolicyPathMeeting(
        cumulative_change_bps=read_decimal(data["cumulative_change_bps"]),
        event_id=read_str(data["event_id"]),
        expected_change_bps=read_decimal(data["expected_change_bps"]),
        p_cut=read_str(data["p_cut"]),
        p_hike=read_str(data["p_hike"]),
        p_hold=read_str(data["p_hold"]),
        resolves_at=read_str(data["resolves_at"])
        if data.get("resolves_at") is not None
        else None,
    )


def decode_PolicyPathMeetingDate(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> PolicyPathMeetingDate:
    data = read_object(value)
    return PolicyPathMeetingDate(
        event_id=read_str(data["event_id"]),
        resolves_at=read_str(data["resolves_at"])
        if data.get("resolves_at") is not None
        else None,
    )


def decode_PolicyPathOdds(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> PolicyPathOdds:
    data = read_object(value)
    return PolicyPathOdds(
        cumulative_change_bps=read_decimal(data["cumulative_change_bps"]),
        event_id=read_str(data["event_id"]),
        expected_change_bps=read_decimal(data["expected_change_bps"]),
        p_cut=read_str(data["p_cut"]),
        p_hike=read_str(data["p_hike"]),
        p_hold=read_str(data["p_hold"]),
    )


def decode_PolicyRateHistoryResponse(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> PolicyRateHistoryResponse:
    data = read_object(value)
    return PolicyRateHistoryResponse(
        country=read_str(data["country"]),
        next_cursor=read_cursor(data["next_cursor"])
        if data.get("next_cursor") is not None
        else None,
        observations=[
            decode_PolicyRateObservation(item0)
            for item0 in read_list(data["observations"])
        ],
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_PopulationHistory(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> PopulationHistory:
    data = read_object(value)
    return PopulationHistory(
        as_of=read_str(data["as_of"]) if data.get("as_of") is not None else None,
        country=read_str(data["country"]),
        frequency=read_str(data["frequency"]),
        next_cursor=read_cursor(data["next_cursor"])
        if data.get("next_cursor") is not None
        else None,
        observations=[
            decode_PopulationHistoryObservation(item0)
            for item0 in read_list(data["observations"])
        ],
        source=decode_SeriesSource(data["source"])
        if data.get("source") is not None
        else None,
        start=read_str(data["start"]) if data.get("start") is not None else None,
        unit=read_str(data["unit"]),
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_PopulationHistoryObservation(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> PopulationHistoryObservation:
    data = read_object(value)
    return PopulationHistoryObservation(
        first_reported_at=read_str(data["first_reported_at"])
        if data.get("first_reported_at") is not None
        else None,
        period=read_str(data["period"]),
        value=read_decimal(data["value"]),
    )


def decode_PositionsHistory(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> PositionsHistory:
    data = read_object(value)
    return PositionsHistory(
        commodity=read_str(data["commodity"])
        if data.get("commodity") is not None
        else None,
        contract_units=read_str(data["contract_units"])
        if data.get("contract_units") is not None
        else None,
        currency=read_str(data["currency"])
        if data.get("currency") is not None
        else None,
        group=read_str(data["group"]) if data.get("group") is not None else None,
        market=read_str(data["market"]),
        name=read_str(data["name"]),
        next_cursor=read_cursor(data["next_cursor"])
        if data.get("next_cursor") is not None
        else None,
        report=read_str(data["report"]),
        source=read_str(data["source"]) if data.get("source") is not None else None,
        weeks=[decode_PositionsWeek(item0) for item0 in read_list(data["weeks"])],
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_PositionsMarket(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> PositionsMarket:
    data = read_object(value)
    return PositionsMarket(
        commodity=read_str(data["commodity"])
        if data.get("commodity") is not None
        else None,
        contract_units=read_str(data["contract_units"])
        if data.get("contract_units") is not None
        else None,
        currency=read_str(data["currency"])
        if data.get("currency") is not None
        else None,
        group=read_str(data["group"]) if data.get("group") is not None else None,
        market=read_str(data["market"]),
        name=read_str(data["name"]),
        report_date=read_str(data["report_date"]),
        reports=[
            decode_PositionsReportWeek(item0) for item0 in read_list(data["reports"])
        ],
        source=read_str(data["source"]) if data.get("source") is not None else None,
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_PositionsMarketEntry(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> PositionsMarketEntry:
    data = read_object(value)
    return PositionsMarketEntry(
        commodity=read_str(data["commodity"])
        if data.get("commodity") is not None
        else None,
        contract_units=read_str(data["contract_units"])
        if data.get("contract_units") is not None
        else None,
        currency=read_str(data["currency"])
        if data.get("currency") is not None
        else None,
        group=read_str(data["group"]) if data.get("group") is not None else None,
        market=read_str(data["market"]),
        name=read_str(data["name"]),
        report_date=read_str(data["report_date"]),
        reports=[read_str(item0) for item0 in read_list(data["reports"])],
    )


def decode_PositionsMarkets(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> PositionsMarkets:
    data = read_object(value)
    return PositionsMarkets(
        markets=[
            decode_PositionsMarketEntry(item0) for item0 in read_list(data["markets"])
        ],
        source=read_str(data["source"]) if data.get("source") is not None else None,
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_PositionsReportWeek(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> PositionsReportWeek:
    data = read_object(value)
    return PositionsReportWeek(
        open_interest=read_int(data["open_interest"]),
        open_interest_change=read_int(data["open_interest_change"])
        if data.get("open_interest_change") is not None
        else None,
        report=read_str(data["report"]),
        report_date=read_str(data["report_date"]),
        traders=[decode_TraderPositions(item0) for item0 in read_list(data["traders"])],
    )


def decode_PositionsWeek(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> PositionsWeek:
    data = read_object(value)
    return PositionsWeek(
        open_interest=read_int(data["open_interest"]),
        open_interest_change=read_int(data["open_interest_change"])
        if data.get("open_interest_change") is not None
        else None,
        report_date=read_str(data["report_date"]),
        traders=[decode_TraderPositions(item0) for item0 in read_list(data["traders"])],
    )


def decode_PredictionAccuracy(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> PredictionAccuracy:
    data = read_object(value)
    return PredictionAccuracy(
        events_settled=read_int(data["events_settled"]),
        leads=[
            decode_PredictionAccuracyLead(item0) for item0 in read_list(data["leads"])
        ],
        measure=read_str(data["measure"]) if data.get("measure") is not None else None,
        shape=read_str(data["shape"]),
        topic_id=read_str(data["topic_id"]),
        unit=read_str(data["unit"]) if data.get("unit") is not None else None,
        unit_key=read_str(data["unit_key"])
        if data.get("unit_key") is not None
        else None,
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_PredictionAccuracyLead(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> PredictionAccuracyLead:
    data = read_object(value)
    return PredictionAccuracyLead(
        events=read_int(data["events"]),
        favourite_won_rate=read_decimal(data["favourite_won_rate"])
        if data.get("favourite_won_rate") is not None
        else None,
        lead=read_str(data["lead"]),
        mean_abs_error=read_decimal(data["mean_abs_error"])
        if data.get("mean_abs_error") is not None
        else None,
        median_abs_error=read_decimal(data["median_abs_error"])
        if data.get("median_abs_error") is not None
        else None,
        reason=read_str(data["reason"]) if data.get("reason") is not None else None,
    )


def decode_PredictionAccuracyList(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> PredictionAccuracyList:
    data = read_object(value)
    return PredictionAccuracyList(
        topics=[
            decode_PredictionAccuracy(item0) for item0 in read_list(data["topics"])
        ],
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_PredictionBar(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> PredictionBar:
    data = read_object(value)
    return PredictionBar(
        close=read_str(data["close"]),
        high=read_str(data["high"]) if data.get("high") is not None else None,
        low=read_str(data["low"]) if data.get("low") is not None else None,
        open=read_str(data["open"]) if data.get("open") is not None else None,
        timestamp=read_str(data["timestamp"]),
    )


def decode_PredictionEventSummary(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> PredictionEventSummary:
    data = read_object(value)
    return PredictionEventSummary(
        benchmark=read_str(data["benchmark"])
        if data.get("benchmark") is not None
        else None,
        closes_at=read_str(data["closes_at"])
        if data.get("closes_at") is not None
        else None,
        commodity_key=read_str(data["commodity_key"])
        if data.get("commodity_key") is not None
        else None,
        event_id=read_str(data["event_id"]),
        question=read_str(data["question"]),
        release_id=read_str(data["release_id"])
        if data.get("release_id") is not None
        else None,
        resolves_at=read_str(data["resolves_at"])
        if data.get("resolves_at") is not None
        else None,
        result=decode_PredictionResultSummary(data["result"])
        if data.get("result") is not None
        else None,
        shape=read_str(data["shape"]),
        status=read_str(data["status"]),
        topic_id=read_str(data["topic_id"]),
    )


def decode_PredictionEventsPage(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> PredictionEventsPage:
    data = read_object(value)
    return PredictionEventsPage(
        events=[
            decode_PredictionEventSummary(item0) for item0 in read_list(data["events"])
        ],
        next_cursor=read_cursor(data["next_cursor"])
        if data.get("next_cursor") is not None
        else None,
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_PredictionHistory(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> PredictionHistory:
    data = read_object(value)
    return PredictionHistory(
        backfill_venue=read_str(data["backfill_venue"])
        if data.get("backfill_venue") is not None
        else None,
        end=read_str(data["end"]) if data.get("end") is not None else None,
        next_cursor=read_cursor(data["next_cursor"])
        if data.get("next_cursor") is not None
        else None,
        series=[decode_PredictionSeries(item0) for item0 in read_list(data["series"])],
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_PredictionResult(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> PredictionResult:
    data = read_object(value)
    return PredictionResult(
        amended_at=read_str(data["amended_at"])
        if data.get("amended_at") is not None
        else None,
        final=read_bool(data["final"]),
        settled_at=read_str(data["settled_at"])
        if data.get("settled_at") is not None
        else None,
        venues=[
            decode_PredictionResultVenue(item0) for item0 in read_list(data["venues"])
        ],
    )


def decode_PredictionResultMarket(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> PredictionResultMarket:
    data = read_object(value)
    return PredictionResultMarket(
        market_id=read_str(data["market_id"]),
        outcome=read_str(data["outcome"]),
        value=read_decimal(data["value"]) if data.get("value") is not None else None,
    )


def decode_PredictionResultSummary(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> PredictionResultSummary:
    data = read_object(value)
    return PredictionResultSummary(
        amended_at=read_str(data["amended_at"])
        if data.get("amended_at") is not None
        else None,
        final=read_bool(data["final"]),
        settled_at=read_str(data["settled_at"])
        if data.get("settled_at") is not None
        else None,
    )


def decode_PredictionResultVenue(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> PredictionResultVenue:
    data = read_object(value)
    return PredictionResultVenue(
        amended_at=read_str(data["amended_at"])
        if data.get("amended_at") is not None
        else None,
        final=read_bool(data["final"]) if data.get("final") is not None else None,
        markets=[
            decode_PredictionResultMarket(item0) for item0 in read_list(data["markets"])
        ],
        settled_at=read_str(data["settled_at"])
        if data.get("settled_at") is not None
        else None,
        unavailable=read_bool(data["unavailable"])
        if data.get("unavailable") is not None
        else None,
        venue=read_str(data["venue"]),
    )


def decode_PredictionSeries(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> PredictionSeries:
    data = read_object(value)
    return PredictionSeries(
        active_from=read_str(data["active_from"]),
        active_to=read_str(data["active_to"])
        if data.get("active_to") is not None
        else None,
        bars=[decode_PredictionBar(item0) for item0 in read_list(data["bars"])],
        key=read_str(data["key"]),
    )


def decode_PredictionTopic(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> PredictionTopic:
    data = read_object(value)
    return PredictionTopic(
        benchmark=read_str(data["benchmark"])
        if data.get("benchmark") is not None
        else None,
        calendar=decode_TopicCalendar(data["calendar"])
        if data.get("calendar") is not None
        else None,
        commodity_key=read_str(data["commodity_key"])
        if data.get("commodity_key") is not None
        else None,
        ended=read_str(data["ended"]) if data.get("ended") is not None else None,
        group=read_str(data["group"]),
        next_event_id=read_str(data["next_event_id"])
        if data.get("next_event_id") is not None
        else None,
        price_currency=read_str(data["price_currency"])
        if data.get("price_currency") is not None
        else None,
        resolution_kind=read_str(data["resolution_kind"]),
        shape=read_str(data["shape"]),
        title=read_str(data["title"]),
        topic_id=read_str(data["topic_id"]),
        unit=read_str(data["unit"]) if data.get("unit") is not None else None,
        unit_key=read_str(data["unit_key"])
        if data.get("unit_key") is not None
        else None,
        venues=[read_str(item0) for item0 in read_list(data["venues"])],
    )


def decode_PredictionTopicDetail(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> PredictionTopicDetail:
    data = read_object(value)
    return PredictionTopicDetail(
        benchmark=read_str(data["benchmark"])
        if data.get("benchmark") is not None
        else None,
        calendar=decode_TopicCalendar(data["calendar"])
        if data.get("calendar") is not None
        else None,
        commodity_key=read_str(data["commodity_key"])
        if data.get("commodity_key") is not None
        else None,
        ended=read_str(data["ended"]) if data.get("ended") is not None else None,
        events=[
            decode_PredictionTopicEvent(item0) for item0 in read_list(data["events"])
        ],
        group=read_str(data["group"]),
        price_currency=read_str(data["price_currency"])
        if data.get("price_currency") is not None
        else None,
        resolution_kind=read_str(data["resolution_kind"]),
        shape=read_str(data["shape"]),
        title=read_str(data["title"]),
        topic_id=read_str(data["topic_id"]),
        unit=read_str(data["unit"]) if data.get("unit") is not None else None,
        unit_key=read_str(data["unit_key"])
        if data.get("unit_key") is not None
        else None,
        venues=[read_str(item0) for item0 in read_list(data["venues"])],
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_PredictionTopicEvent(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> PredictionTopicEvent:
    data = read_object(value)
    return PredictionTopicEvent(
        closes_at=read_str(data["closes_at"])
        if data.get("closes_at") is not None
        else None,
        event_id=read_str(data["event_id"]),
        question=read_str(data["question"]),
        release_id=read_str(data["release_id"])
        if data.get("release_id") is not None
        else None,
        resolves_at=read_str(data["resolves_at"])
        if data.get("resolves_at") is not None
        else None,
        result=decode_PredictionResultSummary(data["result"])
        if data.get("result") is not None
        else None,
        status=read_str(data["status"]),
    )


def decode_PredictionTopics(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> PredictionTopics:
    data = read_object(value)
    return PredictionTopics(
        topics=[decode_PredictionTopic(item0) for item0 in read_list(data["topics"])],
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_PredictionVenue(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> PredictionVenue:
    data = read_object(value)
    return PredictionVenue(
        excluded_reason=read_str(data["excluded_reason"])
        if data.get("excluded_reason") is not None
        else None,
        match=decode_VenueMatch(data["match"])
        if data.get("match") is not None
        else None,
        open_interest_usd=read_decimal(data["open_interest_usd"])
        if data.get("open_interest_usd") is not None
        else None,
        rules_text=read_str(data["rules_text"])
        if data.get("rules_text") is not None
        else None,
        rules_url=read_str(data["rules_url"])
        if data.get("rules_url") is not None
        else None,
        settlement=read_str(data["settlement"])
        if data.get("settlement") is not None
        else None,
        settlement_source=read_str(data["settlement_source"])
        if data.get("settlement_source") is not None
        else None,
        url=read_str(data["url"]),
        venue=read_str(data["venue"]),
        volume_24h_usd=read_decimal(data["volume_24h_usd"])
        if data.get("volume_24h_usd") is not None
        else None,
        weight=read_str(data["weight"]) if data.get("weight") is not None else None,
    )


def decode_PredictionWebhookEvent(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> PredictionWebhookEvent:
    data = read_object(value)
    return PredictionWebhookEvent(
        closes_at=read_str(data["closes_at"])
        if data.get("closes_at") is not None
        else None,
        prediction_event_id=read_str(data["prediction_event_id"]),
        release_id=read_str(data["release_id"])
        if data.get("release_id") is not None
        else None,
        resolves_at=read_str(data["resolves_at"])
        if data.get("resolves_at") is not None
        else None,
        settlements=[
            decode_PredictionWebhookSettlement(item0)
            for item0 in read_list(data["settlements"])
        ],
        shape=read_str(data["shape"]),
        status=read_str(data["status"]),
        topic_id=read_str(data["topic_id"]),
    )


def decode_PredictionWebhookSettlement(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> PredictionWebhookSettlement:
    data = read_object(value)
    return PredictionWebhookSettlement(
        status=read_str(data["status"]),
        venue=read_str(data["venue"]),
    )


def decode_Problem(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> Problem:
    data = read_object(value)
    return Problem(
        code=read_str(data["code"]),
        detail=read_str(data["detail"]),
        request_id=read_str(data["request_id"]),
        status=read_int(data["status"]),
        title=read_str(data["title"]),
        type=read_str(data["type"]),
    )


def decode_ProducerPricesDefinition(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> ProducerPricesDefinition:
    data = read_object(value)
    return ProducerPricesDefinition(
        base_period=read_str(data["base_period"]),
        base_value=read_decimal(data["base_value"]),
        market=read_str(data["market"]),
        producer_scope=read_str(data["producer_scope"]),
        seasonal_adjustment=read_str(data["seasonal_adjustment"]),
    )


def decode_ProducerPricesHistory(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> ProducerPricesHistory:
    data = read_object(value)
    return ProducerPricesHistory(
        base_period=read_str(data["base_period"]),
        base_value=read_decimal(data["base_value"]),
        country=read_str(data["country"]),
        currency=read_str(data["currency"])
        if data.get("currency") is not None
        else None,
        market=read_str(data["market"]),
        next_cursor=read_cursor(data["next_cursor"])
        if data.get("next_cursor") is not None
        else None,
        observations=[
            decode_IndustrialObservation(item0)
            for item0 in read_list(data["observations"])
        ],
        producer_scope=read_str(data["producer_scope"]),
        seasonal_adjustment=read_str(data["seasonal_adjustment"]),
        series_id=read_str(data["series_id"]),
        source=decode_SeriesSource(data["source"]),
        unit=read_str(data["unit"]),
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_ProducerPricesLatest(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> ProducerPricesLatest:
    data = read_object(value)
    return ProducerPricesLatest(
        base_period=read_str(data["base_period"]),
        base_value=read_decimal(data["base_value"]),
        calculated=[read_str(item0) for item0 in read_list(data["calculated"])]
        if data.get("calculated") is not None
        else None,
        country=read_str(data["country"]),
        currency=read_str(data["currency"])
        if data.get("currency") is not None
        else None,
        market=read_str(data["market"]),
        month_over_month=read_decimal(data["month_over_month"])
        if data.get("month_over_month") is not None
        else None,
        period=read_str(data["period"]),
        producer_scope=read_str(data["producer_scope"]),
        release_status=read_str(data["release_status"])
        if data.get("release_status") is not None
        else None,
        seasonal_adjustment=read_str(data["seasonal_adjustment"]),
        series_id=read_str(data["series_id"]),
        source=decode_SeriesSource(data["source"]),
        status=read_str(data["status"]) if data.get("status") is not None else None,
        unit=read_str(data["unit"]),
        value=read_decimal(data["value"]),
        year_over_year=read_decimal(data["year_over_year"])
        if data.get("year_over_year") is not None
        else None,
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_ProducerSeries(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> ProducerSeries:
    data = read_object(value)
    return ProducerSeries(
        country=read_str(data["country"]),
        currency=read_str(data["currency"])
        if data.get("currency") is not None
        else None,
        definition=decode_ProducerPricesDefinition(data["definition"]),
        family=read_str(data["family"]),
        first_period=read_str(data["first_period"])
        if data.get("first_period") is not None
        else None,
        frequency=read_str(data["frequency"]),
        is_default=read_bool(data["is_default"])
        if data.get("is_default") is not None
        else None,
        last_period=read_str(data["last_period"])
        if data.get("last_period") is not None
        else None,
        name=read_str(data["name"]),
        series_id=read_str(data["series_id"]),
        unit=read_str(data["unit"]),
    )


def decode_ProfileCurrency(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> ProfileCurrency:
    data = read_object(value)
    return ProfileCurrency(
        code=read_str(data["code"]),
        decimals=read_int(data["decimals"]),
        name=read_str(data["name"]),
        symbol=read_str(data["symbol"]),
    )


def decode_ProfileFigure(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> ProfileFigure:
    data = read_object(value)
    return ProfileFigure(
        date=read_str(data["date"]),
        lower_bound=read_decimal(data["lower_bound"])
        if data.get("lower_bound") is not None
        else None,
        note=read_str(data["note"]) if data.get("note") is not None else None,
        source=decode_ProfileSource(data["source"])
        if data.get("source") is not None
        else None,
        unit=read_str(data["unit"]),
        upper_bound=read_decimal(data["upper_bound"])
        if data.get("upper_bound") is not None
        else None,
        value=read_str(data["value"]) if data.get("value") is not None else None,
    )


def decode_ProfileSource(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> ProfileSource:
    data = read_object(value)
    return ProfileSource(
        distributor=read_str(data["distributor"])
        if data.get("distributor") is not None
        else None,
        publisher=read_str(data["publisher"]),
    )


def decode_PropertyDefinition(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> PropertyDefinition:
    data = read_object(value)
    return PropertyDefinition(
        base_period=read_str(data["base_period"])
        if data.get("base_period") is not None
        else None,
        base_value=read_decimal(data["base_value"])
        if data.get("base_value") is not None
        else None,
        derivation=read_str(data["derivation"])
        if data.get("derivation") is not None
        else None,
        dwelling_scope=read_str(data["dwelling_scope"]),
        geographic_scope=read_str(data["geographic_scope"]),
        measure=read_str(data["measure"]),
        price_basis=read_str(data["price_basis"]),
        property_type=read_str(data["property_type"]),
        seasonal_adjustment=read_str(data["seasonal_adjustment"]),
    )


def decode_PropertyPricesHistory(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> PropertyPricesHistory:
    data = read_object(value)
    return PropertyPricesHistory(
        base_period=read_str(data["base_period"])
        if data.get("base_period") is not None
        else None,
        base_value=read_decimal(data["base_value"])
        if data.get("base_value") is not None
        else None,
        calculated=read_bool(data["calculated"])
        if data.get("calculated") is not None
        else None,
        country=read_str(data["country"]),
        currency=read_str(data["currency"])
        if data.get("currency") is not None
        else None,
        dwelling_scope=read_str(data["dwelling_scope"]),
        geographic_scope=read_str(data["geographic_scope"]),
        measure=read_str(data["measure"]),
        next_cursor=read_cursor(data["next_cursor"])
        if data.get("next_cursor") is not None
        else None,
        observations=[
            decode_SignedDepthObservation(item0)
            for item0 in read_list(data["observations"])
        ],
        price_basis=read_str(data["price_basis"]),
        property_type=read_str(data["property_type"]),
        seasonal_adjustment=read_str(data["seasonal_adjustment"]),
        series_id=read_str(data["series_id"]),
        source=decode_SeriesSource(data["source"]),
        unit=read_str(data["unit"]),
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_PropertyPricesLatest(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> PropertyPricesLatest:
    data = read_object(value)
    return PropertyPricesLatest(
        base_period=read_str(data["base_period"])
        if data.get("base_period") is not None
        else None,
        base_value=read_decimal(data["base_value"])
        if data.get("base_value") is not None
        else None,
        calculated=read_bool(data["calculated"])
        if data.get("calculated") is not None
        else None,
        country=read_str(data["country"]),
        currency=read_str(data["currency"])
        if data.get("currency") is not None
        else None,
        dwelling_scope=read_str(data["dwelling_scope"]),
        geographic_scope=read_str(data["geographic_scope"]),
        measure=read_str(data["measure"]),
        period=read_str(data["period"]),
        price_basis=read_str(data["price_basis"]),
        property_type=read_str(data["property_type"]),
        release_status=read_str(data["release_status"])
        if data.get("release_status") is not None
        else None,
        seasonal_adjustment=read_str(data["seasonal_adjustment"]),
        series_id=read_str(data["series_id"]),
        source=decode_SeriesSource(data["source"]),
        status=read_str(data["status"]) if data.get("status") is not None else None,
        unit=read_str(data["unit"]),
        value=read_decimal(data["value"]),
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_PropertyPricesSeries(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> PropertyPricesSeries:
    data = read_object(value)
    return PropertyPricesSeries(
        country=read_str(data["country"]),
        currency=read_str(data["currency"])
        if data.get("currency") is not None
        else None,
        definition=decode_PropertyDefinition(data["definition"]),
        family=read_str(data["family"]),
        first_period=read_str(data["first_period"])
        if data.get("first_period") is not None
        else None,
        frequency=read_str(data["frequency"]),
        is_default=read_bool(data["is_default"])
        if data.get("is_default") is not None
        else None,
        last_period=read_str(data["last_period"])
        if data.get("last_period") is not None
        else None,
        name=read_str(data["name"]),
        series_id=read_str(data["series_id"]),
        unit=read_str(data["unit"]),
    )


def decode_Quote(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> Quote:
    data = read_object(value)
    return Quote(
        market_ids=[read_str(item0) for item0 in read_list(data["market_ids"])],
        probability=read_str(data["probability"]),
        venue=read_str(data["venue"]),
    )


def decode_RangePolicyRate(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> RangePolicyRate:
    data = read_object(value)
    return RangePolicyRate(
        announced_on=read_str(data["announced_on"])
        if data.get("announced_on") is not None
        else None,
        authority=read_str(data["authority"]),
        country=read_str(data["country"]),
        currency=read_str(data["currency"]),
        effective_on=read_str(data["effective_on"])
        if data.get("effective_on") is not None
        else None,
        instrument=read_str(data["instrument"]),
        lower_bound=read_decimal(data["lower_bound"]),
        observed_on=read_str(data["observed_on"])
        if data.get("observed_on") is not None
        else None,
        rate_type=read_str(data["rate_type"]),
        unit=read_str(data["unit"]),
        upper_bound=read_decimal(data["upper_bound"]),
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_RateCoverage(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> RateCoverage:
    data = read_object(value)
    return RateCoverage(
        follows_country=read_str(data["follows_country"])
        if data.get("follows_country") is not None
        else None,
        last_checked=read_str(data["last_checked"])
        if data.get("last_checked") is not None
        else None,
        reason=read_str(data["reason"]) if data.get("reason") is not None else None,
        since=read_str(data["since"]) if data.get("since") is not None else None,
        status=read_str(data["status"]),
    )


def decode_RateDecision(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> RateDecision:
    data = read_object(value)
    return RateDecision(
        action=read_str(data["action"]) if data.get("action") is not None else None,
        announced_on=read_str(data["announced_on"])
        if data.get("announced_on") is not None
        else None,
        any_rate_moved=read_bool(data["any_rate_moved"])
        if data.get("any_rate_moved") is not None
        else None,
        authority=read_str(data["authority"]),
        authority_id=read_str(data["authority_id"]),
        country=read_str(data["country"]),
        currency=read_str(data["currency"])
        if data.get("currency") is not None
        else None,
        date_basis=read_str(data["date_basis"]),
        decided_on=read_str(data["decided_on"]),
        decision_basis=read_str(data["decision_basis"])
        if data.get("decision_basis") is not None
        else None,
        decision_id=read_str(data["decision_id"]),
        effective_on=read_str(data["effective_on"])
        if data.get("effective_on") is not None
        else None,
        evidence_kind=read_str(data["evidence_kind"]),
        from_union=decode_DecisionFromUnion(data["from_union"])
        if data.get("from_union") is not None
        else None,
        quotes=[decode_DecisionQuote(item0) for item0 in read_list(data["quotes"])],
        rates=[decode_DecisionRate(item0) for item0 in read_list(data["rates"])],
        served_state=read_str(data["served_state"]),
        source_published_on=read_str(data["source_published_on"])
        if data.get("source_published_on") is not None
        else None,
        source_publisher=read_str(data["source_publisher"])
        if data.get("source_publisher") is not None
        else None,
        source_tier=read_str(data["source_tier"]),
        unchanged_since=read_str(data["unchanged_since"])
        if data.get("unchanged_since") is not None
        else None,
        votes_status=read_str(data["votes_status"]),
    )


def decode_RateDecisions(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> RateDecisions:
    data = read_object(value)
    return RateDecisions(
        country=read_str(data["country"]),
        coverage=decode_RateCoverage(data["coverage"]),
        decisions=[
            decode_RateDecision(item0) for item0 in read_list(data["decisions"])
        ],
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_RateHistory(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> RateHistory:
    data = read_object(value)
    return RateHistory(
        as_of=read_str(data["as_of"]) if data.get("as_of") is not None else None,
        country=read_str(data["country"]),
        frequency=read_str(data["frequency"])
        if data.get("frequency") is not None
        else None,
        next_cursor=read_cursor(data["next_cursor"])
        if data.get("next_cursor") is not None
        else None,
        observations=[
            decode_RateHistoryObservation(item0)
            for item0 in read_list(data["observations"])
        ],
        source=decode_SeriesSource(data["source"])
        if data.get("source") is not None
        else None,
        start=read_str(data["start"]) if data.get("start") is not None else None,
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_RateHistoryObservation(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> RateHistoryObservation:
    data = read_object(value)
    return RateHistoryObservation(
        first_reported_at=read_str(data["first_reported_at"])
        if data.get("first_reported_at") is not None
        else None,
        period=read_str(data["period"]),
        rate=read_decimal(data["rate"]),
    )


def decode_RateRisk(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> RateRisk:
    data = read_object(value)
    return RateRisk(
        currency=read_str(data["currency"]),
        dv01=decode_Tenors(data["dv01"]) if data.get("dv01") is not None else None,
        dv100=decode_Tenors(data["dv100"]) if data.get("dv100") is not None else None,
    )


def decode_RealGdpDefinition(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> RealGdpDefinition:
    data = read_object(value)
    return RealGdpDefinition(
        annualization=read_str(data["annualization"]),
        price_basis=read_str(data["price_basis"]),
        reference_period=read_str(data["reference_period"])
        if data.get("reference_period") is not None
        else None,
        seasonal_adjustment=read_str(data["seasonal_adjustment"]),
    )


def decode_RealGdpHistory(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> RealGdpHistory:
    data = read_object(value)
    return RealGdpHistory(
        country=read_str(data["country"]),
        currency=read_str(data["currency"])
        if data.get("currency") is not None
        else None,
        next_cursor=read_cursor(data["next_cursor"])
        if data.get("next_cursor") is not None
        else None,
        observations=[
            decode_DepthObservation(item0) for item0 in read_list(data["observations"])
        ],
        series_id=read_str(data["series_id"]),
        source=decode_SeriesSource(data["source"]),
        unit=read_str(data["unit"]),
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_RealGdpLatest(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> RealGdpLatest:
    data = read_object(value)
    return RealGdpLatest(
        country=read_str(data["country"]),
        currency=read_str(data["currency"])
        if data.get("currency") is not None
        else None,
        period=read_str(data["period"]),
        release_status=read_str(data["release_status"])
        if data.get("release_status") is not None
        else None,
        released_on=read_str(data["released_on"])
        if data.get("released_on") is not None
        else None,
        series_id=read_str(data["series_id"]),
        source=decode_SeriesSource(data["source"]),
        status=read_str(data["status"]) if data.get("status") is not None else None,
        unit=read_str(data["unit"]),
        value=read_decimal(data["value"]),
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_RealGdpSeries(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> RealGdpSeries:
    data = read_object(value)
    return RealGdpSeries(
        country=read_str(data["country"]),
        currency=read_str(data["currency"])
        if data.get("currency") is not None
        else None,
        definition=decode_RealGdpDefinition(data["definition"]),
        family=read_str(data["family"]),
        first_period=read_str(data["first_period"])
        if data.get("first_period") is not None
        else None,
        frequency=read_str(data["frequency"]),
        is_default=read_bool(data["is_default"])
        if data.get("is_default") is not None
        else None,
        last_period=read_str(data["last_period"])
        if data.get("last_period") is not None
        else None,
        name=read_str(data["name"]),
        series_id=read_str(data["series_id"]),
        unit=read_str(data["unit"]),
    )


def decode_ReferenceRate(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> ReferenceRate:
    data = read_object(value)
    return ReferenceRate(
        date=read_str(data["date"]),
        name=read_str(data["name"]),
        published_at=read_str(data["published_at"])
        if data.get("published_at") is not None
        else None,
        rate=read_str(data["rate"]),
        rate_percent=read_decimal(data["rate_percent"]),
        source=read_str(data["source"]),
        tenor=read_str(data["tenor"]),
        volume_bn=read_decimal(data["volume_bn"])
        if data.get("volume_bn") is not None
        else None,
    )


def decode_ReferenceRates(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> ReferenceRates:
    data = read_object(value)
    return ReferenceRates(
        country=read_str(data["country"]),
        rates=[decode_ReferenceRate(item0) for item0 in read_list(data["rates"])],
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_RegionalCpi(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> RegionalCpi:
    data = read_object(value)
    return RegionalCpi(
        classification=read_str(data["classification"])
        if data.get("classification") is not None
        else None,
        country=read_str(data["country"]),
        index_base=read_str(data["index_base"]),
        period=read_str(data["period"]),
        region=read_str(data["region"]),
        region_name=read_str(data["region_name"]),
        released_on=read_str(data["released_on"]),
        source=decode_SeriesSource(data["source"])
        if data.get("source") is not None
        else None,
        value=read_decimal(data["value"]),
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_RegionalGdp(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> RegionalGdp:
    data = read_object(value)
    return RegionalGdp(
        annualized=read_bool(data["annualized"])
        if data.get("annualized") is not None
        else None,
        base_period=read_str(data["base_period"])
        if data.get("base_period") is not None
        else None,
        country=read_str(data["country"]),
        currency=read_str(data["currency"]),
        not_seasonally_adjusted=read_bool(data["not_seasonally_adjusted"])
        if data.get("not_seasonally_adjusted") is not None
        else None,
        period=read_str(data["period"]),
        region=read_str(data["region"]),
        region_name=read_str(data["region_name"]),
        released_on=read_str(data["released_on"]),
        source=decode_SeriesSource(data["source"])
        if data.get("source") is not None
        else None,
        value=read_decimal(data["value"]),
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_Registration(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> Registration:
    data = read_object(value)
    return Registration(
        cik=read_str(data["cik"]) if data.get("cik") is not None else None,
        class_=read_str(data["class"]),
        company_id=read_str(data["company_id"])
        if data.get("company_id") is not None
        else None,
        currency=read_str(data["currency"])
        if data.get("currency") is not None
        else None,
        exchange=read_str(data["exchange"])
        if data.get("exchange") is not None
        else None,
        file_number=read_str(data["file_number"])
        if data.get("file_number") is not None
        else None,
        filed=read_str(data["filed"]),
        filing_id=read_str(data["filing_id"]),
        financials=decode_RegistrationFinancials(data["financials"])
        if data.get("financials") is not None
        else None,
        form=read_str(data["form"]),
        law_firms=[read_str(item0) for item0 in read_list(data["law_firms"])]
        if data.get("law_firms") is not None
        else None,
        management=[
            decode_RegistrationPerson(item0) for item0 in read_list(data["management"])
        ]
        if data.get("management") is not None
        else None,
        name=read_str(data["name"]) if data.get("name") is not None else None,
        offered_as=read_str(data["offered_as"])
        if data.get("offered_as") is not None
        else None,
        offering=decode_RegistrationOffering(data["offering"])
        if data.get("offering") is not None
        else None,
        offering_amount=read_decimal(data["offering_amount"])
        if data.get("offering_amount") is not None
        else None,
        price_high=read_decimal(data["price_high"])
        if data.get("price_high") is not None
        else None,
        price_low=read_decimal(data["price_low"])
        if data.get("price_low") is not None
        else None,
        price_per_share=read_decimal(data["price_per_share"])
        if data.get("price_per_share") is not None
        else None,
        proceeds_before_expenses=read_decimal(data["proceeds_before_expenses"])
        if data.get("proceeds_before_expenses") is not None
        else None,
        proceeds_per_share=read_decimal(data["proceeds_per_share"])
        if data.get("proceeds_per_share") is not None
        else None,
        shares_offered=read_decimal(data["shares_offered"])
        if data.get("shares_offered") is not None
        else None,
        ticker=read_str(data["ticker"]) if data.get("ticker") is not None else None,
        underwriters=[read_str(item0) for item0 in read_list(data["underwriters"])]
        if data.get("underwriters") is not None
        else None,
        underwriting_discount=read_decimal(data["underwriting_discount"])
        if data.get("underwriting_discount") is not None
        else None,
        underwriting_discount_per_share=read_decimal(
            data["underwriting_discount_per_share"]
        )
        if data.get("underwriting_discount_per_share") is not None
        else None,
    )


def decode_RegistrationFinancials(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> RegistrationFinancials:
    data = read_object(value)
    return RegistrationFinancials(
        cash=read_decimal(data["cash"]) if data.get("cash") is not None else None,
        currency=read_str(data["currency"])
        if data.get("currency") is not None
        else None,
        fiscal_year_end=read_str(data["fiscal_year_end"]),
        net_income=read_decimal(data["net_income"])
        if data.get("net_income") is not None
        else None,
        revenue=read_decimal(data["revenue"])
        if data.get("revenue") is not None
        else None,
        total_assets=read_decimal(data["total_assets"])
        if data.get("total_assets") is not None
        else None,
        total_equity=read_decimal(data["total_equity"])
        if data.get("total_equity") is not None
        else None,
        total_liabilities=read_decimal(data["total_liabilities"])
        if data.get("total_liabilities") is not None
        else None,
    )


def decode_RegistrationOffering(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> RegistrationOffering:
    data = read_object(value)
    return RegistrationOffering(
        exchange=read_str(data["exchange"])
        if data.get("exchange") is not None
        else None,
        filed_date=read_str(data["filed_date"])
        if data.get("filed_date") is not None
        else None,
        first_trade_date=read_str(data["first_trade_date"])
        if data.get("first_trade_date") is not None
        else None,
        offer_price=read_decimal(data["offer_price"])
        if data.get("offer_price") is not None
        else None,
        offered_as=read_str(data["offered_as"])
        if data.get("offered_as") is not None
        else None,
        priced_date=read_str(data["priced_date"])
        if data.get("priced_date") is not None
        else None,
        shares_offered=read_decimal(data["shares_offered"])
        if data.get("shares_offered") is not None
        else None,
        status=read_str(data["status"]),
        withdrawn_date=read_str(data["withdrawn_date"])
        if data.get("withdrawn_date") is not None
        else None,
    )


def decode_RegistrationPerson(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> RegistrationPerson:
    data = read_object(value)
    return RegistrationPerson(
        age=read_int(data["age"]) if data.get("age") is not None else None,
        name=read_str(data["name"]),
        title=read_str(data["title"]),
    )


def decode_RegistrationsPage(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> RegistrationsPage:
    data = read_object(value)
    return RegistrationsPage(
        end=read_str(data["end"]),
        next_cursor=read_cursor(data["next_cursor"])
        if data.get("next_cursor") is not None
        else None,
        registrations=[
            decode_Registration(item0) for item0 in read_list(data["registrations"])
        ],
        start=read_str(data["start"]),
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_RegistryCoverage(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> RegistryCoverage:
    data = read_object(value)
    return RegistryCoverage(
        companies=read_int(data["companies"]),
        registry=read_str(data["registry"]),
    )


def decode_ReleaseEventPayload(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> ReleaseEventPayload:
    data = read_object(value)
    return ReleaseEventPayload(
        indicators=[
            decode_EconomicReleaseIndicator(item0)
            for item0 in read_list(data["indicators"])
        ]
        if data.get("indicators") is not None
        else None,
        officially_published_at=read_str(data["officially_published_at"])
        if data.get("officially_published_at") is not None
        else None,
        reference_period=read_str(data["reference_period"])
        if data.get("reference_period") is not None
        else None,
        schedule=decode_EconomicReleaseSchedule(data["schedule"]),
        status=read_str(data["status"]),
        title=read_str(data["title"]),
        variant=read_str(data["variant"]) if data.get("variant") is not None else None,
    )


def decode_ResourceHistory(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> ResourceHistory:
    data = read_object(value)
    return ResourceHistory(
        as_of=read_str(data["as_of"]) if data.get("as_of") is not None else None,
        country=read_str(data["country"]),
        currency=read_str(data["currency"])
        if data.get("currency") is not None
        else None,
        next_cursor=read_cursor(data["next_cursor"])
        if data.get("next_cursor") is not None
        else None,
        observations=[
            decode_ResourceObservation(item0)
            for item0 in read_list(data["observations"])
        ],
        series_id=read_str(data["series_id"]),
        source=decode_SeriesSource(data["source"])
        if data.get("source") is not None
        else None,
        unit=read_str(data["unit"]),
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_ResourceObservation(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> ResourceObservation:
    data = read_object(value)
    return ResourceObservation(
        first_reported_at=read_str(data["first_reported_at"])
        if data.get("first_reported_at") is not None
        else None,
        period=read_str(data["period"]),
        released_on=read_str(data["released_on"])
        if data.get("released_on") is not None
        else None,
        status=read_str(data["status"]) if data.get("status") is not None else None,
        value=read_decimal(data["value"]),
    )


def decode_RestatedFigure(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> RestatedFigure:
    data = read_object(value)
    return RestatedFigure(
        filing_id=read_str(data["filing_id"]),
        value=read_decimal(data["value"]),
    )


def decode_RestatedSegmentValue(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> RestatedSegmentValue:
    data = read_object(value)
    return RestatedSegmentValue(
        filing_id=read_str(data["filing_id"]),
        percent_of_total=read_decimal(data["percent_of_total"])
        if data.get("percent_of_total") is not None
        else None,
        value=read_decimal(data["value"]),
    )


def decode_RetailDefinition(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> RetailDefinition:
    data = read_object(value)
    return RetailDefinition(
        annualization=read_str(data["annualization"])
        if data.get("annualization") is not None
        else None,
        base_period=read_str(data["base_period"])
        if data.get("base_period") is not None
        else None,
        base_value=read_decimal(data["base_value"])
        if data.get("base_value") is not None
        else None,
        price_basis=read_str(data["price_basis"])
        if data.get("price_basis") is not None
        else None,
        reference_period=read_str(data["reference_period"])
        if data.get("reference_period") is not None
        else None,
        retail_scope=read_str(data["retail_scope"]),
        sales_basis=read_str(data["sales_basis"]),
        seasonal_adjustment=read_str(data["seasonal_adjustment"]),
    )


def decode_RetailObservation(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> RetailObservation:
    data = read_object(value)
    return RetailObservation(
        calculated=[read_str(item0) for item0 in read_list(data["calculated"])]
        if data.get("calculated") is not None
        else None,
        month_over_month=read_decimal(data["month_over_month"])
        if data.get("month_over_month") is not None
        else None,
        period=read_str(data["period"]),
        release_status=read_str(data["release_status"])
        if data.get("release_status") is not None
        else None,
        status=read_str(data["status"]) if data.get("status") is not None else None,
        value=read_decimal(data["value"]),
        year_over_year=read_decimal(data["year_over_year"])
        if data.get("year_over_year") is not None
        else None,
    )


def decode_RetailSalesHistory(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> RetailSalesHistory:
    data = read_object(value)
    return RetailSalesHistory(
        base_period=read_str(data["base_period"]),
        base_value=read_decimal(data["base_value"]),
        country=read_str(data["country"]),
        currency=read_str(data["currency"])
        if data.get("currency") is not None
        else None,
        next_cursor=read_cursor(data["next_cursor"])
        if data.get("next_cursor") is not None
        else None,
        observations=[
            decode_RetailObservation(item0) for item0 in read_list(data["observations"])
        ],
        retail_scope=read_str(data["retail_scope"]),
        sales_basis=read_str(data["sales_basis"]),
        seasonal_adjustment=read_str(data["seasonal_adjustment"]),
        series_id=read_str(data["series_id"]),
        source=decode_SeriesSource(data["source"]),
        unit=read_str(data["unit"]),
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_RetailSalesLatest(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> RetailSalesLatest:
    data = read_object(value)
    return RetailSalesLatest(
        base_period=read_str(data["base_period"]),
        base_value=read_decimal(data["base_value"]),
        calculated=[read_str(item0) for item0 in read_list(data["calculated"])]
        if data.get("calculated") is not None
        else None,
        country=read_str(data["country"]),
        currency=read_str(data["currency"])
        if data.get("currency") is not None
        else None,
        month_over_month=read_decimal(data["month_over_month"])
        if data.get("month_over_month") is not None
        else None,
        period=read_str(data["period"]),
        release_status=read_str(data["release_status"])
        if data.get("release_status") is not None
        else None,
        retail_scope=read_str(data["retail_scope"]),
        sales_basis=read_str(data["sales_basis"]),
        seasonal_adjustment=read_str(data["seasonal_adjustment"]),
        series_id=read_str(data["series_id"]),
        source=decode_SeriesSource(data["source"]),
        status=read_str(data["status"]) if data.get("status") is not None else None,
        unit=read_str(data["unit"]),
        value=read_decimal(data["value"]),
        year_over_year=read_decimal(data["year_over_year"])
        if data.get("year_over_year") is not None
        else None,
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_RetailSeries(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> RetailSeries:
    data = read_object(value)
    return RetailSeries(
        country=read_str(data["country"]),
        currency=read_str(data["currency"])
        if data.get("currency") is not None
        else None,
        definition=decode_RetailDefinition(data["definition"]),
        family=read_str(data["family"]),
        first_period=read_str(data["first_period"])
        if data.get("first_period") is not None
        else None,
        frequency=read_str(data["frequency"]),
        is_default=read_bool(data["is_default"])
        if data.get("is_default") is not None
        else None,
        last_period=read_str(data["last_period"])
        if data.get("last_period") is not None
        else None,
        name=read_str(data["name"]),
        series_id=read_str(data["series_id"]),
        unit=read_str(data["unit"]),
    )


def decode_SanctionsAlgorithm(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> SanctionsAlgorithm:
    data = read_object(value)
    return SanctionsAlgorithm(
        description=read_str(data["description"]),
        docs=decode_SanctionsAlgorithmDocs(data["docs"]),
        features={
            key0: decode_SanctionsAlgorithmFeature(item0)
            for key0, item0 in read_object(data["features"]).items()
        },
        name=read_str(data["name"]),
    )


def decode_SanctionsAlgorithmDocs(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> SanctionsAlgorithmDocs:
    data = read_object(value)
    return SanctionsAlgorithmDocs(
        config=read_json_value(data["config"]),
        description=read_str(data["description"]),
        features={
            key0: decode_SanctionsAlgorithmFeature(item0)
            for key0, item0 in read_object(data["features"]).items()
        },
        name=read_str(data["name"]),
    )


def decode_SanctionsAlgorithmFeature(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> SanctionsAlgorithmFeature:
    data = read_object(value)
    return SanctionsAlgorithmFeature(
        coefficient=read_decimal_number(data["coefficient"]),
        description=read_str(data["description"]),
        url=read_str(data["url"]),
    )


def decode_SanctionsAlgorithms(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> SanctionsAlgorithms:
    data = read_object(value)
    return SanctionsAlgorithms(
        algorithms=[
            decode_SanctionsAlgorithm(item0) for item0 in read_list(data["algorithms"])
        ],
        best=read_str(data["best"]),
        default=read_str(data["default"]),
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_SanctionsCatalog(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> SanctionsCatalog:
    data = read_object(value)
    return SanctionsCatalog(
        current=[read_str(item0) for item0 in read_list(data["current"])],
        datasets=[
            decode_SanctionsDatasetInfo(item0) for item0 in read_list(data["datasets"])
        ],
        index_stale=read_bool(data["index_stale"]),
        outdated=[read_str(item0) for item0 in read_list(data["outdated"])],
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_SanctionsCoverage(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> SanctionsCoverage:
    data = read_object(value)
    return SanctionsCoverage(
        countries=[read_str(item0) for item0 in read_list(data["countries"])],
        end=read_str(data["end"]) if data.get("end") is not None else None,
        frequency=read_str(data["frequency"]),
        schedule=read_str(data["schedule"])
        if data.get("schedule") is not None
        else None,
        start=read_str(data["start"]) if data.get("start") is not None else None,
    )


def decode_SanctionsDatasetInfo(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> SanctionsDatasetInfo:
    data = read_object(value)
    return SanctionsDatasetInfo(
        category=read_str(data["category"])
        if data.get("category") is not None
        else None,
        children=[read_str(item0) for item0 in read_list(data["children"])],
        coverage=decode_SanctionsCoverage(data["coverage"]),
        delta_url=read_str(data["delta_url"])
        if data.get("delta_url") is not None
        else None,
        deprecated=read_bool(data["deprecated"]),
        deprecation=read_str(data["deprecation"])
        if data.get("deprecation") is not None
        else None,
        description=read_str(data["description"]),
        entities_url=read_str(data["entities_url"])
        if data.get("entities_url") is not None
        else None,
        entity_count=read_int(data["entity_count"]),
        index_current=read_bool(data["index_current"]),
        index_version=read_str(data["index_version"])
        if data.get("index_version") is not None
        else None,
        last_export=read_str(data["last_export"])
        if data.get("last_export") is not None
        else None,
        license=read_str(data["license"]) if data.get("license") is not None else None,
        load=read_bool(data["load"]),
        name=read_str(data["name"]),
        namespace=read_bool(data["namespace"]),
        publisher=decode_SanctionsPublisher(data["publisher"])
        if data.get("publisher") is not None
        else None,
        resources=[read_str(item0) for item0 in read_list(data["resources"])],
        summary=read_str(data["summary"]),
        tags=[read_str(item0) for item0 in read_list(data["tags"])],
        thing_count=read_int(data["thing_count"]),
        title=read_str(data["title"]),
        updated_at=read_str(data["updated_at"])
        if data.get("updated_at") is not None
        else None,
        url=read_str(data["url"]) if data.get("url") is not None else None,
        version=read_str(data["version"]) if data.get("version") is not None else None,
    )


def decode_SanctionsEchoQuery(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> SanctionsEchoQuery:
    data = read_object(value)
    return SanctionsEchoQuery(
        id=read_str(data["id"]) if data.get("id") is not None else None,
        properties={
            key0: [read_str(item1) for item1 in read_list(item0)]
            for key0, item0 in read_object(data["properties"]).items()
        },
        schema=read_str(data["schema"]),
    )


def decode_SanctionsEntity(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> SanctionsEntity:
    data = read_object(value)
    return SanctionsEntity(
        caption=read_str(data["caption"]),
        datasets=[read_str(item0) for item0 in read_list(data["datasets"])],
        first_seen=read_str(data["first_seen"]),
        id=read_str(data["id"]),
        last_change=read_str(data["last_change"]),
        last_seen=read_str(data["last_seen"]),
        properties=read_json_value(data["properties"]),
        referents=[read_str(item0) for item0 in read_list(data["referents"])],
        schema=read_str(data["schema"]),
        target=read_bool(data["target"]),
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_SanctionsFacet(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> SanctionsFacet:
    data = read_object(value)
    return SanctionsFacet(
        label=read_str(data["label"]),
        values=[
            decode_SanctionsFacetValue(item0) for item0 in read_list(data["values"])
        ],
    )


def decode_SanctionsFacetValue(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> SanctionsFacetValue:
    data = read_object(value)
    return SanctionsFacetValue(
        count=read_int(data["count"]),
        label=read_str(data["label"]),
        name=read_str(data["name"]),
    )


def decode_SanctionsFeature(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> SanctionsFeature:
    data = read_object(value)
    return SanctionsFeature(
        candidate=read_str(data["candidate"])
        if data.get("candidate") is not None
        else None,
        detail=read_str(data["detail"]),
        query=read_str(data["query"]) if data.get("query") is not None else None,
        score=read_decimal_number(data["score"]),
    )


def decode_SanctionsMatchBody(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> SanctionsMatchBody:
    data = read_object(value)
    return SanctionsMatchBody(
        queries=read_json_value(data["queries"]),
        weights=read_json_value(data["weights"])
        if data.get("weights") is not None
        else None,
    )


def decode_SanctionsMatchResponse(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> SanctionsMatchResponse:
    data = read_object(value)
    return SanctionsMatchResponse(
        limit=read_int(data["limit"]),
        responses={
            key0: decode_SanctionsQueryResults(item0)
            for key0, item0 in read_object(data["responses"]).items()
        },
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_SanctionsPublisher(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> SanctionsPublisher:
    data = read_object(value)
    return SanctionsPublisher(
        acronym=read_str(data["acronym"]),
        country=read_str(data["country"]),
        country_label=read_str(data["country_label"]),
        description=read_str(data["description"]),
        logo_url=read_str(data["logo_url"]),
        name=read_str(data["name"]),
        name_en=read_str(data["name_en"]),
        official=read_bool(data["official"]),
        url=read_str(data["url"]),
    )


def decode_SanctionsQueryResults(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> SanctionsQueryResults:
    data = read_object(value)
    return SanctionsQueryResults(
        query=decode_SanctionsEchoQuery(data["query"]),
        results=[
            decode_SanctionsScoredEntity(item0) for item0 in read_list(data["results"])
        ],
        status=read_int(data["status"]),
        total=decode_SanctionsTotal(data["total"]),
    )


def decode_SanctionsScoredEntity(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> SanctionsScoredEntity:
    data = read_object(value)
    return SanctionsScoredEntity(
        caption=read_str(data["caption"]),
        datasets=[read_str(item0) for item0 in read_list(data["datasets"])],
        explanations={
            key0: decode_SanctionsFeature(item0)
            for key0, item0 in read_object(data["explanations"]).items()
        },
        features={
            key0: read_decimal_number(item0)
            for key0, item0 in read_object(data["features"]).items()
        },
        first_seen=read_str(data["first_seen"]),
        id=read_str(data["id"]),
        last_change=read_str(data["last_change"]),
        last_seen=read_str(data["last_seen"]),
        match=read_bool(data["match"]),
        properties=read_json_value(data["properties"]),
        referents=[read_str(item0) for item0 in read_list(data["referents"])],
        schema=read_str(data["schema"]),
        score=read_decimal_number(data["score"]),
        target=read_bool(data["target"]),
    )


def decode_SanctionsSearchResponse(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> SanctionsSearchResponse:
    data = read_object(value)
    return SanctionsSearchResponse(
        facets={
            key0: decode_SanctionsFacet(item0)
            for key0, item0 in read_object(data["facets"]).items()
        },
        limit=read_int(data["limit"]),
        offset=read_int(data["offset"]),
        results=[decode_SanctionsEntity(item0) for item0 in read_list(data["results"])],
        total=decode_SanctionsTotal(data["total"]),
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_SanctionsTotal(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> SanctionsTotal:
    data = read_object(value)
    return SanctionsTotal(
        relation=read_str(data["relation"]),
        value=read_int(data["value"]),
    )


def decode_ScalarEvent(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> ScalarEvent:
    data = read_object(value)
    return ScalarEvent(
        above=[read_str(item0) for item0 in read_list(data["above"])],
        as_of=read_str(data["as_of"]) if data.get("as_of") is not None else None,
        benchmark=read_str(data["benchmark"])
        if data.get("benchmark") is not None
        else None,
        closes_at=read_str(data["closes_at"])
        if data.get("closes_at") is not None
        else None,
        commodity_key=read_str(data["commodity_key"])
        if data.get("commodity_key") is not None
        else None,
        event_id=read_str(data["event_id"]),
        median=read_decimal(data["median"]) if data.get("median") is not None else None,
        outcomes=[decode_ScalarOutcome(item0) for item0 in read_list(data["outcomes"])],
        p10=read_decimal(data["p10"]) if data.get("p10") is not None else None,
        p90=read_decimal(data["p90"]) if data.get("p90") is not None else None,
        price_currency=read_str(data["price_currency"])
        if data.get("price_currency") is not None
        else None,
        question=read_str(data["question"]),
        release_id=read_str(data["release_id"])
        if data.get("release_id") is not None
        else None,
        resolution=read_str(data["resolution"]),
        resolves_at=read_str(data["resolves_at"])
        if data.get("resolves_at") is not None
        else None,
        resolves_with=read_str(data["resolves_with"])
        if data.get("resolves_with") is not None
        else None,
        result=decode_PredictionResult(data["result"])
        if data.get("result") is not None
        else None,
        stale=read_bool(data["stale"]) if data.get("stale") is not None else None,
        status=read_str(data["status"]),
        topic_id=read_str(data["topic_id"]),
        unit=read_str(data["unit"]) if data.get("unit") is not None else None,
        unit_key=read_str(data["unit_key"])
        if data.get("unit_key") is not None
        else None,
        venues=[decode_PredictionVenue(item0) for item0 in read_list(data["venues"])],
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_ScalarOutcome(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> ScalarOutcome:
    data = read_object(value)
    return ScalarOutcome(
        key=read_str(data["key"]),
        label=read_str(data["label"]),
        lower=read_decimal(data["lower"]) if data.get("lower") is not None else None,
        probability=read_str(data["probability"])
        if data.get("probability") is not None
        else None,
        quotes=[decode_Quote(item0) for item0 in read_list(data["quotes"])],
        upper=read_decimal(data["upper"]) if data.get("upper") is not None else None,
    )


def decode_ScreenBasisInfo(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> ScreenBasisInfo:
    data = read_object(value)
    return ScreenBasisInfo(
        basis=read_str(data["basis"]),
        description=read_str(data["description"]),
    )


def decode_ScreenCount(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> ScreenCount:
    data = read_object(value)
    return ScreenCount(
        companies=read_int(data["companies"]),
        value=read_str(data["value"]),
    )


def decode_ScreenFilterField(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> ScreenFilterField:
    data = read_object(value)
    return ScreenFilterField(
        description=read_str(data["description"]),
        field=read_str(data["field"]),
        operators=[read_str(item0) for item0 in read_list(data["operators"])],
        type=read_str(data["type"]),
        unit=read_str(data["unit"]) if data.get("unit") is not None else None,
    )


def decode_ScreenFilters(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> ScreenFilters:
    data = read_object(value)
    return ScreenFilters(
        bases=[decode_ScreenBasisInfo(item0) for item0 in read_list(data["bases"])],
        built_at=read_str(data["built_at"])
        if data.get("built_at") is not None
        else None,
        currencies=[
            decode_ScreenCount(item0) for item0 in read_list(data["currencies"])
        ],
        fields=[decode_ScreenFilterField(item0) for item0 in read_list(data["fields"])],
        max_filters=read_int(data["max_filters"])
        if data.get("max_filters") is not None
        else None,
        max_limit=read_int(data["max_limit"])
        if data.get("max_limit") is not None
        else None,
        registries=[
            decode_ScreenCount(item0) for item0 in read_list(data["registries"])
        ],
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_ScreenInput(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> ScreenInput:
    data = read_object(value)
    return ScreenInput(
        as_of=read_str(data["as_of"]) if data.get("as_of") is not None else None,
        basis=read_str(data["basis"]) if data.get("basis") is not None else None,
        currency=read_str(data["currency"])
        if data.get("currency") is not None
        else None,
        cursor=read_str(data["cursor"]) if data.get("cursor") is not None else None,
        fields=[read_str(item0) for item0 in read_list(data["fields"])]
        if data.get("fields") is not None
        else None,
        filters=read_json_value(data["filters"])
        if data.get("filters") is not None
        else None,
        lang=read_str(data["lang"]) if data.get("lang") is not None else None,
        limit=read_int(data["limit"]) if data.get("limit") is not None else None,
        order=read_str(data["order"]) if data.get("order") is not None else None,
        order_by=read_str(data["order_by"])
        if data.get("order_by") is not None
        else None,
    )


def decode_ScreenPage(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> ScreenPage:
    data = read_object(value)
    return ScreenPage(
        companies=[decode_ScreenRow(item0) for item0 in read_list(data["companies"])],
        next_cursor=read_cursor(data["next_cursor"])
        if data.get("next_cursor") is not None
        else None,
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_ScreenRow(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> ScreenRow:
    data = read_object(value)
    return ScreenRow(
        country=read_str(data["country"]) if data.get("country") is not None else None,
        currency=read_str(data["currency"])
        if data.get("currency") is not None
        else None,
        filed_on=read_str(data["filed_on"])
        if data.get("filed_on") is not None
        else None,
        fiscal_year=read_int(data["fiscal_year"])
        if data.get("fiscal_year") is not None
        else None,
        id=read_str(data["id"]),
        isic=read_str(data["isic"]) if data.get("isic") is not None else None,
        name=read_str(data["name"]),
        period_end=read_str(data["period_end"])
        if data.get("period_end") is not None
        else None,
        registry=read_str(data["registry"]),
        ticker=read_str(data["ticker"]) if data.get("ticker") is not None else None,
    )


def decode_SecuritiesLending(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> SecuritiesLending:
    data = read_object(value)
    return SecuritiesLending(
        cash_collateral=read_bool(data["cash_collateral"])
        if data.get("cash_collateral") is not None
        else None,
        cash_collateral_value=read_decimal(data["cash_collateral_value"])
        if data.get("cash_collateral_value") is not None
        else None,
        loan_value=read_decimal(data["loan_value"])
        if data.get("loan_value") is not None
        else None,
        non_cash_collateral=read_bool(data["non_cash_collateral"])
        if data.get("non_cash_collateral") is not None
        else None,
        on_loan=read_bool(data["on_loan"]) if data.get("on_loan") is not None else None,
    )


def decode_SecurityListing(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> SecurityListing:
    data = read_object(value)
    return SecurityListing(
        code=read_str(data["code"]),
        from_=read_str(data["from"]) if data.get("from") is not None else None,
        mic=read_str(data["mic"]),
        to=read_str(data["to"]) if data.get("to") is not None else None,
    )


def decode_SegmentValue(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> SegmentValue:
    data = read_object(value)
    return SegmentValue(
        axis=read_str(data["axis"]),
        concept=read_str(data["concept"]),
        currency=read_str(data["currency"]),
        end=read_str(data["end"]),
        filing_id=read_str(data["filing_id"])
        if data.get("filing_id") is not None
        else None,
        label=read_str(data["label"]) if data.get("label") is not None else None,
        measure=read_str(data["measure"]),
        member=read_str(data["member"]),
        percent_of_total=read_decimal(data["percent_of_total"])
        if data.get("percent_of_total") is not None
        else None,
        restated=decode_RestatedSegmentValue(data["restated"])
        if data.get("restated") is not None
        else None,
        restated_only=read_bool(data["restated_only"])
        if data.get("restated_only") is not None
        else None,
        start=read_str(data["start"]) if data.get("start") is not None else None,
        value=read_decimal(data["value"]) if data.get("value") is not None else None,
    )


def decode_SeriesPage(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> SeriesPage:
    data = read_object(value)
    return SeriesPage(
        next_cursor=read_cursor(data["next_cursor"])
        if data.get("next_cursor") is not None
        else None,
        series=[decode_SeriesPageItem(item0) for item0 in read_list(data["series"])],
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_SeriesSource(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> SeriesSource:
    data = read_object(value)
    return SeriesSource(
        distributor=read_str(data["distributor"])
        if data.get("distributor") is not None
        else None,
        publisher=read_str(data["publisher"]),
    )


def decode_SignedDepthObservation(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> SignedDepthObservation:
    data = read_object(value)
    return SignedDepthObservation(
        period=read_str(data["period"]),
        release_status=read_str(data["release_status"])
        if data.get("release_status") is not None
        else None,
        status=read_str(data["status"]) if data.get("status") is not None else None,
        value=read_decimal(data["value"]),
    )


def decode_SolarDate(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> SolarDate:
    data = read_object(value)
    return SolarDate(
        day=read_int(data["day"]),
        days_in_month=read_int(data["days_in_month"]),
        era=read_str(data["era"]),
        method=read_str(data["method"]),
        month=read_int(data["month"]),
        year=read_int(data["year"]),
    )


def decode_SplitsCalendar(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> SplitsCalendar:
    data = read_object(value)
    return SplitsCalendar(
        days_not_loaded=[
            read_str(item0) for item0 in read_list(data["days_not_loaded"])
        ]
        if data.get("days_not_loaded") is not None
        else None,
        entries=[
            decode_SplitsCalendarEntry(item0) for item0 in read_list(data["entries"])
        ],
        next_cursor=read_cursor(data["next_cursor"])
        if data.get("next_cursor") is not None
        else None,
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_SplitsCalendarEntry(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> SplitsCalendarEntry:
    data = read_object(value)
    return SplitsCalendarEntry(
        date=read_str(data["date"]),
        factor=read_decimal(data["factor"]) if data.get("factor") is not None else None,
        id=read_str(data["id"]),
        name=read_str(data["name"]),
        ratio=read_str(data["ratio"]),
        symbol=read_str(data["symbol"]),
    )


def decode_TaxRate(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> TaxRate:
    data = read_object(value)
    return TaxRate(
        basis=read_str(data["basis"]),
        rate_percent=read_decimal(data["rate_percent"]),
        source=read_str(data["source"]),
        year=read_int(data["year"]),
    )


def decode_TaxRates(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> TaxRates:
    data = read_object(value)
    return TaxRates(
        corporate_income_tax=decode_TaxRate(data["corporate_income_tax"])
        if data.get("corporate_income_tax") is not None
        else None,
        country=read_str(data["country"]),
        source=read_str(data["source"]),
        top_personal_income_tax=decode_TaxRate(data["top_personal_income_tax"])
        if data.get("top_personal_income_tax") is not None
        else None,
        vat=decode_TaxRate(data["vat"]) if data.get("vat") is not None else None,
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_TechnicalValue(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> TechnicalValue:
    data = read_object(value)
    return TechnicalValue(
        adx=read_decimal(data["adx"]) if data.get("adx") is not None else None,
        atr=read_decimal(data["atr"]) if data.get("atr") is not None else None,
        cci=read_decimal(data["cci"]) if data.get("cci") is not None else None,
        d_values=read_decimal(data["d_values"])
        if data.get("d_values") is not None
        else None,
        date=read_str(data["date"]),
        divergence=read_decimal(data["divergence"])
        if data.get("divergence") is not None
        else None,
        dmi=read_decimal(data["dmi"]) if data.get("dmi") is not None else None,
        ema=read_decimal(data["ema"]) if data.get("ema") is not None else None,
        fastdline=read_decimal(data["fastdline"])
        if data.get("fastdline") is not None
        else None,
        fastkline=read_decimal(data["fastkline"])
        if data.get("fastkline") is not None
        else None,
        k_values=read_decimal(data["k_values"])
        if data.get("k_values") is not None
        else None,
        lband=read_decimal(data["lband"]) if data.get("lband") is not None else None,
        macd=read_decimal(data["macd"]) if data.get("macd") is not None else None,
        mband=read_decimal(data["mband"]) if data.get("mband") is not None else None,
        rsi=read_decimal(data["rsi"]) if data.get("rsi") is not None else None,
        sar=read_decimal(data["sar"]) if data.get("sar") is not None else None,
        signal=read_decimal(data["signal"]) if data.get("signal") is not None else None,
        sma=read_decimal(data["sma"]) if data.get("sma") is not None else None,
        uband=read_decimal(data["uband"]) if data.get("uband") is not None else None,
        wma=read_decimal(data["wma"]) if data.get("wma") is not None else None,
    )


def decode_Tenors(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> Tenors:
    data = read_object(value)
    return Tenors(
        five_year=read_decimal(data["five_year"])
        if data.get("five_year") is not None
        else None,
        one_year=read_decimal(data["one_year"])
        if data.get("one_year") is not None
        else None,
        ten_year=read_decimal(data["ten_year"])
        if data.get("ten_year") is not None
        else None,
        thirty_year=read_decimal(data["thirty_year"])
        if data.get("thirty_year") is not None
        else None,
        three_month=read_decimal(data["three_month"])
        if data.get("three_month") is not None
        else None,
    )


def decode_TimingEvent(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> TimingEvent:
    data = read_object(value)
    return TimingEvent(
        as_of=read_str(data["as_of"]) if data.get("as_of") is not None else None,
        benchmark=read_str(data["benchmark"])
        if data.get("benchmark") is not None
        else None,
        closes_at=read_str(data["closes_at"])
        if data.get("closes_at") is not None
        else None,
        commodity_key=read_str(data["commodity_key"])
        if data.get("commodity_key") is not None
        else None,
        event_id=read_str(data["event_id"]),
        not_within_window=read_str(data["not_within_window"])
        if data.get("not_within_window") is not None
        else None,
        price_currency=read_str(data["price_currency"])
        if data.get("price_currency") is not None
        else None,
        question=read_str(data["question"]),
        release_id=read_str(data["release_id"])
        if data.get("release_id") is not None
        else None,
        resolution=read_str(data["resolution"]),
        resolves_at=read_str(data["resolves_at"])
        if data.get("resolves_at") is not None
        else None,
        resolves_with=read_str(data["resolves_with"])
        if data.get("resolves_with") is not None
        else None,
        result=decode_PredictionResult(data["result"])
        if data.get("result") is not None
        else None,
        stale=read_bool(data["stale"]) if data.get("stale") is not None else None,
        status=read_str(data["status"]),
        steps=[decode_TimingStep(item0) for item0 in read_list(data["steps"])],
        topic_id=read_str(data["topic_id"]),
        unit=read_str(data["unit"]) if data.get("unit") is not None else None,
        unit_key=read_str(data["unit_key"])
        if data.get("unit_key") is not None
        else None,
        venues=[decode_PredictionVenue(item0) for item0 in read_list(data["venues"])],
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_TimingStep(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> TimingStep:
    data = read_object(value)
    return TimingStep(
        by=read_str(data["by"]),
        key=read_str(data["key"]),
        kind=read_str(data["kind"]),
        label=read_str(data["label"]),
        probability=read_str(data["probability"])
        if data.get("probability") is not None
        else None,
        quotes=[decode_Quote(item0) for item0 in read_list(data["quotes"])],
    )


def decode_TopicCalendar(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> TopicCalendar:
    data = read_object(value)
    return TopicCalendar(
        country=read_str(data["country"]),
        family=read_str(data["family"]),
    )


def decode_TradeChange(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> TradeChange:
    data = read_object(value)
    return TradeChange(
        absolute=read_str(data["absolute"]),
        percent=read_decimal(data["percent"])
        if data.get("percent") is not None
        else None,
        previous_period=read_str(data["previous_period"]),
        previous_release_status=read_str(data["previous_release_status"])
        if data.get("previous_release_status") is not None
        else None,
        previous_value=read_decimal(data["previous_value"]),
        release_status=read_str(data["release_status"])
        if data.get("release_status") is not None
        else None,
    )


def decode_TradeCoverage(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> TradeCoverage:
    data = read_object(value)
    return TradeCoverage(
        countries=[
            decode_TradeCoverageRow(item0) for item0 in read_list(data["countries"])
        ],
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_TradeCoverageRow(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> TradeCoverageRow:
    data = read_object(value)
    return TradeCoverageRow(
        answers_with=read_str(data["answers_with"])
        if data.get("answers_with") is not None
        else None,
        comtrade_latest_period=read_str(data["comtrade_latest_period"])
        if data.get("comtrade_latest_period") is not None
        else None,
        comtrade_latest_year=read_int(data["comtrade_latest_year"])
        if data.get("comtrade_latest_year") is not None
        else None,
        comtrade_periods=read_int(data["comtrade_periods"])
        if data.get("comtrade_periods") is not None
        else None,
        country=read_str(data["country"]),
        first_period=read_str(data["first_period"])
        if data.get("first_period") is not None
        else None,
        has_headline=read_bool(data["has_headline"]),
        has_services=read_bool(data["has_services"]),
        has_tariff_book=read_bool(data["has_tariff_book"]),
        latest_period=read_str(data["latest_period"])
        if data.get("latest_period") is not None
        else None,
        partner_coverage=read_str(data["partner_coverage"])
        if data.get("partner_coverage") is not None
        else None,
        partners_tier=read_str(data["partners_tier"]),
        products_tier=read_str(data["products_tier"]),
        third_party_latest_period=read_str(data["third_party_latest_period"])
        if data.get("third_party_latest_period") is not None
        else None,
        tiers_held=[read_str(item0) for item0 in read_list(data["tiers_held"])],
    )


def decode_TradeFlowRow(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> TradeFlowRow:
    data = read_object(value)
    return TradeFlowRow(
        basis=read_str(data["basis"]),
        currency=read_str(data["currency"]),
        flow=read_str(data["flow"]),
        net_weight_kg=read_str(data["net_weight_kg"])
        if data.get("net_weight_kg") is not None
        else None,
        partner=read_str(data["partner"]),
        partner_kind=read_str(data["partner_kind"]),
        partner_label=read_str(data["partner_label"]),
        period=read_str(data["period"]),
        period_end=read_str(data["period_end"]),
        period_start=read_str(data["period_start"]),
        period_type=read_str(data["period_type"]),
        product_code=read_str(data["product_code"])
        if data.get("product_code") is not None
        else None,
        reporter=read_str(data["reporter"]),
        source=read_str(data["source"]),
        unallocated_reason=read_str(data["unallocated_reason"])
        if data.get("unallocated_reason") is not None
        else None,
        value=read_decimal(data["value"]),
    )


def decode_TradeFlows(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> TradeFlows:
    data = read_object(value)
    return TradeFlows(
        bases=[read_str(item0) for item0 in read_list(data["bases"])],
        calculated=[read_str(item0) for item0 in read_list(data["calculated"])],
        fx=[decode_TradeFxRate(item0) for item0 in read_list(data["fx"])]
        if data.get("fx") is not None
        else None,
        latest_period=read_str(data["latest_period"])
        if data.get("latest_period") is not None
        else None,
        next_cursor=read_cursor(data["next_cursor"])
        if data.get("next_cursor") is not None
        else None,
        note=read_str(data["note"]) if data.get("note") is not None else None,
        reporters=[read_str(item0) for item0 in read_list(data["reporters"])],
        rows=[decode_TradeFlowRow(item0) for item0 in read_list(data["rows"])],
        scope=read_str(data["scope"]),
        total=read_int(data["total"]),
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_TradeFxRate(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> TradeFxRate:
    data = read_object(value)
    return TradeFxRate(
        days=read_int(data["days"]),
        from_currency=read_str(data["from_currency"]),
        period=read_str(data["period"]),
        rate=read_decimal(data["rate"]),
        to_currency=read_str(data["to_currency"]),
    )


def decode_TradeHistory(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> TradeHistory:
    data = read_object(value)
    return TradeHistory(
        as_of=read_str(data["as_of"]) if data.get("as_of") is not None else None,
        country=read_str(data["country"]),
        currency=read_str(data["currency"]),
        excludes_precious_metals=read_bool(data["excludes_precious_metals"])
        if data.get("excludes_precious_metals") is not None
        else None,
        frequency=read_str(data["frequency"])
        if data.get("frequency") is not None
        else None,
        next_cursor=read_cursor(data["next_cursor"])
        if data.get("next_cursor") is not None
        else None,
        not_seasonally_adjusted=read_bool(data["not_seasonally_adjusted"])
        if data.get("not_seasonally_adjusted") is not None
        else None,
        observations=[
            decode_TradeHistoryObservation(item0)
            for item0 in read_list(data["observations"])
        ],
        scope=read_str(data["scope"]),
        seasonal_adjustment=read_str(data["seasonal_adjustment"])
        if data.get("seasonal_adjustment") is not None
        else None,
        seasonally_adjusted=read_bool(data["seasonally_adjusted"])
        if data.get("seasonally_adjusted") is not None
        else None,
        source=decode_SeriesSource(data["source"])
        if data.get("source") is not None
        else None,
        start=read_str(data["start"]) if data.get("start") is not None else None,
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_TradeHistoryObservation(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> TradeHistoryObservation:
    data = read_object(value)
    return TradeHistoryObservation(
        exports=read_decimal(data["exports"])
        if data.get("exports") is not None
        else None,
        first_reported_at=read_str(data["first_reported_at"])
        if data.get("first_reported_at") is not None
        else None,
        imports=read_decimal(data["imports"])
        if data.get("imports") is not None
        else None,
        period=read_str(data["period"]),
    )


def decode_TradePartnerRow(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> TradePartnerRow:
    data = read_object(value)
    return TradePartnerRow(
        change=decode_TradeChange(data["change"])
        if data.get("change") is not None
        else None,
        flow=read_str(data["flow"]),
        net_weight_kg=read_str(data["net_weight_kg"])
        if data.get("net_weight_kg") is not None
        else None,
        partner=read_str(data["partner"]),
        partner_kind=read_str(data["partner_kind"]),
        partner_label=read_str(data["partner_label"]),
        period=read_str(data["period"]),
        period_end=read_str(data["period_end"]),
        period_start=read_str(data["period_start"]),
        period_type=read_str(data["period_type"]),
        rank=read_int(data["rank"]) if data.get("rank") is not None else None,
        share=read_str(data["share"]) if data.get("share") is not None else None,
        unallocated_reason=read_str(data["unallocated_reason"])
        if data.get("unallocated_reason") is not None
        else None,
        value=read_decimal(data["value"]),
    )


def decode_TradePartners(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> TradePartners:
    data = read_object(value)
    return TradePartners(
        basis=read_str(data["basis"]),
        calculated=[read_str(item0) for item0 in read_list(data["calculated"])],
        classification=read_str(data["classification"]),
        country=read_str(data["country"]),
        coverage=read_str(data["coverage"]),
        currency=read_str(data["currency"]),
        edition=read_str(data["edition"]) if data.get("edition") is not None else None,
        edition_basis=read_str(data["edition_basis"]),
        fx=[decode_TradeFxRate(item0) for item0 in read_list(data["fx"])]
        if data.get("fx") is not None
        else None,
        latest_period=read_str(data["latest_period"]),
        next_cursor=read_cursor(data["next_cursor"])
        if data.get("next_cursor") is not None
        else None,
        note=read_str(data["note"]) if data.get("note") is not None else None,
        partner_basis=read_str(data["partner_basis"]),
        partner_coverage=read_str(data["partner_coverage"])
        if data.get("partner_coverage") is not None
        else None,
        reporters_included=decode_TradeReporters(data["reporters_included"])
        if data.get("reporters_included") is not None
        else None,
        rows=[decode_TradePartnerRow(item0) for item0 in read_list(data["rows"])],
        scope=read_str(data["scope"]),
        source=read_str(data["source"]),
        total=read_int(data["total"]),
        total_basis=read_str(data["total_basis"])
        if data.get("total_basis") is not None
        else None,
        totals=[decode_TradeTotal(item0) for item0 in read_list(data["totals"])],
        trade_scope=read_str(data["trade_scope"]),
        trade_system=read_str(data["trade_system"]),
        valuation_basis=read_str(data["valuation_basis"]),
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_TradePriceIndex(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> TradePriceIndex:
    data = read_object(value)
    return TradePriceIndex(
        calculated=[read_str(item0) for item0 in read_list(data["calculated"])]
        if data.get("calculated") is not None
        else None,
        coverage=read_str(data["coverage"]),
        index_base=read_str(data["index_base"]),
        month_over_month=read_decimal(data["month_over_month"])
        if data.get("month_over_month") is not None
        else None,
        quarter_over_quarter=read_decimal(data["quarter_over_quarter"])
        if data.get("quarter_over_quarter") is not None
        else None,
        value=read_decimal(data["value"]),
        year_over_year=read_decimal(data["year_over_year"])
        if data.get("year_over_year") is not None
        else None,
    )


def decode_TradePrices(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> TradePrices:
    data = read_object(value)
    return TradePrices(
        country=read_str(data["country"]),
        export_prices=decode_TradePriceIndex(data["export_prices"])
        if data.get("export_prices") is not None
        else None,
        import_prices=decode_TradePriceIndex(data["import_prices"])
        if data.get("import_prices") is not None
        else None,
        period=read_str(data["period"]),
        source=decode_SeriesSource(data["source"])
        if data.get("source") is not None
        else None,
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_TradePricesHistory(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> TradePricesHistory:
    data = read_object(value)
    return TradePricesHistory(
        country=read_str(data["country"]),
        next_cursor=read_cursor(data["next_cursor"])
        if data.get("next_cursor") is not None
        else None,
        observations=[
            decode_TradePricesObservation(item0)
            for item0 in read_list(data["observations"])
        ],
        source=decode_SeriesSource(data["source"])
        if data.get("source") is not None
        else None,
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_TradePricesObservation(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> TradePricesObservation:
    data = read_object(value)
    return TradePricesObservation(
        export_prices=decode_TradePriceIndex(data["export_prices"])
        if data.get("export_prices") is not None
        else None,
        import_prices=decode_TradePriceIndex(data["import_prices"])
        if data.get("import_prices") is not None
        else None,
        period=read_str(data["period"]),
    )


def decode_TradeProductPartners(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> TradeProductPartners:
    data = read_object(value)
    return TradeProductPartners(
        basis=read_str(data["basis"]),
        calculated=[read_str(item0) for item0 in read_list(data["calculated"])],
        classification=read_str(data["classification"]),
        country=read_str(data["country"]),
        coverage=read_str(data["coverage"]),
        currency=read_str(data["currency"]),
        edition=read_str(data["edition"]) if data.get("edition") is not None else None,
        edition_basis=read_str(data["edition_basis"]),
        fx=[decode_TradeFxRate(item0) for item0 in read_list(data["fx"])]
        if data.get("fx") is not None
        else None,
        latest_period=read_str(data["latest_period"]),
        next_cursor=read_cursor(data["next_cursor"])
        if data.get("next_cursor") is not None
        else None,
        note=read_str(data["note"]) if data.get("note") is not None else None,
        partner_basis=read_str(data["partner_basis"]),
        partner_coverage=read_str(data["partner_coverage"])
        if data.get("partner_coverage") is not None
        else None,
        product_code=read_str(data["product_code"]),
        product_label=read_str(data["product_label"])
        if data.get("product_label") is not None
        else None,
        product_level=read_int(data["product_level"]),
        reporters_included=decode_TradeReporters(data["reporters_included"])
        if data.get("reporters_included") is not None
        else None,
        rows=[decode_TradePartnerRow(item0) for item0 in read_list(data["rows"])],
        scope=read_str(data["scope"]),
        source=read_str(data["source"]),
        total=read_int(data["total"]),
        total_basis=read_str(data["total_basis"])
        if data.get("total_basis") is not None
        else None,
        totals=[decode_TradeTotal(item0) for item0 in read_list(data["totals"])],
        trade_scope=read_str(data["trade_scope"]),
        trade_system=read_str(data["trade_system"]),
        valuation_basis=read_str(data["valuation_basis"]),
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_TradeProductRow(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> TradeProductRow:
    data = read_object(value)
    return TradeProductRow(
        change=decode_TradeChange(data["change"])
        if data.get("change") is not None
        else None,
        edition=read_str(data["edition"]) if data.get("edition") is not None else None,
        flow=read_str(data["flow"]),
        net_weight_kg=read_str(data["net_weight_kg"])
        if data.get("net_weight_kg") is not None
        else None,
        period=read_str(data["period"]),
        period_end=read_str(data["period_end"]),
        period_start=read_str(data["period_start"]),
        period_type=read_str(data["period_type"]),
        product_code=read_str(data["product_code"]),
        product_label=read_str(data["product_label"])
        if data.get("product_label") is not None
        else None,
        product_level=read_int(data["product_level"]),
        rank=read_int(data["rank"]) if data.get("rank") is not None else None,
        share=read_str(data["share"]) if data.get("share") is not None else None,
        value=read_decimal(data["value"]),
    )


def decode_TradeProducts(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> TradeProducts:
    data = read_object(value)
    return TradeProducts(
        basis=read_str(data["basis"]),
        calculated=[read_str(item0) for item0 in read_list(data["calculated"])],
        classification=read_str(data["classification"]),
        country=read_str(data["country"]),
        coverage=read_str(data["coverage"]),
        currency=read_str(data["currency"]),
        edition=read_str(data["edition"]) if data.get("edition") is not None else None,
        edition_basis=read_str(data["edition_basis"]),
        fx=[decode_TradeFxRate(item0) for item0 in read_list(data["fx"])]
        if data.get("fx") is not None
        else None,
        latest_period=read_str(data["latest_period"]),
        next_cursor=read_cursor(data["next_cursor"])
        if data.get("next_cursor") is not None
        else None,
        note=read_str(data["note"]) if data.get("note") is not None else None,
        partner=read_str(data["partner"]) if data.get("partner") is not None else None,
        partner_basis=read_str(data["partner_basis"]),
        partner_coverage=read_str(data["partner_coverage"])
        if data.get("partner_coverage") is not None
        else None,
        reporters_included=decode_TradeReporters(data["reporters_included"])
        if data.get("reporters_included") is not None
        else None,
        rows=[decode_TradeProductRow(item0) for item0 in read_list(data["rows"])],
        scope=read_str(data["scope"]),
        source=read_str(data["source"]),
        total=read_int(data["total"]),
        total_basis=read_str(data["total_basis"])
        if data.get("total_basis") is not None
        else None,
        totals=[decode_TradeTotal(item0) for item0 in read_list(data["totals"])],
        trade_scope=read_str(data["trade_scope"]),
        trade_system=read_str(data["trade_system"]),
        valuation_basis=read_str(data["valuation_basis"]),
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_TradeReporters(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> TradeReporters:
    data = read_object(value)
    return TradeReporters(
        count=read_int(data["count"]),
        countries=[read_str(item0) for item0 in read_list(data["countries"])],
    )


def decode_TradeSummary(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> TradeSummary:
    data = read_object(value)
    return TradeSummary(
        balance=read_decimal(data["balance"]),
        country=read_str(data["country"]),
        currency=read_str(data["currency"]),
        excludes_precious_metals=read_bool(data["excludes_precious_metals"])
        if data.get("excludes_precious_metals") is not None
        else None,
        exports=read_decimal(data["exports"]),
        imports=read_decimal(data["imports"]),
        not_seasonally_adjusted=read_bool(data["not_seasonally_adjusted"])
        if data.get("not_seasonally_adjusted") is not None
        else None,
        period=read_str(data["period"]),
        released_on=read_str(data["released_on"]),
        scope=read_str(data["scope"]),
        seasonal_adjustment=read_str(data["seasonal_adjustment"])
        if data.get("seasonal_adjustment") is not None
        else None,
        seasonally_adjusted=read_bool(data["seasonally_adjusted"])
        if data.get("seasonally_adjusted") is not None
        else None,
        source=decode_SeriesSource(data["source"])
        if data.get("source") is not None
        else None,
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_TradeTotal(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> TradeTotal:
    data = read_object(value)
    return TradeTotal(
        flow=read_str(data["flow"]),
        official_total=read_decimal(data["official_total"])
        if data.get("official_total") is not None
        else None,
        period=read_str(data["period"]),
        sum_of_rows=read_str(data["sum_of_rows"]),
    )


def decode_TraderPositions(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> TraderPositions:
    data = read_object(value)
    return TraderPositions(
        category=read_str(data["category"]),
        long=read_int(data["long"]) if data.get("long") is not None else None,
        long_change=read_int(data["long_change"])
        if data.get("long_change") is not None
        else None,
        net=read_int(data["net"]) if data.get("net") is not None else None,
        net_change=read_int(data["net_change"])
        if data.get("net_change") is not None
        else None,
        short=read_int(data["short"]) if data.get("short") is not None else None,
        short_change=read_int(data["short_change"])
        if data.get("short_change") is not None
        else None,
        spreading=read_int(data["spreading"])
        if data.get("spreading") is not None
        else None,
        spreading_change=read_int(data["spreading_change"])
        if data.get("spreading_change") is not None
        else None,
    )


def decode_TreasuryAuction(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> TreasuryAuction:
    data = read_object(value)
    return TreasuryAuction(
        announcement_date=read_str(data["announcement_date"])
        if data.get("announcement_date") is not None
        else None,
        auction_date=read_str(data["auction_date"]),
        bid_to_cover=read_decimal(data["bid_to_cover"])
        if data.get("bid_to_cover") is not None
        else None,
        closing_time_eastern=read_str(data["closing_time_eastern"])
        if data.get("closing_time_eastern") is not None
        else None,
        cusip=read_str(data["cusip"]),
        direct_accepted=read_decimal(data["direct_accepted"])
        if data.get("direct_accepted") is not None
        else None,
        high_discount_margin=read_decimal(data["high_discount_margin"])
        if data.get("high_discount_margin") is not None
        else None,
        high_discount_rate=read_decimal(data["high_discount_rate"])
        if data.get("high_discount_rate") is not None
        else None,
        high_price=read_decimal(data["high_price"])
        if data.get("high_price") is not None
        else None,
        high_yield=read_decimal(data["high_yield"])
        if data.get("high_yield") is not None
        else None,
        indirect_accepted=read_decimal(data["indirect_accepted"])
        if data.get("indirect_accepted") is not None
        else None,
        interest_rate=read_decimal(data["interest_rate"])
        if data.get("interest_rate") is not None
        else None,
        investment_rate=read_decimal(data["investment_rate"])
        if data.get("investment_rate") is not None
        else None,
        issue_date=read_str(data["issue_date"]),
        maturity_date=read_str(data["maturity_date"]),
        offering_amount=read_decimal(data["offering_amount"])
        if data.get("offering_amount") is not None
        else None,
        original_term=read_str(data["original_term"])
        if data.get("original_term") is not None
        else None,
        primary_dealer_accepted=read_decimal(data["primary_dealer_accepted"])
        if data.get("primary_dealer_accepted") is not None
        else None,
        reopening=read_bool(data["reopening"]),
        term=read_str(data["term"]),
        total_accepted=read_decimal(data["total_accepted"])
        if data.get("total_accepted") is not None
        else None,
        total_tendered=read_decimal(data["total_tendered"])
        if data.get("total_tendered") is not None
        else None,
        type=read_str(data["type"]),
    )


def decode_TreasuryAuctions(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> TreasuryAuctions:
    data = read_object(value)
    return TreasuryAuctions(
        auctions=[
            decode_TreasuryAuction(item0) for item0 in read_list(data["auctions"])
        ],
        next_cursor=read_cursor(data["next_cursor"])
        if data.get("next_cursor") is not None
        else None,
        source=read_str(data["source"]) if data.get("source") is not None else None,
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_Unemployment(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> Unemployment:
    data = read_object(value)
    return Unemployment(
        calculated=[read_str(item0) for item0 in read_list(data["calculated"])]
        if data.get("calculated") is not None
        else None,
        country=read_str(data["country"]),
        not_seasonally_adjusted=read_bool(data["not_seasonally_adjusted"])
        if data.get("not_seasonally_adjusted") is not None
        else None,
        period=read_str(data["period"]),
        provisional=read_bool(data["provisional"])
        if data.get("provisional") is not None
        else None,
        published_at=read_str(data["published_at"])
        if data.get("published_at") is not None
        else None,
        rate=read_decimal(data["rate"]),
        released_on=read_str(data["released_on"]),
        seasonal_adjustment=read_str(data["seasonal_adjustment"])
        if data.get("seasonal_adjustment") is not None
        else None,
        seasonally_adjusted=read_bool(data["seasonally_adjusted"])
        if data.get("seasonally_adjusted") is not None
        else None,
        source=decode_SeriesSource(data["source"])
        if data.get("source") is not None
        else None,
        stage=read_str(data["stage"]) if data.get("stage") is not None else None,
        trend=read_bool(data["trend"]) if data.get("trend") is not None else None,
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_UnemploymentHistory(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> UnemploymentHistory:
    data = read_object(value)
    return UnemploymentHistory(
        as_of=read_str(data["as_of"]) if data.get("as_of") is not None else None,
        country=read_str(data["country"]),
        frequency=read_str(data["frequency"])
        if data.get("frequency") is not None
        else None,
        next_cursor=read_cursor(data["next_cursor"])
        if data.get("next_cursor") is not None
        else None,
        not_seasonally_adjusted=read_bool(data["not_seasonally_adjusted"])
        if data.get("not_seasonally_adjusted") is not None
        else None,
        observations=[
            decode_UnemploymentHistoryObservation(item0)
            for item0 in read_list(data["observations"])
        ],
        seasonal_adjustment=read_str(data["seasonal_adjustment"])
        if data.get("seasonal_adjustment") is not None
        else None,
        seasonally_adjusted=read_bool(data["seasonally_adjusted"])
        if data.get("seasonally_adjusted") is not None
        else None,
        source=decode_SeriesSource(data["source"])
        if data.get("source") is not None
        else None,
        start=read_str(data["start"]) if data.get("start") is not None else None,
        trend=read_bool(data["trend"]) if data.get("trend") is not None else None,
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_UnemploymentHistoryObservation(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> UnemploymentHistoryObservation:
    data = read_object(value)
    return UnemploymentHistoryObservation(
        first_reported_at=read_str(data["first_reported_at"])
        if data.get("first_reported_at") is not None
        else None,
        not_seasonally_adjusted=read_bool(data["not_seasonally_adjusted"])
        if data.get("not_seasonally_adjusted") is not None
        else None,
        period=read_str(data["period"]),
        provisional=read_bool(data["provisional"])
        if data.get("provisional") is not None
        else None,
        rate=read_decimal(data["rate"]),
        seasonal_adjustment=read_str(data["seasonal_adjustment"])
        if data.get("seasonal_adjustment") is not None
        else None,
        seasonally_adjusted=read_bool(data["seasonally_adjusted"])
        if data.get("seasonally_adjusted") is not None
        else None,
        source=decode_SeriesSource(data["source"])
        if data.get("source") is not None
        else None,
        stage=read_str(data["stage"]) if data.get("stage") is not None else None,
        trend=read_bool(data["trend"]) if data.get("trend") is not None else None,
    )


def decode_UpcomingTreasuryAuctions(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> UpcomingTreasuryAuctions:
    data = read_object(value)
    return UpcomingTreasuryAuctions(
        as_of=read_str(data["as_of"]),
        auctions=[
            decode_TreasuryAuction(item0) for item0 in read_list(data["auctions"])
        ],
        source=read_str(data["source"]) if data.get("source") is not None else None,
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_VenueMatch(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> VenueMatch:
    data = read_object(value)
    return VenueMatch(
        differences=[read_str(item0) for item0 in read_list(data["differences"])],
        note=read_str(data["note"]) if data.get("note") is not None else None,
    )


def decode_Wages(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> Wages:
    data = read_object(value)
    return Wages(
        country=read_str(data["country"]),
        earnings=[decode_Earnings(item0) for item0 in read_list(data["earnings"])],
        period=read_str(data["period"]),
        released_on=read_str(data["released_on"])
        if data.get("released_on") is not None
        else None,
        source=decode_SeriesSource(data["source"])
        if data.get("source") is not None
        else None,
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_WagesHistory(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> WagesHistory:
    data = read_object(value)
    return WagesHistory(
        country=read_str(data["country"]),
        next_cursor=read_cursor(data["next_cursor"])
        if data.get("next_cursor") is not None
        else None,
        observations=[
            decode_WagesObservation(item0) for item0 in read_list(data["observations"])
        ],
        source=decode_SeriesSource(data["source"])
        if data.get("source") is not None
        else None,
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_WagesObservation(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> WagesObservation:
    data = read_object(value)
    return WagesObservation(
        earnings=[decode_Earnings(item0) for item0 in read_list(data["earnings"])],
        period=read_str(data["period"]),
    )


def decode_WebhookConfigurationHistory(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> WebhookConfigurationHistory:
    data = read_object(value)
    return WebhookConfigurationHistory(
        config_version=read_int(data["config_version"]),
        countries=[read_str(item0) for item0 in read_list(data["countries"])],
        enabled=read_bool(data["enabled"]),
        families=[read_str(item0) for item0 in read_list(data["families"])],
        recorded_at=read_str(data["recorded_at"]),
        url=read_str(data["url"]),
    )


def decode_WebhookDeliveriesResponse(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> WebhookDeliveriesResponse:
    data = read_object(value)
    return WebhookDeliveriesResponse(
        deliveries=[
            decode_WebhookDelivery(item0) for item0 in read_list(data["deliveries"])
        ],
        next_cursor=read_cursor(data["next_cursor"])
        if data.get("next_cursor") is not None
        else None,
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_WebhookDelivery(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> WebhookDelivery:
    data = read_object(value)
    return WebhookDelivery(
        attempts=read_int(data["attempts"]),
        config_version=read_int(data["config_version"]),
        created_at=read_str(data["created_at"]),
        delivery_id=read_str(data["delivery_id"]),
        event_cursor=read_int(data["event_cursor"])
        if data.get("event_cursor") is not None
        else None,
        is_test=read_bool(data["is_test"]) if data.get("is_test") is not None else None,
        last_error=read_str(data["last_error"])
        if data.get("last_error") is not None
        else None,
        last_status=read_int(data["last_status"])
        if data.get("last_status") is not None
        else None,
        next_attempt_at=read_str(data["next_attempt_at"])
        if data.get("next_attempt_at") is not None
        else None,
        replays=read_int(data["replays"]) if data.get("replays") is not None else None,
        retry_until=read_str(data["retry_until"])
        if data.get("retry_until") is not None
        else None,
        state=read_str(data["state"]),
        updated_at=read_str(data["updated_at"]),
    )


def decode_WebhookDestinationCreated(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> WebhookDestinationCreated:
    data = read_object(value)
    return WebhookDestinationCreated(
        config_version=read_int(data["config_version"]),
        countries=[read_str(item0) for item0 in read_list(data["countries"])],
        created_at=read_str(data["created_at"]),
        destination_id=read_str(data["destination_id"]),
        disabled_reason=read_str(data["disabled_reason"])
        if data.get("disabled_reason") is not None
        else None,
        enabled=read_bool(data["enabled"]),
        families=[read_str(item0) for item0 in read_list(data["families"])],
        secret=read_str(data["secret"]),
        secret_version=read_int(data["secret_version"]),
        updated_at=read_str(data["updated_at"]),
        url=read_str(data["url"]),
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_WebhookDestinationInput(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> WebhookDestinationInput:
    data = read_object(value)
    return WebhookDestinationInput(
        countries=[read_str(item0) for item0 in read_list(data["countries"])],
        enabled=read_bool(data["enabled"]) if data.get("enabled") is not None else None,
        families=[read_str(item0) for item0 in read_list(data["families"])],
        url=read_str(data["url"]),
    )


def decode_WebhookDestinationList(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> WebhookDestinationList:
    data = read_object(value)
    return WebhookDestinationList(
        destination_limit=read_int(data["destination_limit"]),
        destinations=[
            decode_WebhookDestinationResponse(item0)
            for item0 in read_list(data["destinations"])
        ],
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_WebhookDestinationResponse(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> WebhookDestinationResponse:
    data = read_object(value)
    return WebhookDestinationResponse(
        config_version=read_int(data["config_version"]),
        countries=[read_str(item0) for item0 in read_list(data["countries"])],
        created_at=read_str(data["created_at"]),
        destination_id=read_str(data["destination_id"]),
        disabled_reason=read_str(data["disabled_reason"])
        if data.get("disabled_reason") is not None
        else None,
        enabled=read_bool(data["enabled"]),
        families=[read_str(item0) for item0 in read_list(data["families"])],
        secret_version=read_int(data["secret_version"]),
        updated_at=read_str(data["updated_at"]),
        url=read_str(data["url"]),
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_WebhookEvent(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> WebhookEvent:
    data = read_object(value)
    return WebhookEvent(
        country=read_str(data["country"]) if data.get("country") is not None else None,
        cursor=read_str(data["cursor"]) if data.get("cursor") is not None else None,
        data=read_json_value(data["data"]) if data.get("data") is not None else None,
        decision=decode_RateDecision(data["decision"])
        if data.get("decision") is not None
        else None,
        event_id=read_str(data["event_id"]),
        family=read_str(data["family"]) if data.get("family") is not None else None,
        operation=read_str(data["operation"])
        if data.get("operation") is not None
        else None,
        prediction=decode_PredictionWebhookEvent(data["prediction"])
        if data.get("prediction") is not None
        else None,
        recorded_at=read_str(data["recorded_at"]),
        release=decode_ReleaseEventPayload(data["release"])
        if data.get("release") is not None
        else None,
        release_id=read_str(data["release_id"])
        if data.get("release_id") is not None
        else None,
        resource_id=read_str(data["resource_id"])
        if data.get("resource_id") is not None
        else None,
        resource_version=read_str(data["resource_version"])
        if data.get("resource_version") is not None
        else None,
        schema_version=read_str(data["schema_version"]),
        type=read_str(data["type"]),
    )


def decode_WebhookHistoryResponse(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> WebhookHistoryResponse:
    data = read_object(value)
    return WebhookHistoryResponse(
        history=[
            decode_WebhookConfigurationHistory(item0)
            for item0 in read_list(data["history"])
        ],
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_WebhookTestResponse(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> WebhookTestResponse:
    data = read_object(value)
    return WebhookTestResponse(
        delivery_id=read_str(data["delivery_id"])
        if data.get("delivery_id") is not None
        else None,
        retry_after_seconds=read_int(data["retry_after_seconds"])
        if data.get("retry_after_seconds") is not None
        else None,
        status=read_str(data["status"]),
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_YieldCurve(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> YieldCurve:
    data = read_object(value)
    return YieldCurve(
        country=read_str(data["country"]),
        curve_type=read_str(data["curve_type"]),
        date=read_str(data["date"]),
        source=read_str(data["source"]) if data.get("source") is not None else None,
        spreads=decode_YieldSpreads(data["spreads"])
        if data.get("spreads") is not None
        else None,
        yields=[decode_YieldPoint(item0) for item0 in read_list(data["yields"])],
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_YieldCurveHistoryObservation(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> YieldCurveHistoryObservation:
    data = read_object(value)
    return YieldCurveHistoryObservation(
        date=read_str(data["date"]),
        yields=[decode_YieldPoint(item0) for item0 in read_list(data["yields"])],
    )


def decode_YieldCurveHistoryResponse(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> YieldCurveHistoryResponse:
    data = read_object(value)
    return YieldCurveHistoryResponse(
        country=read_str(data["country"]),
        curve_type=read_str(data["curve_type"]),
        next_cursor=read_cursor(data["next_cursor"])
        if data.get("next_cursor") is not None
        else None,
        observations=[
            decode_YieldCurveHistoryObservation(item0)
            for item0 in read_list(data["observations"])
        ],
        source=read_str(data["source"]) if data.get("source") is not None else None,
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_YieldPoint(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> YieldPoint:
    data = read_object(value)
    return YieldPoint(
        maturity=read_str(data["maturity"]),
        tenor=read_str(data["tenor"]) if data.get("tenor") is not None else None,
        yield_percent=read_decimal(data["yield_percent"]),
    )


def decode_YieldSpreads(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> YieldSpreads:
    data = read_object(value)
    return YieldSpreads(
        n_2s10s_bp=read_decimal(data["2s10s_bp"])
        if data.get("2s10s_bp") is not None
        else None,
        n_3m10s_bp=read_decimal(data["3m10s_bp"])
        if data.get("3m10s_bp") is not None
        else None,
        n_5s30s_bp=read_decimal(data["5s30s_bp"])
        if data.get("5s30s_bp") is not None
        else None,
        inverted=read_bool(data["inverted"])
        if data.get("inverted") is not None
        else None,
    )


def decode_YouthUnemployment(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> YouthUnemployment:
    data = read_object(value)
    return YouthUnemployment(
        age_band=read_str(data["age_band"]),
        calculated=[read_str(item0) for item0 in read_list(data["calculated"])]
        if data.get("calculated") is not None
        else None,
        change_on_period=read_decimal(data["change_on_period"])
        if data.get("change_on_period") is not None
        else None,
        change_on_year=read_decimal(data["change_on_year"])
        if data.get("change_on_year") is not None
        else None,
        country=read_str(data["country"]),
        period=read_str(data["period"]),
        released_on=read_str(data["released_on"])
        if data.get("released_on") is not None
        else None,
        seasonally_adjusted=read_bool(data["seasonally_adjusted"]),
        source=decode_SeriesSource(data["source"])
        if data.get("source") is not None
        else None,
        value=read_decimal(data["value"]),
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_YouthUnemploymentHistory(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> YouthUnemploymentHistory:
    data = read_object(value)
    return YouthUnemploymentHistory(
        age_band=read_str(data["age_band"]),
        country=read_str(data["country"]),
        next_cursor=read_cursor(data["next_cursor"])
        if data.get("next_cursor") is not None
        else None,
        observations=[
            decode_YouthUnemploymentObservation(item0)
            for item0 in read_list(data["observations"])
        ],
        seasonally_adjusted=read_bool(data["seasonally_adjusted"]),
        source=decode_SeriesSource(data["source"])
        if data.get("source") is not None
        else None,
        meta=meta if meta is not None else ResponseMeta(),
    )


def decode_YouthUnemploymentObservation(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> YouthUnemploymentObservation:
    data = read_object(value)
    return YouthUnemploymentObservation(
        calculated=[read_str(item0) for item0 in read_list(data["calculated"])]
        if data.get("calculated") is not None
        else None,
        change_on_period=read_decimal(data["change_on_period"])
        if data.get("change_on_period") is not None
        else None,
        change_on_year=read_decimal(data["change_on_year"])
        if data.get("change_on_year") is not None
        else None,
        period=read_str(data["period"]),
        value=read_decimal(data["value"]),
    )


def decode_FundPrice(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> FundPrice:
    data = read_object(value)
    if data.get("type") == "etf":
        return decode_FundEtfPrice(data, meta)
    if data.get("type") == "mutual_fund":
        return decode_FundNavPrice(data, meta)
    return FundPriceUnknown(
        data, meta if meta is not None else ResponseMeta(), raw_body
    )


def decode_FundPriceItem(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> FundPriceItem:
    data = read_object(value)
    if data.get("type") == "etf":
        return decode_FundEtfPrice(data, meta)
    if data.get("type") == "mutual_fund":
        return decode_FundNavPrice(data, meta)
    return FundPriceItemUnknown(
        data, meta if meta is not None else ResponseMeta(), raw_body
    )


def decode_PalmoilHistory(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> PalmoilHistory:
    data = read_object(value)
    if data.get("next_cursor") is not None:
        read_cursor(data["next_cursor"])
    if data.get("unit") == "kilogram":
        return decode_PalmoilScheduleHistory(data, meta)
    if data.get("currency") == "MYR" and data.get("unit") == "metric_ton":
        return decode_PalmoilMarketHistory(data, meta)
    if data.get("currency") == "USD" and data.get("unit") == "metric_ton":
        return decode_PalmoilScalarHistory(data, meta)
    if data.get("unit") == "one_percent_oer":
        return decode_PalmoilFfbMarketHistory(data, meta)
    return PalmoilHistoryUnknown(
        data, meta if meta is not None else ResponseMeta(), raw_body
    )


def decode_PalmoilObservation(
    value: object,
    meta: ResponseMeta | None = None,
    raw_body: bytes = b"",
    *,
    page: object,
) -> PalmoilObservation:
    data = read_object(value)
    tags = read_object(page)
    if tags.get("unit") == "kilogram":
        return decode_PalmoilScheduleObservation(data, meta)
    if tags.get("currency") == "MYR" and tags.get("unit") == "metric_ton":
        return decode_PalmoilMarketObservation(data, meta)
    if tags.get("currency") == "USD" and tags.get("unit") == "metric_ton":
        return decode_PalmoilScalarObservation(data, meta)
    if tags.get("unit") == "one_percent_oer":
        return decode_PalmoilFfbObservation(data, meta)
    return PalmoilObservationUnknown(
        data, meta if meta is not None else ResponseMeta(), raw_body
    )


def decode_PalmoilPrice(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> PalmoilPrice:
    data = read_object(value)
    if data.get("unit") == "kilogram":
        return decode_PalmoilSchedulePrice(data, meta)
    if data.get("currency") == "MYR" and data.get("unit") == "metric_ton":
        return decode_PalmoilMarketPrice(data, meta)
    if data.get("currency") == "USD" and data.get("unit") == "metric_ton":
        return decode_PalmoilScalarPrice(data, meta)
    if data.get("unit") == "one_percent_oer":
        return decode_PalmoilFfbMarketPrice(data, meta)
    return PalmoilPriceUnknown(
        data, meta if meta is not None else ResponseMeta(), raw_body
    )


def decode_PalmoilSeries(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> PalmoilSeries:
    data = read_object(value)
    if data.get("observation_type") == "age_schedule":
        return decode_PalmoilScheduleSeries(data, meta)
    if data.get("observation_type") == "scalar":
        return decode_PalmoilScalarSeries(data, meta)
    return PalmoilSeriesUnknown(
        data, meta if meta is not None else ResponseMeta(), raw_body
    )


def decode_PolicyRate(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> PolicyRate:
    data = read_object(value)
    if data.get("rate_type") == "point":
        return decode_PointPolicyRate(data, meta)
    if data.get("rate_type") == "range":
        return decode_RangePolicyRate(data, meta)
    return PolicyRateUnknown(
        data, meta if meta is not None else ResponseMeta(), raw_body
    )


def decode_PolicyRateObservation(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> PolicyRateObservation:
    data = read_object(value)
    if data.get("rate_type") == "point":
        return decode_PointPolicyRate(data, meta)
    if data.get("rate_type") == "range":
        return decode_RangePolicyRate(data, meta)
    return PolicyRateObservationUnknown(
        data, meta if meta is not None else ResponseMeta(), raw_body
    )


def decode_SeriesPageItem(
    value: object, meta: ResponseMeta | None = None, raw_body: bytes = b""
) -> SeriesPageItem:
    data = read_object(value)
    if data.get("family") == "average-wages":
        return decode_EarningsSeries(data, meta)
    if data.get("family") == "business-confidence":
        return decode_BusinessConfidenceSeries(data, meta)
    if data.get("family") == "consumer-confidence":
        return decode_ConsumerConfidenceSeries(data, meta)
    if data.get("family") == "current-account":
        return decode_CurrentAccountSeries(data, meta)
    if data.get("family") == "employment":
        return decode_EmploymentSeries(data, meta)
    if data.get("family") == "gdp-deflator":
        return decode_DeflatorSeries(data, meta)
    if data.get("family") == "government-consumption":
        return decode_GovernmentSeries(data, meta)
    if data.get("family") == "gross-fixed-capital-formation":
        return decode_InvestmentSeries(data, meta)
    if data.get("family") == "harmonised-inflation":
        return decode_HarmonisedInflationSeries(data, meta)
    if data.get("family") == "household-consumption":
        return decode_HouseholdSeries(data, meta)
    if data.get("family") == "industrial-production":
        return decode_IndustrialSeries(data, meta)
    if data.get("family") == "money-supply":
        return decode_MoneySupplySeries(data, meta)
    if data.get("family") == "producer-prices":
        return decode_ProducerSeries(data, meta)
    if data.get("family") == "property-prices":
        return decode_PropertyPricesSeries(data, meta)
    if data.get("family") == "real-gdp":
        return decode_RealGdpSeries(data, meta)
    if data.get("family") == "retail-sales":
        return decode_RetailSeries(data, meta)
    return SeriesPageItemUnknown(
        data, meta if meta is not None else ResponseMeta(), raw_body
    )
