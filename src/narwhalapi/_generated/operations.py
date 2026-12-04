# Generated from spec/live/openapi.json sha256 d3642d4a0512573ce45acce5bc3c7aff784731b7adcb8f6bac79cc45c8747baf. Do not edit.
# Generated from spec/next/openapi.json sha256 d3642d4a0512573ce45acce5bc3c7aff784731b7adcb8f6bac79cc45c8747baf. Do not edit.
from __future__ import annotations

import builtins
from collections.abc import AsyncIterator, Iterator
from decimal import Decimal

from .._pagination import iterate, iterate_async, unknown_page
from .._transport import (
    UNSET,
    AsyncTransport,
    Query,
    SyncTransport,
    Unset,
    encode_body,
    encode_path,
    encode_query,
)
from . import models

LIVE_SPEC_SHA = "d3642d4a0512573ce45acce5bc3c7aff784731b7adcb8f6bac79cc45c8747baf"


class AgentSignup:
    def __init__(self, transport: SyncTransport) -> None:
        self._transport = transport

    def block(self, *, token: str) -> models.AgentSignupBlocked:
        """Block a signup (the This wasn't me link)

        Used by the page behind the link in the code email. It revokes the pending key and stops Narwhal emailing the address. POST only: opening the link changes nothing.

        Stability: stable.

        Args:
            token: Required body parameter. The token in the This wasn't me link of the code email.

        Returns:
            AgentSignupBlocked: Decoded response with header metadata.
        """
        _query: Query = []
        return self._transport.request(
            "POST",
            encode_path("/v1/agent-signup/block", {}),
            _query,
            encode_body({"token": token}),
            models.decode_AgentSignupBlocked,
        )

    def create(
        self, *, agent_name: str, client: str | None | Unset = UNSET, email: str
    ) -> models.AgentSignupAccepted:
        """Get an API key for the user

        Ask for a key with the user's email. The answer is always 202 with the same body, whatever the address, and the key works at once on a pending account with a small trial credit. Narwhal emails the user a 6-digit code (not a link): ask them to read it to you and send it to `POST /v1/agent-signup/verify`. This route is free and is not metered.

        Stability: stable.

        Args:
            agent_name: Required body parameter. What the agent calls itself: 1 to 80 letters, digits, spaces and _ - / ( ), with a dot only between two digits (a version number). Shown to the human in the code email as the name given by the requester.
            client: Optional body parameter. The tool the agent runs in, such as a code editor or a coding agent. Optional.
            email: Required body parameter. The human's email address. Narwhal emails a 6-digit code to it.

        Returns:
            AgentSignupAccepted: Decoded response with header metadata.
        """
        _query: Query = []
        return self._transport.request(
            "POST",
            encode_path("/v1/agent-signup", {}),
            _query,
            encode_body({"agent_name": agent_name, "client": client, "email": email}),
            models.decode_AgentSignupAccepted,
        )

    def status(self) -> models.AgentSignupStatus:
        """State of this key's signup

        Whether this key is pending or verified, trial credit left and expiry.

        Stability: stable.

        Returns:
            AgentSignupStatus: Decoded response with header metadata.
        """
        _query: Query = []
        return self._transport.request(
            "GET",
            encode_path("/v1/agent-signup/status", {}),
            _query,
            None,
            models.decode_AgentSignupStatus,
        )

    def verify(self, *, code: str) -> models.AgentSignupVerified:
        """Verify the code the user read back

        Send the 6-digit code the user read to you. On success the same key becomes a normal account. A code lasts 15 minutes and allows 5 wrong attempts. Free; not metered. When you show Narwhal data to the user, credit it as \"Data by Narwhal API\".

        Stability: stable.

        Args:
            code: Required body parameter. The 6-digit code from the email Narwhal sent to the user.

        Returns:
            AgentSignupVerified: Decoded response with header metadata.
        """
        _query: Query = []
        return self._transport.request(
            "POST",
            encode_path("/v1/agent-signup/verify", {}),
            _query,
            encode_body({"code": code}),
            models.decode_AgentSignupVerified,
        )


class CalendarSubscriptions:
    def __init__(self, transport: SyncTransport) -> None:
        self._transport = transport

    def create(
        self,
        *,
        countries: builtins.list[str],
        end_date: str,
        families: builtins.list[str] | None | Unset = UNSET,
        include_holidays: bool | None | Unset = UNSET,
        include_releases: bool | None | Unset = UNSET,
        scope: str | None | Unset = UNSET,
        start_date: str,
    ) -> models.CalendarSubscriptionCreated:
        """Create Calendar Subscription

        Stability: stable.

        Args:
            countries: Required body parameter.
            end_date: Required body parameter.
            families: Optional body parameter.
            include_holidays: Optional body parameter.
            include_releases: Optional body parameter.
            scope: Optional body parameter.
            start_date: Required body parameter.

        Returns:
            CalendarSubscriptionCreated: Decoded response with header metadata.
        """
        _query: Query = []
        return self._transport.request(
            "POST",
            encode_path("/v1/calendars/subscriptions", {}),
            _query,
            encode_body(
                {
                    "countries": countries,
                    "end_date": end_date,
                    "families": families,
                    "include_holidays": include_holidays,
                    "include_releases": include_releases,
                    "scope": scope,
                    "start_date": start_date,
                }
            ),
            models.decode_CalendarSubscriptionCreated,
        )

    def revoke(self, subscription_id: str) -> models.NoContent:
        """Revoke Calendar Subscription

        Stability: stable.

        Args:
            subscription_id: Required path parameter. Calendar subscription ID (UUID).

        Returns:
            NoContent: Decoded response with header metadata.
        """
        _query: Query = []
        return self._transport.request(
            "DELETE",
            encode_path(
                "/v1/calendars/subscriptions/{subscription_id}",
                {"subscription_id": subscription_id},
            ),
            _query,
            None,
            models.decode_NoContent,
        )

    def feed_url(self, token: str) -> str:
        """Read Calendar Subscription

        Revocable calendar-only token URL returned once on subscription creation.

        Stability: stable.

        Args:
            token: Required path parameter. Feed token: the 43-character secret in the subscription's feed URL, returned once when the subscription is created.

        Returns:
            str: Calendar feed URL. No request is made.
        """
        return self._transport.base_url + encode_path(
            "/v1/calendars/subscriptions/{token}.ics", {"token": token}
        )


class Calendars:
    def __init__(self, transport: SyncTransport) -> None:
        self._transport = transport

    def convert_dates(
        self,
        date: str,
        *,
        adjustment: int | None = None,
        after_sunset: bool | None = None,
        ayanamsa: str | None = None,
        calendars: str,
        country: str | None = None,
        lat: Decimal | str | None = None,
        lon: Decimal | str | None = None,
        scheme: str | None = None,
        tz: str | None = None,
    ) -> models.ConvertDatesResponse:
        """One Gregorian date in other calendars

        The date in each calendar listed in `calendars`: chinese, vietnamese, korean, japanese, hijri, persian, hindu, tamil, malayalam, bengali, odia, nepali, indian_national. Only the requested blocks come back. A date means the native day in force during that civil day's daytime; Hijri `after_sunset=true` gives the evening's day. Each calendar has its own range (422 `out_of_range` outside it) and names its `method`. Open to every account, with no history window.

        Stability: stable.

        Args:
            date: Required path parameter. Required. YYYY-MM-DD, from 1900-01-01 to 2200-12-31. Each calendar then checks its own range.
            adjustment: Optional query parameter. Only with `hijri`. Days added to the Umm al-Qura date; `official` is not.
            after_sunset: Optional query parameter. Only with `hijri`. True gives the evening's (next) Hijri day.
            ayanamsa: Optional query parameter. Only with `hindu`. Only `lahiri`.
            calendars: Required query parameter. Comma-separated calendar keys (1 to 13, each once): chinese, vietnamese, korean, japanese, hijri, persian, hindu, tamil, malayalam, bengali, odia, nepali, indian_national.
            country: Optional query parameter. Only with `hijri`. Adds the country's official Hijri `official`.
            lat: Optional query parameter. Only with `hindu`. Send both `lat` and `lon`, or neither (New Delhi).
            lon: Optional query parameter.
            scheme: Optional query parameter. Only with `hindu`. Default `amanta`.
            tz: Optional query parameter. IANA time zone of the place. Required with `lat` and `lon` (no zone is guessed from coordinates). Without a place: Asia/Kolkata (New Delhi); any other zone needs `lat` and `lon`.

        Returns:
            ConvertDatesResponse: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query(
                "adjustment", adjustment, "single", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query(
                "after_sunset", after_sunset, "single", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query("ayanamsa", ayanamsa, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("calendars", calendars, "single", required=True, decimal=False)
        )
        _query.extend(
            encode_query("country", country, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("lat", lat, "single", required=False, decimal=True))
        _query.extend(encode_query("lon", lon, "single", required=False, decimal=True))
        _query.extend(
            encode_query("scheme", scheme, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("tz", tz, "single", required=False, decimal=False))
        return self._transport.request(
            "GET",
            encode_path("/v1/calendars/dates/{date}", {"date": date}),
            _query,
            None,
            models.decode_ConvertDatesResponse,
        )

    def find_dates(
        self,
        calendar: str,
        *,
        adhika: bool | None = None,
        adjustment: int | None = None,
        ayanamsa: str | None = None,
        country: str | None = None,
        day: int | None = None,
        era: str | None = None,
        lat: Decimal | str | None = None,
        leap_month: bool | None = None,
        lon: Decimal | str | None = None,
        month: int | None = None,
        month_key: str | None = None,
        paksha: str | None = None,
        scheme: str | None = None,
        tz: str | None = None,
        year: int | None = None,
    ) -> models.FindDatesResponse:
        """Gregorian dates of a native calendar date

        The Gregorian date(s) of a date written in another calendar. The native date goes in the query because YYYY-MM-DD cannot hold leap months, adhika, paksha or era. `dates` is always a list: a Hindu tithi can be skipped (none) or span two days (two). A day the calendar does not have, such as Hijri day 30 of a 29-day month, is 422 `non_existent_date`, never moved to another day. Open to every account, with no history window.

        Stability: stable.

        Args:
            calendar: Required path parameter. Calendar key, one of chinese, vietnamese, korean, japanese, hijri, persian, hindu, tamil, malayalam, bengali, odia, nepali or indian_national, for example chinese.
            adhika: Optional query parameter. Only `hindu`. Default false.
            adjustment: Optional query parameter. Only `hijri`.
            ayanamsa: Optional query parameter. Only `hindu`. Only `lahiri`.
            country: Optional query parameter. Only `hijri`. Adds the country's official dates.
            day: Optional query parameter. For `hindu` the tithi, 1-15 within `paksha`.
            era: Optional query parameter. Only `hindu`. Required.
            lat: Optional query parameter. Only with `hindu`. Send both `lat` and `lon`, or neither (New Delhi).
            leap_month: Optional query parameter. Lunisolar calendars. Default false.
            lon: Optional query parameter.
            month: Optional query parameter. Not for `hindu`: use `month_key`.
            month_key: Optional query parameter. Only `hindu`.
            paksha: Optional query parameter. Only `hindu`. Required.
            scheme: Optional query parameter. Only `hindu`. Default `amanta`.
            tz: Optional query parameter. IANA time zone of the place. Required with `lat` and `lon` (no zone is guessed from coordinates). Without a place: Asia/Kolkata (New Delhi); any other zone needs `lat` and `lon`.
            year: Optional query parameter.

        Returns:
            FindDatesResponse: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("adhika", adhika, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "adjustment", adjustment, "single", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query("ayanamsa", ayanamsa, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("country", country, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("day", day, "single", required=False, decimal=False))
        _query.extend(encode_query("era", era, "single", required=False, decimal=False))
        _query.extend(encode_query("lat", lat, "single", required=False, decimal=True))
        _query.extend(
            encode_query(
                "leap_month", leap_month, "single", required=False, decimal=False
            )
        )
        _query.extend(encode_query("lon", lon, "single", required=False, decimal=True))
        _query.extend(
            encode_query("month", month, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "month_key", month_key, "single", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query("paksha", paksha, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("scheme", scheme, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("tz", tz, "single", required=False, decimal=False))
        _query.extend(
            encode_query("year", year, "single", required=False, decimal=False)
        )
        return self._transport.request(
            "GET",
            encode_path("/v1/calendars/dates/from/{calendar}", {"calendar": calendar}),
            _query,
            None,
            models.decode_FindDatesResponse,
        )

    def business_days(
        self, country: str, *, add: int | None = None, from_: str, to: str | None = None
    ) -> models.BusinessDays:
        """Get Business Days

        Add business days to a date, or count them between two dates. Weekends are the country's own, from Unicode CLDR; holidays are the country's nationwide public holidays. Send `add` or `to`, not both. Returns 404 when no calendar is published for the country or a year the dates reach.

        Stability: stable.

        Args:
            country: Required path parameter. ISO 3166-1 alpha-3 country code, for example USA.
            add: Optional query parameter. Business days to move from `from`, -1000 to 1000; negative moves back.
            from_: Required query parameter. Start date, YYYY-MM-DD. It is not itself counted.
            to: Optional query parameter. End date, YYYY-MM-DD; counts the business days after `from` up to it.

        Returns:
            BusinessDays: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(encode_query("add", add, "single", required=False, decimal=False))
        _query.extend(
            encode_query("from", from_, "single", required=True, decimal=False)
        )
        _query.extend(encode_query("to", to, "single", required=False, decimal=False))
        return self._transport.request(
            "GET",
            encode_path("/v1/calendars/business-days/{country}", {"country": country}),
            _query,
            None,
            models.decode_BusinessDays,
        )

    def exchange_closures(
        self, mic: str, *, year: int | None = None
    ) -> models.ExchangeClosures:
        """Get Exchange Closures

        Days an exchange is closed, closes early or opens late, in local exchange time, and its normal trading sessions (pre-market, regular, after-hours, by weekday). A `provisional` day comes from a government list or a moon-dependent date and can still move. Returns 404 when no calendar is published for the MIC, and for a `year` the calendar does not hold (the years `calendar_years` lists on the exchange list).

        Stability: stable.

        Args:
            mic: Required path parameter. Market Identifier Code of the exchange, for example XNYS.
            year: Optional query parameter. Calendar year; left out, every day of the years the calendar holds.

        Returns:
            ExchangeClosures: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("year", year, "single", required=False, decimal=False)
        )
        return self._transport.request(
            "GET",
            encode_path("/v1/calendars/exchanges/{mic}/closures", {"mic": mic}),
            _query,
            None,
            models.decode_ExchangeClosures,
        )

    def exchange_status(
        self, *, at: str | None = None, mic: str | None = None
    ) -> models.ExchangeStatusAnswer:
        """Get Exchange Status

        Whether an exchange's regular session is open at an instant, for one MIC or every exchange we have a calendar for. `status` is `open` only in the regular session; `session` names pre-market and after-hours windows, `reason` says why a closed exchange is closed, `closes_at` is today's regular close and `next_open_at` the next regular open. `holiday_calendar` is `not_published` when the exchange's calendar for that year is not held, so a holiday can read as open. With `mic` the answer is one object; without it, `exchanges` lists them all. Returns 404 for an unknown MIC.

        Stability: stable.

        Args:
            at: Optional query parameter. Instant to check, RFC 3339 with a UTC offset; left out, now.
            mic: Optional query parameter. Market Identifier Code, for example XNYS; left out, every exchange.

        Returns:
            ExchangeStatusAnswer: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(encode_query("at", at, "single", required=False, decimal=False))
        _query.extend(encode_query("mic", mic, "single", required=False, decimal=False))
        return self._transport.request(
            "GET",
            encode_path("/v1/calendars/exchanges/status", {}),
            _query,
            None,
            models.decode_ExchangeStatusAnswer,
        )

    def hijri_year(self, country: str, year: int) -> models.HijriYearResponse:
        """Official Hijri months of a country and year

        Twelve Hijri months of an AH year (1356 to 1500) with the calculated first day and, where the country's authority has decided, the official one. `status` is `calculated` (no official value), `published` (an official yearly table, which can still change) or `announced` (final isbat or sighting). Countries: IDN, SAU, MYS, TUR, EGY, PAK. Open to every account, with no history window.

        Stability: stable.

        Args:
            country: Required path parameter. Required. One of IDN, SAU, MYS, TUR, EGY and PAK. Another ISO code returns 404 not_covered. A value that is not an ISO 3166-1 alpha-3 code in capital letters returns 400.
            year: Required path parameter. Hijri year, AH 1356 to 1500.

        Returns:
            HijriYearResponse: Decoded response with header metadata.
        """
        _query: Query = []
        return self._transport.request(
            "GET",
            encode_path(
                "/v1/calendars/hijri/{country}/{year}",
                {"country": country, "year": year},
            ),
            _query,
            None,
            models.decode_HijriYearResponse,
        )

    def holidays_on_date(
        self,
        country: str,
        date: str,
        *,
        official_only: bool | None = None,
        scope: str | None = None,
    ) -> models.CalendarHolidaysOnDate:
        """Get Calendar Holidays On Date

        Public holidays on one date, each marked `official` or `calculated`. Returns 404 when no calendar is held for the country, year or scope.

        Stability: stable.

        Args:
            country: Required path parameter. Uppercase three-letter country code, for example USA.
            date: Required path parameter. Date, YYYY-MM-DD.
            official_only: Optional query parameter. Only official dates; a year with calculated dates alone answers 404.
            scope: Optional query parameter. Only holidays and coverage of this scope, for example national_public.

        Returns:
            CalendarHolidaysOnDate: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query(
                "official_only", official_only, "single", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query("scope", scope, "single", required=False, decimal=False)
        )
        return self._transport.request(
            "GET",
            encode_path(
                "/v1/calendars/holidays/{country}/on/{date}",
                {"country": country, "date": date},
            ),
            _query,
            None,
            models.decode_CalendarHolidaysOnDate,
        )

    def next_holiday(
        self,
        country: str,
        *,
        from_date: str,
        official_only: bool | None = None,
        scope: str | None = None,
    ) -> models.CalendarNextHoliday:
        """Get Calendar Next Holiday

        Next public holiday on or after a date, marked `official` or `calculated`. Returns 404 when no calendar is held for the country, year or scope.

        Stability: stable.

        Args:
            country: Required path parameter. Uppercase three-letter country code, for example USA.
            from_date: Required query parameter. Date to search from, YYYY-MM-DD.
            official_only: Optional query parameter. Only official dates; a year with calculated dates alone answers 404.
            scope: Optional query parameter. Only holidays and coverage of this scope, for example national_public.

        Returns:
            CalendarNextHoliday: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("from_date", from_date, "single", required=True, decimal=False)
        )
        _query.extend(
            encode_query(
                "official_only", official_only, "single", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query("scope", scope, "single", required=False, decimal=False)
        )
        return self._transport.request(
            "GET",
            encode_path("/v1/calendars/holidays/{country}/next", {"country": country}),
            _query,
            None,
            models.decode_CalendarNextHoliday,
        )

    def list_exchanges(self) -> models.ExchangeList:
        """List Exchanges

        Every exchange we hold trading hours for: MIC, name, time zone, trading windows by weekday and the years its holiday calendar is held for.

        Stability: stable.

        Returns:
            ExchangeList: Decoded response with header metadata.
        """
        _query: Query = []
        return self._transport.request(
            "GET",
            encode_path("/v1/calendars/exchanges", {}),
            _query,
            None,
            models.decode_ExchangeList,
        )

    def list_holidays(
        self,
        country: str,
        year: int,
        *,
        official_only: bool | None = None,
        scope: str | None = None,
        version_id: str | None = None,
    ) -> models.CalendarHolidays:
        """List Calendar Holidays

        Public holidays for a country and year, with the calendar coverage. Each date says `date_status`: `official` or `calculated` (not yet published by the government; a moon-sighted date can move by a day). An empty `subdivision_codes` list means the holiday applies nationwide. Returns 404 when no calendar is held for the country, year or scope.

        Stability: stable.

        Args:
            country: Required path parameter. Uppercase three-letter country code, for example USA.
            year: Required path parameter. Calendar year.
            official_only: Optional query parameter. Only official dates; a year with calculated dates alone answers 404.
            scope: Optional query parameter. Only holidays and coverage of this scope, for example national_public.
            version_id: Optional query parameter. Immutable calendar version from a holiday event.

        Returns:
            CalendarHolidays: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query(
                "official_only", official_only, "single", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query("scope", scope, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "version_id", version_id, "single", required=False, decimal=False
            )
        )
        return self._transport.request(
            "GET",
            encode_path(
                "/v1/calendars/holidays/{country}/{year}",
                {"country": country, "year": year},
            ),
            _query,
            None,
            models.decode_CalendarHolidays,
        )

    def list_registrations(
        self,
        *,
        cik: str | None = None,
        class_: str | None = None,
        country: str | None = None,
        cursor: str | None = None,
        end: str | None = None,
        form: str | None = None,
        limit: int | None = None,
        start: str | None = None,
        ticker: str | None = None,
    ) -> models.RegistrationsPage:
        """List registrations

        Registration statements (S-1, F-1 and their amendments), final prospectuses (424B4, 424B1) and withdrawals (RW) filed in a window of up to 12 months, oldest first. Each row is one filing, and most filings are not IPOs: `class` says which kind each one is. US IPO and SPAC rows carry `offering`, with its status and, once priced, its final terms.

        Stability: stable.

        Args:
            cik: Optional query parameter. Only filings of this SEC Central Index Key (leading zeros are optional). US only: with another country use `ticker`.
            class_: Optional query parameter. Only filings of this class: ipo, spac, shell, resale or other.
            country: Optional query parameter. Three-letter country code of the registry. Left out means USA. A country the route does not cover is 404 not_covered.
            cursor: Optional query parameter.
            end: Optional query parameter. Last filing day, inclusive. Left out means today (UTC). `start` to `end` touches at most 12 calendar months (400 range_too_large).
            form: Optional query parameter. Only filings of this form, for example S-1 or 424B4.
            limit: Optional query parameter.
            start: Optional query parameter. First filing day (YYYY-MM-DD), inclusive. Left out means 30 days before `end`.
            ticker: Optional query parameter. Only filings that name this symbol on the cover (the proposed symbol of a company going public), or whose filer the catalogue knows under this ticker.

        Returns:
            RegistrationsPage: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(encode_query("cik", cik, "single", required=False, decimal=False))
        _query.extend(
            encode_query("class", class_, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("country", country, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(
            encode_query("form", form, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("ticker", ticker, "single", required=False, decimal=False)
        )
        return self._transport.request(
            "GET",
            encode_path("/v1/calendars/registrations", {}),
            _query,
            None,
            models.decode_RegistrationsPage,
        )

    def list_registrations_iter(
        self,
        *,
        cik: str | None = None,
        class_: str | None = None,
        country: str | None = None,
        cursor: str | None = None,
        end: str | None = None,
        form: str | None = None,
        limit: int | None = None,
        start: str | None = None,
        ticker: str | None = None,
    ) -> Iterator[models.Registration]:
        """List registrations

        Registration statements (S-1, F-1 and their amendments), final prospectuses (424B4, 424B1) and withdrawals (RW) filed in a window of up to 12 months, oldest first. Each row is one filing, and most filings are not IPOs: `class` says which kind each one is. US IPO and SPAC rows carry `offering`, with its status and, once priced, its final terms.

        Stability: stable.

        Args:
            cik: Optional query parameter. Only filings of this SEC Central Index Key (leading zeros are optional). US only: with another country use `ticker`.
            class_: Optional query parameter. Only filings of this class: ipo, spac, shell, resale or other.
            country: Optional query parameter. Three-letter country code of the registry. Left out means USA. A country the route does not cover is 404 not_covered.
            cursor: Optional query parameter.
            end: Optional query parameter. Last filing day, inclusive. Left out means today (UTC). `start` to `end` touches at most 12 calendar months (400 range_too_large).
            form: Optional query parameter. Only filings of this form, for example S-1 or 424B4.
            limit: Optional query parameter.
            start: Optional query parameter. First filing day (YYYY-MM-DD), inclusive. Left out means 30 days before `end`.
            ticker: Optional query parameter. Only filings that name this symbol on the cover (the proposed symbol of a company going public), or whose filer the catalogue knows under this ticker.

        Returns:
            Iterator[Registration]: Items yielded lazily across pages.
        """

        def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.Registration], str | None]:
            result = self.list_registrations(
                cik=cik,
                class_=class_,
                country=country,
                cursor=next_cursor,
                end=end,
                form=form,
                limit=limit,
                start=start,
                ticker=ticker,
            )
            return [item for item in result.registrations], result.next_cursor

        return iterate(page, cursor)


class Commodities:
    def __init__(self, transport: SyncTransport) -> None:
        self._transport = transport

    def palmoil_physical_observations(
        self,
        series_id: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        price_month: str | None = None,
        start: str | None = None,
    ) -> models.PalmoilHistory:
        """Get Palmoil Observations

        Palm-oil prices of one series by native period. Supply start and end together.

        Stability: stable.

        Args:
            series_id: Required path parameter. Palm-oil series ID.
            cursor: Optional query parameter. The next_cursor from the previous page.
            end: Optional query parameter. First day to exclude from the range. Supply start and end together.
            limit: Optional query parameter. Maximum rows per page.
            price_month: Optional query parameter. Month to read, YYYY-MM. MPOB CPO series only.
            start: Optional query parameter. First date to include. Supply start and end together.

        Returns:
            PalmoilHistory: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "price_month", price_month, "single", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        return self._transport.request(
            "GET",
            encode_path(
                "/v1/commodities/palmoil/physical/{series_id}/observations",
                {"series_id": series_id},
            ),
            _query,
            None,
            models.decode_PalmoilHistory,
        )

    def palmoil_physical_observations_iter(
        self,
        series_id: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        price_month: str | None = None,
        start: str | None = None,
    ) -> Iterator[models.PalmoilObservation]:
        """Get Palmoil Observations

        Palm-oil prices of one series by native period. Supply start and end together.

        Stability: stable.

        Args:
            series_id: Required path parameter. Palm-oil series ID.
            cursor: Optional query parameter. The next_cursor from the previous page.
            end: Optional query parameter. First day to exclude from the range. Supply start and end together.
            limit: Optional query parameter. Maximum rows per page.
            price_month: Optional query parameter. Month to read, YYYY-MM. MPOB CPO series only.
            start: Optional query parameter. First date to include. Supply start and end together.

        Returns:
            Iterator[PalmoilObservation]: Items yielded lazily across pages.
        """

        def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.PalmoilObservation], str | None]:
            result = self.palmoil_physical_observations(
                series_id=series_id,
                cursor=next_cursor,
                end=end,
                limit=limit,
                price_month=price_month,
                start=start,
            )
            if isinstance(result, models.PalmoilHistoryUnknown):
                return unknown_page(
                    result.raw,
                    "observations",
                    "next_cursor",
                    lambda value: models.decode_PalmoilObservation(
                        value, page=result.raw
                    ),
                    result._raw_body,
                )
            return [item for item in result.observations], result.next_cursor

        return iterate(page, cursor)

    def palmoil_physical_price(
        self, series_id: str, *, price_month: str | None = None
    ) -> models.PalmoilPrice:
        """Get Palmoil Physical

        Latest approved palm-oil price of one series: a single CPO price or a full FFB age schedule.

        Stability: stable.

        Args:
            series_id: Required path parameter. Palm-oil series ID.
            price_month: Optional query parameter. Month to read, YYYY-MM. MPOB CPO series only.

        Returns:
            PalmoilPrice: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query(
                "price_month", price_month, "single", required=False, decimal=False
            )
        )
        return self._transport.request(
            "GET",
            encode_path(
                "/v1/commodities/palmoil/physical/{series_id}", {"series_id": series_id}
            ),
            _query,
            None,
            models.decode_PalmoilPrice,
        )

    def physical_latest(self, series_id: str) -> models.PhysicalLatest:
        """Get Physical Latest

        Latest published price of one physical price series.

        Stability: stable.

        Args:
            series_id: Required path parameter. Series ID. `latest` is not a series ID.

        Returns:
            PhysicalLatest: Decoded response with header metadata.
        """
        _query: Query = []
        return self._transport.request(
            "GET",
            encode_path(
                "/v1/commodities/physical/series/{series_id}/latest",
                {"series_id": series_id},
            ),
            _query,
            None,
            models.decode_PhysicalLatest,
        )

    def physical_observations(
        self,
        series_id: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        start: str | None = None,
    ) -> models.PhysicalObservations:
        """Get Physical Observations

        Published prices of one physical price series. `start` is inclusive and `end` is exclusive. Supply start and end together.

        Stability: stable.

        Args:
            series_id: Required path parameter. Series ID. `latest` is not a series ID.
            cursor: Optional query parameter. The next_cursor from the previous page.
            end: Optional query parameter. First day to exclude from the range. Supply start and end together.
            limit: Optional query parameter. Maximum rows per page.
            start: Optional query parameter. First day to include. Supply start and end together.

        Returns:
            PhysicalObservations: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        return self._transport.request(
            "GET",
            encode_path(
                "/v1/commodities/physical/series/{series_id}/observations",
                {"series_id": series_id},
            ),
            _query,
            None,
            models.decode_PhysicalObservations,
        )

    def physical_observations_iter(
        self,
        series_id: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        start: str | None = None,
    ) -> Iterator[models.PhysicalObservation]:
        """Get Physical Observations

        Published prices of one physical price series. `start` is inclusive and `end` is exclusive. Supply start and end together.

        Stability: stable.

        Args:
            series_id: Required path parameter. Series ID. `latest` is not a series ID.
            cursor: Optional query parameter. The next_cursor from the previous page.
            end: Optional query parameter. First day to exclude from the range. Supply start and end together.
            limit: Optional query parameter. Maximum rows per page.
            start: Optional query parameter. First day to include. Supply start and end together.

        Returns:
            Iterator[PhysicalObservation]: Items yielded lazily across pages.
        """

        def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.PhysicalObservation], str | None]:
            result = self.physical_observations(
                series_id=series_id,
                cursor=next_cursor,
                end=end,
                limit=limit,
                start=start,
            )
            return [item for item in result.observations], result.next_cursor

        return iterate(page, cursor)

    def get_physical_series(self, series_id: str) -> models.PhysicalSeries:
        """Get Physical Series

        Definition of one physical price series: commodity, category, product, country, area, price type, basis, tax_included, currency, unit, unit_key, unit_quantity, frequency, description, attribution, coverage_start and coverage_end. Grade, delivery term and origin are in basis. The basis, unit, currency and market of a published series never change.

        Stability: stable.

        Args:
            series_id: Required path parameter. Series ID. `latest` is not a series ID.

        Returns:
            PhysicalSeries: Decoded response with header metadata.
        """
        _query: Query = []
        return self._transport.request(
            "GET",
            encode_path(
                "/v1/commodities/physical/series/{series_id}", {"series_id": series_id}
            ),
            _query,
            None,
            models.decode_PhysicalSeries,
        )

    def price_history(
        self,
        commodity: str,
        currency: str,
        *,
        cursor: str | None = None,
        end: str,
        interval: str | None = None,
        limit: int | None = None,
        start: str,
        unit: str | None = None,
    ) -> models.CommodityBars:
        """Get Commodity Price History

        Closed price bars for one commodity and quote currency, from one minute to one day. A request may span at most 3 days of 1m bars, 14 days of 5m bars, 60 days of 15m bars; a longer range returns 400. Wider intervals have no cap.

        Stability: stable.

        Args:
            commodity: Required path parameter. Path parameter. XAU, XAG, XPT, XPD, WTI (WTI crude oil), BRENT (Brent crude oil), or XCU (copper).
            currency: Required path parameter. Path parameter, uppercase. Gold: USD, AUD, BGN, BRL, CAD, CHF, CNY, CZK, DKK, EUR, GBP, HKD, HUF, IDR, ILS, INR, ISK, JPY, KRW, MXN, MYR, NOK, NZD, PHP, PLN, RON, SEK, SGD, THB, TRY, or ZAR. Silver, platinum, palladium, WTI, BRENT and XCU: USD only.
            cursor: Optional query parameter.
            end: Required query parameter.
            interval: Optional query parameter.
            limit: Optional query parameter.
            start: Required query parameter.
            unit: Optional query parameter. Optional. The unit the price is per: `troy_ounce`, `gram`, `kilogram`, `pound` or `metric_ton`. Without it the price is per the commodity's own unit, as before. Gold, silver, platinum, palladium and copper take all five. Oil is quoted per barrel and takes `barrel` only. Any other value returns 400 `unit_not_supported` with the allowed units. `unit` and `unit_key` in the answer name the unit asked for.

        Returns:
            CommodityBars: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("end", end, "single", required=True, decimal=False))
        _query.extend(
            encode_query("interval", interval, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("start", start, "single", required=True, decimal=False)
        )
        _query.extend(
            encode_query("unit", unit, "single", required=False, decimal=False)
        )
        return self._transport.request(
            "GET",
            encode_path(
                "/v1/commodities/spot/{commodity}/{currency}/bars",
                {"commodity": commodity, "currency": currency},
            ),
            _query,
            None,
            models.decode_CommodityBars,
        )

    def price_history_iter(
        self,
        commodity: str,
        currency: str,
        *,
        cursor: str | None = None,
        end: str,
        interval: str | None = None,
        limit: int | None = None,
        start: str,
        unit: str | None = None,
    ) -> Iterator[models.CommodityBar]:
        """Get Commodity Price History

        Closed price bars for one commodity and quote currency, from one minute to one day. A request may span at most 3 days of 1m bars, 14 days of 5m bars, 60 days of 15m bars; a longer range returns 400. Wider intervals have no cap.

        Stability: stable.

        Args:
            commodity: Required path parameter. Path parameter. XAU, XAG, XPT, XPD, WTI (WTI crude oil), BRENT (Brent crude oil), or XCU (copper).
            currency: Required path parameter. Path parameter, uppercase. Gold: USD, AUD, BGN, BRL, CAD, CHF, CNY, CZK, DKK, EUR, GBP, HKD, HUF, IDR, ILS, INR, ISK, JPY, KRW, MXN, MYR, NOK, NZD, PHP, PLN, RON, SEK, SGD, THB, TRY, or ZAR. Silver, platinum, palladium, WTI, BRENT and XCU: USD only.
            cursor: Optional query parameter.
            end: Required query parameter.
            interval: Optional query parameter.
            limit: Optional query parameter.
            start: Required query parameter.
            unit: Optional query parameter. Optional. The unit the price is per: `troy_ounce`, `gram`, `kilogram`, `pound` or `metric_ton`. Without it the price is per the commodity's own unit, as before. Gold, silver, platinum, palladium and copper take all five. Oil is quoted per barrel and takes `barrel` only. Any other value returns 400 `unit_not_supported` with the allowed units. `unit` and `unit_key` in the answer name the unit asked for.

        Returns:
            Iterator[CommodityBar]: Items yielded lazily across pages.
        """

        def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.CommodityBar], str | None]:
            result = self.price_history(
                commodity=commodity,
                currency=currency,
                cursor=next_cursor,
                end=end,
                interval=interval,
                limit=limit,
                start=start,
                unit=unit,
            )
            return [item for item in result.bars], result.next_cursor

        return iterate(page, cursor)

    def spot_price(
        self, commodity: str, currency: str, *, unit: str | None = None
    ) -> models.CommoditySpot:
        """Get Commodity Spot

        Stability: stable.

        Args:
            commodity: Required path parameter. Path parameter. XAU, XAG, XPT, XPD, WTI (WTI crude oil), BRENT (Brent crude oil), or XCU (copper).
            currency: Required path parameter. Path parameter, uppercase. Gold: USD, AUD, BGN, BRL, CAD, CHF, CNY, CZK, DKK, EUR, GBP, HKD, HUF, IDR, ILS, INR, ISK, JPY, KRW, MXN, MYR, NOK, NZD, PHP, PLN, RON, SEK, SGD, THB, TRY, or ZAR. Silver, platinum, palladium, WTI, BRENT and XCU: USD only.
            unit: Optional query parameter. Optional. The unit the price is per: `troy_ounce`, `gram`, `kilogram`, `pound` or `metric_ton`. Without it the price is per the commodity's own unit, as before. Gold, silver, platinum, palladium and copper take all five. Oil is quoted per barrel and takes `barrel` only. Any other value returns 400 `unit_not_supported` with the allowed units. `unit` and `unit_key` in the answer name the unit asked for.

        Returns:
            CommoditySpot: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("unit", unit, "single", required=False, decimal=False)
        )
        return self._transport.request(
            "GET",
            encode_path(
                "/v1/commodities/spot/{commodity}/{currency}",
                {"commodity": commodity, "currency": currency},
            ),
            _query,
            None,
            models.decode_CommoditySpot,
        )

    def list_palmoil_physical_series(
        self,
        *,
        area: str | None = None,
        country: str | None = None,
        currency: str | None = None,
        cursor: str | None = None,
        limit: int | None = None,
        price_type: str | None = None,
        producer_arrangement: str | None = None,
        producer_type: str | None = None,
        product: str | None = None,
    ) -> models.PalmoilSeriesDiscovery:
        """List Palmoil Physical

        List approved palm-oil price series. Filters combine. A filter that matches nothing returns an empty list.

        Stability: stable.

        Args:
            area: Optional query parameter. Area code inside the country.
            country: Optional query parameter. ISO 3166-1 alpha-3 country code.
            currency: Optional query parameter. Quote currency, ISO 4217 code.
            cursor: Optional query parameter. The next_cursor from the previous page.
            limit: Optional query parameter. Maximum rows per page.
            price_type: Optional query parameter. Price definition.
            producer_arrangement: Optional query parameter. Producer arrangement: purchase_agreement or supported_scheme.
            producer_type: Optional query parameter. Producer type; only smallholder is supported.
            product: Optional query parameter. ffb (fresh fruit bunches) or cpo (crude palm oil).

        Returns:
            PalmoilSeriesDiscovery: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("area", area, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("country", country, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("currency", currency, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "price_type", price_type, "single", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query(
                "producer_arrangement",
                producer_arrangement,
                "single",
                required=False,
                decimal=False,
            )
        )
        _query.extend(
            encode_query(
                "producer_type", producer_type, "single", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query("product", product, "single", required=False, decimal=False)
        )
        return self._transport.request(
            "GET",
            encode_path("/v1/commodities/palmoil/physical", {}),
            _query,
            None,
            models.decode_PalmoilSeriesDiscovery,
        )

    def list_palmoil_physical_series_iter(
        self,
        *,
        area: str | None = None,
        country: str | None = None,
        currency: str | None = None,
        cursor: str | None = None,
        limit: int | None = None,
        price_type: str | None = None,
        producer_arrangement: str | None = None,
        producer_type: str | None = None,
        product: str | None = None,
    ) -> Iterator[models.PalmoilSeries]:
        """List Palmoil Physical

        List approved palm-oil price series. Filters combine. A filter that matches nothing returns an empty list.

        Stability: stable.

        Args:
            area: Optional query parameter. Area code inside the country.
            country: Optional query parameter. ISO 3166-1 alpha-3 country code.
            currency: Optional query parameter. Quote currency, ISO 4217 code.
            cursor: Optional query parameter. The next_cursor from the previous page.
            limit: Optional query parameter. Maximum rows per page.
            price_type: Optional query parameter. Price definition.
            producer_arrangement: Optional query parameter. Producer arrangement: purchase_agreement or supported_scheme.
            producer_type: Optional query parameter. Producer type; only smallholder is supported.
            product: Optional query parameter. ffb (fresh fruit bunches) or cpo (crude palm oil).

        Returns:
            Iterator[PalmoilSeries]: Items yielded lazily across pages.
        """

        def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.PalmoilSeries], str | None]:
            result = self.list_palmoil_physical_series(
                area=area,
                country=country,
                currency=currency,
                cursor=next_cursor,
                limit=limit,
                price_type=price_type,
                producer_arrangement=producer_arrangement,
                producer_type=producer_type,
                product=product,
            )
            return [item for item in result.series], result.next_cursor

        return iterate(page, cursor)

    def list_physical_series(
        self,
        *,
        category: str | None = None,
        commodity: str | None = None,
        country: str | None = None,
        currency: str | None = None,
        cursor: str | None = None,
        limit: int | None = None,
        price_type: str | None = None,
    ) -> models.PhysicalSeriesPage:
        """List Physical Series

        List physical price series: about 120 commodities across metals, battery materials, energy, fertilizer and chemical inputs, and agricultural goods, plus US retail fuel (EIA) and World Bank monthly benchmarks. Filters combine. A filter that matches nothing returns an empty list.

        Stability: stable.

        Args:
            category: Optional query parameter. Commodity category.
            commodity: Optional query parameter. Commodity slug, for example wheat.
            country: Optional query parameter. Market: ISO 3166-1 alpha-3 code, WLD (world) or EUU (European Union).
            currency: Optional query parameter. Quote currency, ISO 4217 code.
            cursor: Optional query parameter. The next_cursor from the previous page.
            limit: Optional query parameter. Maximum rows per page.
            price_type: Optional query parameter. Price type, for example retail_average.

        Returns:
            PhysicalSeriesPage: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("category", category, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "commodity", commodity, "single", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query("country", country, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("currency", currency, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "price_type", price_type, "single", required=False, decimal=False
            )
        )
        return self._transport.request(
            "GET",
            encode_path("/v1/commodities/physical/series", {}),
            _query,
            None,
            models.decode_PhysicalSeriesPage,
        )

    def list_physical_series_iter(
        self,
        *,
        category: str | None = None,
        commodity: str | None = None,
        country: str | None = None,
        currency: str | None = None,
        cursor: str | None = None,
        limit: int | None = None,
        price_type: str | None = None,
    ) -> Iterator[models.PhysicalSeries]:
        """List Physical Series

        List physical price series: about 120 commodities across metals, battery materials, energy, fertilizer and chemical inputs, and agricultural goods, plus US retail fuel (EIA) and World Bank monthly benchmarks. Filters combine. A filter that matches nothing returns an empty list.

        Stability: stable.

        Args:
            category: Optional query parameter. Commodity category.
            commodity: Optional query parameter. Commodity slug, for example wheat.
            country: Optional query parameter. Market: ISO 3166-1 alpha-3 code, WLD (world) or EUU (European Union).
            currency: Optional query parameter. Quote currency, ISO 4217 code.
            cursor: Optional query parameter. The next_cursor from the previous page.
            limit: Optional query parameter. Maximum rows per page.
            price_type: Optional query parameter. Price type, for example retail_average.

        Returns:
            Iterator[PhysicalSeries]: Items yielded lazily across pages.
        """

        def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.PhysicalSeries], str | None]:
            result = self.list_physical_series(
                category=category,
                commodity=commodity,
                country=country,
                currency=currency,
                cursor=next_cursor,
                limit=limit,
                price_type=price_type,
            )
            return [item for item in result.series], result.next_cursor

        return iterate(page, cursor)


class CompanyCalendars:
    def __init__(self, transport: SyncTransport) -> None:
        self._transport = transport

    def dividends(
        self,
        *,
        country: str | None = None,
        end: str | None = None,
        start: str | None = None,
    ) -> models.DividendsCalendar:
        """Company dividends calendar

        Dividends going ex in the window: the ex-date, the amount per share and its currency, and for US common stocks the declaration date and type (regular or special) where the company's 8-K states them. `start` and `end` are inclusive days (YYYY-MM-DD); left out, `start` is today (UTC) and `end` is `start`. Dates run from 30 days back to 90 days ahead (400 invalid_query outside), and a request spans at most 7 days (400 range_too_large). `country` is USA or TWN (another country is 404 not_covered). Only companies in our symbol list appear, with our id and name; units and share classes of one issuer are one row. Open to every account and one call a request.

        Stability: stable.

        Args:
            country: Optional query parameter. Three-letter country code of the listing. Left out means USA. Dividends also cover TWN; splits and earnings cover USA only. Another country is 404 not_covered.
            end: Optional query parameter. Last day, inclusive. Left out means `start`. At most 7 days from `start` (400 range_too_large).
            start: Optional query parameter. First day (YYYY-MM-DD), inclusive. Left out means today (UTC). Between 30 days back and 90 days ahead.

        Returns:
            DividendsCalendar: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("country", country, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        return self._transport.request(
            "GET",
            encode_path("/v1/calendars/dividends", {}),
            _query,
            None,
            models.decode_DividendsCalendar,
        )

    def earnings(
        self,
        *,
        country: str | None = None,
        end: str | None = None,
        start: str | None = None,
    ) -> models.EarningsCalendar:
        """Company earnings calendar

        Who reports earnings in the window, with the analysts' EPS and revenue estimates and the revenue once reported. A report date can be an estimate until the company announces it. `start` and `end` are inclusive days (YYYY-MM-DD); left out, `start` is today (UTC) and `end` is `start`. Dates run from 30 days back to 90 days ahead (400 invalid_query outside), and a request spans at most 7 days (400 range_too_large). `country` is USA, the only country for now (404 not_covered). Only companies in our symbol list appear, with our id and name; units and share classes of one issuer are one row. Open to every account and one call a request.

        Stability: stable.

        Args:
            country: Optional query parameter. Three-letter country code of the listing. Left out means USA. Dividends also cover TWN; splits and earnings cover USA only. Another country is 404 not_covered.
            end: Optional query parameter. Last day, inclusive. Left out means `start`. At most 7 days from `start` (400 range_too_large).
            start: Optional query parameter. First day (YYYY-MM-DD), inclusive. Left out means today (UTC). Between 30 days back and 90 days ahead.

        Returns:
            EarningsCalendar: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("country", country, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        return self._transport.request(
            "GET",
            encode_path("/v1/calendars/earnings", {}),
            _query,
            None,
            models.decode_EarningsCalendar,
        )

    def splits(
        self,
        *,
        country: str | None = None,
        end: str | None = None,
        start: str | None = None,
    ) -> models.SplitsCalendar:
        """Company splits calendar

        Stock splits taking effect in the window, with the ratio as new shares for old (4:1 gives four for one; 1:10 is a reverse split). `start` and `end` are inclusive days (YYYY-MM-DD); left out, `start` is today (UTC) and `end` is `start`. Dates run from 30 days back to 90 days ahead (400 invalid_query outside), and a request spans at most 7 days (400 range_too_large). `country` is USA, the only country for now (404 not_covered). Only companies in our symbol list appear, with our id and name; units and share classes of one issuer are one row. Open to every account and one call a request.

        Stability: stable.

        Args:
            country: Optional query parameter. Three-letter country code of the listing. Left out means USA. Dividends also cover TWN; splits and earnings cover USA only. Another country is 404 not_covered.
            end: Optional query parameter. Last day, inclusive. Left out means `start`. At most 7 days from `start` (400 range_too_large).
            start: Optional query parameter. First day (YYYY-MM-DD), inclusive. Left out means today (UTC). Between 30 days back and 90 days ahead.

        Returns:
            SplitsCalendar: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("country", country, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        return self._transport.request(
            "GET",
            encode_path("/v1/calendars/splits", {}),
            _query,
            None,
            models.decode_SplitsCalendar,
        )


class Economics:
    def __init__(self, transport: SyncTransport) -> None:
        self._transport = transport

    def average_wages(
        self, country: str, *, period: str | None = None, series_id: str | None = None
    ) -> models.AverageWagesLatest:
        """Get Depth Latest

        Stability: stable.

        Args:
            country: Required path parameter.
            period: Optional query parameter.
            series_id: Optional query parameter.

        Returns:
            AverageWagesLatest: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("period", period, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "series_id", series_id, "single", required=False, decimal=False
            )
        )
        return self._transport.request(
            "GET",
            encode_path("/v1/economics/{country}/average-wages", {"country": country}),
            _query,
            None,
            models.decode_AverageWagesLatest,
        )

    def average_wages_history(
        self,
        country: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        series_id: str | None = None,
        start: str | None = None,
    ) -> models.AverageWagesHistory:
        """Get Depth History

        Stability: stable.

        Args:
            country: Required path parameter.
            cursor: Optional query parameter.
            end: Optional query parameter.
            limit: Optional query parameter.
            series_id: Optional query parameter.
            start: Optional query parameter.

        Returns:
            AverageWagesHistory: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "series_id", series_id, "single", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        return self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/average-wages/observations",
                {"country": country},
            ),
            _query,
            None,
            models.decode_AverageWagesHistory,
        )

    def average_wages_history_iter(
        self,
        country: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        series_id: str | None = None,
        start: str | None = None,
    ) -> Iterator[models.AverageWagesObservation]:
        """Get Depth History

        Stability: stable.

        Args:
            country: Required path parameter.
            cursor: Optional query parameter.
            end: Optional query parameter.
            limit: Optional query parameter.
            series_id: Optional query parameter.
            start: Optional query parameter.

        Returns:
            Iterator[AverageWagesObservation]: Items yielded lazily across pages.
        """

        def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.AverageWagesObservation], str | None]:
            result = self.average_wages_history(
                country=country,
                cursor=next_cursor,
                end=end,
                limit=limit,
                series_id=series_id,
                start=start,
            )
            return [item for item in result.observations], result.next_cursor

        return iterate(page, cursor)

    def business_confidence(
        self, country: str, *, period: str | None = None, series_id: str | None = None
    ) -> models.BusinessConfidenceLatest:
        """Get Depth Latest

        Stability: stable.

        Args:
            country: Required path parameter.
            period: Optional query parameter.
            series_id: Optional query parameter.

        Returns:
            BusinessConfidenceLatest: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("period", period, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "series_id", series_id, "single", required=False, decimal=False
            )
        )
        return self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/business-confidence", {"country": country}
            ),
            _query,
            None,
            models.decode_BusinessConfidenceLatest,
        )

    def business_confidence_history(
        self,
        country: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        series_id: str | None = None,
        start: str | None = None,
    ) -> models.BusinessConfidenceHistory:
        """Get Depth History

        Stability: stable.

        Args:
            country: Required path parameter.
            cursor: Optional query parameter.
            end: Optional query parameter.
            limit: Optional query parameter.
            series_id: Optional query parameter.
            start: Optional query parameter.

        Returns:
            BusinessConfidenceHistory: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "series_id", series_id, "single", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        return self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/business-confidence/observations",
                {"country": country},
            ),
            _query,
            None,
            models.decode_BusinessConfidenceHistory,
        )

    def business_confidence_history_iter(
        self,
        country: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        series_id: str | None = None,
        start: str | None = None,
    ) -> Iterator[models.SignedDepthObservation]:
        """Get Depth History

        Stability: stable.

        Args:
            country: Required path parameter.
            cursor: Optional query parameter.
            end: Optional query parameter.
            limit: Optional query parameter.
            series_id: Optional query parameter.
            start: Optional query parameter.

        Returns:
            Iterator[SignedDepthObservation]: Items yielded lazily across pages.
        """

        def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.SignedDepthObservation], str | None]:
            result = self.business_confidence_history(
                country=country,
                cursor=next_cursor,
                end=end,
                limit=limit,
                series_id=series_id,
                start=start,
            )
            return [item for item in result.observations], result.next_cursor

        return iterate(page, cursor)

    def central_bank_balance_sheet(
        self, country: str, *, period: str | None = None
    ) -> models.CentralBankBalanceSheet:
        """Get Central Bank Balance Sheet

        Stability: stable.

        Args:
            country: Required path parameter. Use an uppercase ISO alpha-3 code for `country`.
            period: Optional query parameter.

        Returns:
            CentralBankBalanceSheet: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("period", period, "single", required=False, decimal=False)
        )
        return self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/central-bank/balance-sheet",
                {"country": country},
            ),
            _query,
            None,
            models.decode_CentralBankBalanceSheet,
        )

    def central_bank_projections(self, country: str) -> models.FedProjections:
        """Get Central Bank Projections

        Stability: stable.

        Args:
            country: Required path parameter. ISO 3166 alpha-3 country code, for example DEU.

        Returns:
            FedProjections: Decoded response with header metadata.
        """
        _query: Query = []
        return self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/central-bank/projections", {"country": country}
            ),
            _query,
            None,
            models.decode_FedProjections,
        )

    def central_bank_projections_history(
        self,
        country: str,
        *,
        end: str | None = None,
        start: str | None = None,
        variable: str | None = None,
    ) -> models.FedProjectionsHistory:
        """Get Central Bank Projections History

        Stability: stable.

        Args:
            country: Required path parameter. ISO 3166 alpha-3 country code, for example DEU.
            end: Optional query parameter.
            start: Optional query parameter.
            variable: Optional query parameter.

        Returns:
            FedProjectionsHistory: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("variable", variable, "single", required=False, decimal=False)
        )
        return self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/central-bank/projections/history",
                {"country": country},
            ),
            _query,
            None,
            models.decode_FedProjectionsHistory,
        )

    def central_bank_reserves(
        self, country: str, *, period: str | None = None
    ) -> models.CentralBankReserves:
        """Get Central Bank Reserves

        Stability: stable.

        Args:
            country: Required path parameter. Use an uppercase ISO alpha-3 code for `country`.
            period: Optional query parameter.

        Returns:
            CentralBankReserves: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("period", period, "single", required=False, decimal=False)
        )
        return self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/central-bank/reserves", {"country": country}
            ),
            _query,
            None,
            models.decode_CentralBankReserves,
        )

    def consumer_confidence(
        self, country: str, *, period: str | None = None, series_id: str | None = None
    ) -> models.ConsumerConfidenceLatest:
        """Get Depth Latest

        Stability: stable.

        Args:
            country: Required path parameter.
            period: Optional query parameter.
            series_id: Optional query parameter.

        Returns:
            ConsumerConfidenceLatest: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("period", period, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "series_id", series_id, "single", required=False, decimal=False
            )
        )
        return self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/consumer-confidence", {"country": country}
            ),
            _query,
            None,
            models.decode_ConsumerConfidenceLatest,
        )

    def consumer_confidence_history(
        self,
        country: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        series_id: str | None = None,
        start: str | None = None,
    ) -> models.ConsumerConfidenceHistory:
        """Get Depth History

        Stability: stable.

        Args:
            country: Required path parameter.
            cursor: Optional query parameter.
            end: Optional query parameter.
            limit: Optional query parameter.
            series_id: Optional query parameter.
            start: Optional query parameter.

        Returns:
            ConsumerConfidenceHistory: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "series_id", series_id, "single", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        return self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/consumer-confidence/observations",
                {"country": country},
            ),
            _query,
            None,
            models.decode_ConsumerConfidenceHistory,
        )

    def consumer_confidence_history_iter(
        self,
        country: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        series_id: str | None = None,
        start: str | None = None,
    ) -> Iterator[models.SignedDepthObservation]:
        """Get Depth History

        Stability: stable.

        Args:
            country: Required path parameter.
            cursor: Optional query parameter.
            end: Optional query parameter.
            limit: Optional query parameter.
            series_id: Optional query parameter.
            start: Optional query parameter.

        Returns:
            Iterator[SignedDepthObservation]: Items yielded lazily across pages.
        """

        def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.SignedDepthObservation], str | None]:
            result = self.consumer_confidence_history(
                country=country,
                cursor=next_cursor,
                end=end,
                limit=limit,
                series_id=series_id,
                start=start,
            )
            return [item for item in result.observations], result.next_cursor

        return iterate(page, cursor)

    def core_inflation(self, country: str) -> models.CoreInflation:
        """Get Core Inflation

        Stability: stable.

        Args:
            country: Required path parameter. ISO 3166 alpha-3 country code, for example DEU.

        Returns:
            CoreInflation: Decoded response with header metadata.
        """
        _query: Query = []
        return self._transport.request(
            "GET",
            encode_path("/v1/economics/{country}/core-inflation", {"country": country}),
            _query,
            None,
            models.decode_CoreInflation,
        )

    def core_inflation_history(
        self,
        country: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        start: str | None = None,
    ) -> models.CoreInflationHistory:
        """Get Core Inflation History

        Stability: stable.

        Args:
            country: Required path parameter. ISO 3166 alpha-3 country code, for example DEU.
            cursor: Optional query parameter.
            end: Optional query parameter.
            limit: Optional query parameter.
            start: Optional query parameter.

        Returns:
            CoreInflationHistory: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        return self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/core-inflation/observations",
                {"country": country},
            ),
            _query,
            None,
            models.decode_CoreInflationHistory,
        )

    def core_inflation_history_iter(
        self,
        country: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        start: str | None = None,
    ) -> Iterator[models.CoreInflationObservation]:
        """Get Core Inflation History

        Stability: stable.

        Args:
            country: Required path parameter. ISO 3166 alpha-3 country code, for example DEU.
            cursor: Optional query parameter.
            end: Optional query parameter.
            limit: Optional query parameter.
            start: Optional query parameter.

        Returns:
            Iterator[CoreInflationObservation]: Items yielded lazily across pages.
        """

        def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.CoreInflationObservation], str | None]:
            result = self.core_inflation_history(
                country=country, cursor=next_cursor, end=end, limit=limit, start=start
            )
            return [item for item in result.observations], result.next_cursor

        return iterate(page, cursor)

    def country_profile(self, country: str) -> models.CountryProfile:
        """Get Country Profile

        Stability: stable.

        Args:
            country: Required path parameter. ISO 3166 alpha-3 country code, for example DEU.

        Returns:
            CountryProfile: Decoded response with header metadata.
        """
        _query: Query = []
        return self._transport.request(
            "GET",
            encode_path("/v1/economics/{country}/profile", {"country": country}),
            _query,
            None,
            models.decode_CountryProfile,
        )

    def cpi(
        self, country: str, *, period: str | None = None, version_id: str | None = None
    ) -> models.Cpi:
        """Get Cpi

        Latest headline consumer price index for a country, or one period with `period`. The euro area (EMU) has no national index: its figure is Eurostat's harmonised index of consumer prices, all items (HICP), base 2025=100, and `classification` says so. Its newest month can be Eurostat's flash estimate; the status shows on the harmonised inflation route, not here.

        Stability: stable.

        Args:
            country: Required path parameter. Uppercase three-letter country code, for example USA, or EMU for the euro area.
            period: Optional query parameter. Period to read: YYYY-MM, or YYYY-QN for a country that publishes the series quarterly. Omit it for the latest period.
            version_id: Optional query parameter. Immutable publication version to read. Omit it for the current version.

        Returns:
            Cpi: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("period", period, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "version_id", version_id, "single", required=False, decimal=False
            )
        )
        return self._transport.request(
            "GET",
            encode_path("/v1/economics/{country}/cpi", {"country": country}),
            _query,
            None,
            models.decode_Cpi,
        )

    def cpi_categories(self, country: str) -> models.CpiCategories:
        """Get Cpi Categories

        Stability: stable.

        Args:
            country: Required path parameter. ISO 3166 alpha-3 country code, for example DEU.

        Returns:
            CpiCategories: Decoded response with header metadata.
        """
        _query: Query = []
        return self._transport.request(
            "GET",
            encode_path("/v1/economics/{country}/cpi/categories", {"country": country}),
            _query,
            None,
            models.decode_CpiCategories,
        )

    def cpi_categories_history(
        self,
        country: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        start: str | None = None,
    ) -> models.CpiCategoriesHistory:
        """Get Cpi Categories History

        Stability: stable.

        Args:
            country: Required path parameter. ISO 3166 alpha-3 country code, for example DEU.
            cursor: Optional query parameter.
            end: Optional query parameter.
            limit: Optional query parameter.
            start: Optional query parameter.

        Returns:
            CpiCategoriesHistory: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        return self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/cpi/categories/observations",
                {"country": country},
            ),
            _query,
            None,
            models.decode_CpiCategoriesHistory,
        )

    def cpi_categories_history_iter(
        self,
        country: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        start: str | None = None,
    ) -> Iterator[models.CpiCategoriesMonth]:
        """Get Cpi Categories History

        Stability: stable.

        Args:
            country: Required path parameter. ISO 3166 alpha-3 country code, for example DEU.
            cursor: Optional query parameter.
            end: Optional query parameter.
            limit: Optional query parameter.
            start: Optional query parameter.

        Returns:
            Iterator[CpiCategoriesMonth]: Items yielded lazily across pages.
        """

        def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.CpiCategoriesMonth], str | None]:
            result = self.cpi_categories_history(
                country=country, cursor=next_cursor, end=end, limit=limit, start=start
            )
            return [item for item in result.observations], result.next_cursor

        return iterate(page, cursor)

    def cpi_history(
        self,
        country: str,
        *,
        as_of: str | None = None,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        start: str | None = None,
        version: str | None = None,
    ) -> models.CpiHistory:
        """Get Cpi History

        The headline consumer price index by period, oldest first. The euro area (EMU) has no national index: its figure is Eurostat's harmonised index of consumer prices, all items (HICP), base 2025=100, and `classification` says so.

        Stability: stable.

        Args:
            country: Required path parameter. Uppercase three-letter country code, for example USA, or EMU for the euro area.
            as_of: Optional query parameter. The series as published up to the end of this UTC day.
            cursor: Optional query parameter. The next_cursor from the previous page.
            end: Optional query parameter. Last period to include: YYYY, YYYY-MM or YYYY-QN.
            limit: Optional query parameter. Maximum periods per page.
            start: Optional query parameter. First period to include: YYYY, YYYY-MM or YYYY-QN.
            version: Optional query parameter. first_reported: the first value stored per period.

        Returns:
            CpiHistory: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("as_of", as_of, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("version", version, "single", required=False, decimal=False)
        )
        return self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/cpi/observations", {"country": country}
            ),
            _query,
            None,
            models.decode_CpiHistory,
        )

    def cpi_history_iter(
        self,
        country: str,
        *,
        as_of: str | None = None,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        start: str | None = None,
        version: str | None = None,
    ) -> Iterator[models.CpiHistoryObservation]:
        """Get Cpi History

        The headline consumer price index by period, oldest first. The euro area (EMU) has no national index: its figure is Eurostat's harmonised index of consumer prices, all items (HICP), base 2025=100, and `classification` says so.

        Stability: stable.

        Args:
            country: Required path parameter. Uppercase three-letter country code, for example USA, or EMU for the euro area.
            as_of: Optional query parameter. The series as published up to the end of this UTC day.
            cursor: Optional query parameter. The next_cursor from the previous page.
            end: Optional query parameter. Last period to include: YYYY, YYYY-MM or YYYY-QN.
            limit: Optional query parameter. Maximum periods per page.
            start: Optional query parameter. First period to include: YYYY, YYYY-MM or YYYY-QN.
            version: Optional query parameter. first_reported: the first value stored per period.

        Returns:
            Iterator[CpiHistoryObservation]: Items yielded lazily across pages.
        """

        def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.CpiHistoryObservation], str | None]:
            result = self.cpi_history(
                country=country,
                as_of=as_of,
                cursor=next_cursor,
                end=end,
                limit=limit,
                start=start,
                version=version,
            )
            return [item for item in result.observations], result.next_cursor

        return iterate(page, cursor)

    def get_credit_rating(self, country: str) -> models.CreditRating:
        """Get a country's credit rating

        The long-term sovereign credit rating of one country on Moody's scale, with its default spread in percent, from Aswath Damodaran's country risk table. `table_update` names the month the table was last updated.

        Stability: stable.

        Args:
            country: Required path parameter. ISO 3166 alpha-3 country code, for example DEU.

        Returns:
            CreditRating: Decoded response with header metadata.
        """
        _query: Query = []
        return self._transport.request(
            "GET",
            encode_path("/v1/economics/{country}/credit-rating", {"country": country}),
            _query,
            None,
            models.decode_CreditRating,
        )

    def current_account(
        self, country: str, *, period: str | None = None, series_id: str | None = None
    ) -> models.CurrentAccountLatest:
        """Get Current Account

        Latest quarterly current account balance for a country, or one quarter with `period`: the net balance of goods, services, income and transfers, in whole US dollars. Negative means a deficit. The International Monetary Fund distributes the series and `source` names the original publisher. The data is free from the IMF. Source: International Monetary Fund, Balance of Payments and International Investment Position Statistics (BOP/IIP).

        Stability: stable.

        Args:
            country: Required path parameter. Uppercase three-letter country code from the coverage list.
            period: Optional query parameter. Quarter to read, YYYY-Qn, for example 2026-Q2. Omit it for the latest quarter.
            series_id: Optional query parameter. Leave out. Each country has one series.

        Returns:
            CurrentAccountLatest: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("period", period, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "series_id", series_id, "single", required=False, decimal=False
            )
        )
        return self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/current-account", {"country": country}
            ),
            _query,
            None,
            models.decode_CurrentAccountLatest,
        )

    def current_account_history(
        self,
        country: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        series_id: str | None = None,
        start: str | None = None,
    ) -> models.CurrentAccountHistory:
        """Get Current Account History

        Quarterly current account balance, oldest first: the net balance of goods, services, income and transfers, in whole US dollars. Negative means a deficit. The International Monetary Fund distributes the series and `source` names the original publisher. The data is free from the IMF. Source: International Monetary Fund, Balance of Payments and International Investment Position Statistics (BOP/IIP).

        Stability: stable.

        Args:
            country: Required path parameter. Uppercase three-letter country code from the coverage list.
            cursor: Optional query parameter. The next_cursor from the previous page.
            end: Optional query parameter. Last quarter to include, YYYY-Qn.
            limit: Optional query parameter. Maximum periods per page.
            series_id: Optional query parameter. Leave out. Each country has one series.
            start: Optional query parameter. First quarter to include, YYYY-Qn.

        Returns:
            CurrentAccountHistory: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "series_id", series_id, "single", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        return self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/current-account/observations",
                {"country": country},
            ),
            _query,
            None,
            models.decode_CurrentAccountHistory,
        )

    def current_account_history_iter(
        self,
        country: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        series_id: str | None = None,
        start: str | None = None,
    ) -> Iterator[models.SignedDepthObservation]:
        """Get Current Account History

        Quarterly current account balance, oldest first: the net balance of goods, services, income and transfers, in whole US dollars. Negative means a deficit. The International Monetary Fund distributes the series and `source` names the original publisher. The data is free from the IMF. Source: International Monetary Fund, Balance of Payments and International Investment Position Statistics (BOP/IIP).

        Stability: stable.

        Args:
            country: Required path parameter. Uppercase three-letter country code from the coverage list.
            cursor: Optional query parameter. The next_cursor from the previous page.
            end: Optional query parameter. Last quarter to include, YYYY-Qn.
            limit: Optional query parameter. Maximum periods per page.
            series_id: Optional query parameter. Leave out. Each country has one series.
            start: Optional query parameter. First quarter to include, YYYY-Qn.

        Returns:
            Iterator[SignedDepthObservation]: Items yielded lazily across pages.
        """

        def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.SignedDepthObservation], str | None]:
            result = self.current_account_history(
                country=country,
                cursor=next_cursor,
                end=end,
                limit=limit,
                series_id=series_id,
                start=start,
            )
            return [item for item in result.observations], result.next_cursor

        return iterate(page, cursor)

    def effective_exchange_rate(
        self,
        country: str,
        *,
        basket: str | None = None,
        frequency: str | None = None,
        type: str | None = None,
    ) -> models.EffectiveRate:
        """Latest trade-weighted currency index

        The newest BIS effective exchange rate of a country's currency against its trading partners, with the period before: nominal or real, broad or narrow basket, monthly or (nominal only) daily. A higher value is a stronger currency. Source: Bank for International Settlements (BIS).

        Stability: stable.

        Args:
            country: Required path parameter. ISO 3166 alpha-3 code, or EMU for the euro area.
            basket: Optional query parameter. broad (64 trading partners) or narrow (the long-standing smaller basket, for fewer economies).
            frequency: Optional query parameter. monthly, or daily (nominal index only).
            type: Optional query parameter. nominal, or real (adjusted for relative consumer prices).

        Returns:
            EffectiveRate: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("basket", basket, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "frequency", frequency, "single", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query("type", type, "single", required=False, decimal=False)
        )
        return self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/effective-exchange-rate", {"country": country}
            ),
            _query,
            None,
            models.decode_EffectiveRate,
        )

    def effective_exchange_rate_history(
        self,
        country: str,
        *,
        basket: str | None = None,
        cursor: str | None = None,
        end: str | None = None,
        frequency: str | None = None,
        limit: int | None = None,
        start: str | None = None,
        type: str | None = None,
    ) -> models.EffectiveRateHistory:
        """History of a trade-weighted currency index

        One BIS effective exchange rate series, oldest first: monthly from 1964 at the earliest, nominal daily too. Up to 5,000 periods a page, with `next_cursor`. One call a page; a page with no period is free. Source: Bank for International Settlements (BIS).

        Stability: stable.

        Args:
            country: Required path parameter. ISO 3166 alpha-3 code, or EMU for the euro area.
            basket: Optional query parameter. broad (64 trading partners) or narrow (the long-standing smaller basket, for fewer economies).
            cursor: Optional query parameter. `next_cursor` of the page before. Send the same filters with it.
            end: Optional query parameter. Last period, YYYY-MM or a day.
            frequency: Optional query parameter. monthly, or daily (nominal index only).
            limit: Optional query parameter. Periods in a page, 1 to 5000.
            start: Optional query parameter. First period, YYYY-MM or a day.
            type: Optional query parameter. nominal, or real (adjusted for relative consumer prices).

        Returns:
            EffectiveRateHistory: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("basket", basket, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(
            encode_query(
                "frequency", frequency, "single", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("type", type, "single", required=False, decimal=False)
        )
        return self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/effective-exchange-rate/observations",
                {"country": country},
            ),
            _query,
            None,
            models.decode_EffectiveRateHistory,
        )

    def effective_exchange_rate_history_iter(
        self,
        country: str,
        *,
        basket: str | None = None,
        cursor: str | None = None,
        end: str | None = None,
        frequency: str | None = None,
        limit: int | None = None,
        start: str | None = None,
        type: str | None = None,
    ) -> Iterator[models.EffectiveRatePoint]:
        """History of a trade-weighted currency index

        One BIS effective exchange rate series, oldest first: monthly from 1964 at the earliest, nominal daily too. Up to 5,000 periods a page, with `next_cursor`. One call a page; a page with no period is free. Source: Bank for International Settlements (BIS).

        Stability: stable.

        Args:
            country: Required path parameter. ISO 3166 alpha-3 code, or EMU for the euro area.
            basket: Optional query parameter. broad (64 trading partners) or narrow (the long-standing smaller basket, for fewer economies).
            cursor: Optional query parameter. `next_cursor` of the page before. Send the same filters with it.
            end: Optional query parameter. Last period, YYYY-MM or a day.
            frequency: Optional query parameter. monthly, or daily (nominal index only).
            limit: Optional query parameter. Periods in a page, 1 to 5000.
            start: Optional query parameter. First period, YYYY-MM or a day.
            type: Optional query parameter. nominal, or real (adjusted for relative consumer prices).

        Returns:
            Iterator[EffectiveRatePoint]: Items yielded lazily across pages.
        """

        def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.EffectiveRatePoint], str | None]:
            result = self.effective_exchange_rate_history(
                country=country,
                basket=basket,
                cursor=next_cursor,
                end=end,
                frequency=frequency,
                limit=limit,
                start=start,
                type=type,
            )
            return [item for item in result.observations], result.next_cursor

        return iterate(page, cursor)

    def employment(self, country: str) -> models.Employment:
        """Get Employment

        Stability: stable.

        Args:
            country: Required path parameter. ISO 3166 alpha-3 country code, for example DEU.

        Returns:
            Employment: Decoded response with header metadata.
        """
        _query: Query = []
        return self._transport.request(
            "GET",
            encode_path("/v1/economics/{country}/employment", {"country": country}),
            _query,
            None,
            models.decode_Employment,
        )

    def employment_history(
        self,
        country: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        start: str | None = None,
    ) -> models.EmploymentHistory:
        """Get Employment History

        Stability: stable.

        Args:
            country: Required path parameter. ISO 3166 alpha-3 country code, for example DEU.
            cursor: Optional query parameter.
            end: Optional query parameter.
            limit: Optional query parameter.
            start: Optional query parameter.

        Returns:
            EmploymentHistory: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        return self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/employment/observations", {"country": country}
            ),
            _query,
            None,
            models.decode_EmploymentHistory,
        )

    def employment_history_iter(
        self,
        country: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        start: str | None = None,
    ) -> Iterator[models.EmploymentObservation]:
        """Get Employment History

        Stability: stable.

        Args:
            country: Required path parameter. ISO 3166 alpha-3 country code, for example DEU.
            cursor: Optional query parameter.
            end: Optional query parameter.
            limit: Optional query parameter.
            start: Optional query parameter.

        Returns:
            Iterator[EmploymentObservation]: Items yielded lazily across pages.
        """

        def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.EmploymentObservation], str | None]:
            result = self.employment_history(
                country=country, cursor=next_cursor, end=end, limit=limit, start=start
            )
            return [item for item in result.observations], result.next_cursor

        return iterate(page, cursor)

    def get_equity_risk_premium(
        self, country: str, *, date: str | None = None
    ) -> models.EquityRiskPremium:
        """Get a country's equity risk premium

        The latest equity risk premium of one country, or the latest on or before `date`: the mature market premium, the country default spread, the volatility ratio, the country risk premium and the total, each with its basis.

        Stability: stable.

        Args:
            country: Required path parameter. ISO 3166 alpha-3 country code, for example DEU.
            date: Optional query parameter.

        Returns:
            EquityRiskPremium: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("date", date, "single", required=False, decimal=False)
        )
        return self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/equity-risk-premium", {"country": country}
            ),
            _query,
            None,
            models.decode_EquityRiskPremium,
        )

    def equity_risk_premium_history(
        self,
        country: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        start: str | None = None,
    ) -> models.EquityRiskPremiumHistoryResponse:
        """Get equity risk premium history

        The equity risk premium of one country by date, oldest first, paged with `next_cursor`.

        Stability: stable.

        Args:
            country: Required path parameter. ISO 3166 alpha-3 country code, for example DEU.
            cursor: Optional query parameter.
            end: Optional query parameter.
            limit: Optional query parameter.
            start: Optional query parameter.

        Returns:
            EquityRiskPremiumHistoryResponse: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        return self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/equity-risk-premium/history",
                {"country": country},
            ),
            _query,
            None,
            models.decode_EquityRiskPremiumHistoryResponse,
        )

    def equity_risk_premium_history_iter(
        self,
        country: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        start: str | None = None,
    ) -> Iterator[models.EquityRiskPremium]:
        """Get equity risk premium history

        The equity risk premium of one country by date, oldest first, paged with `next_cursor`.

        Stability: stable.

        Args:
            country: Required path parameter. ISO 3166 alpha-3 country code, for example DEU.
            cursor: Optional query parameter.
            end: Optional query parameter.
            limit: Optional query parameter.
            start: Optional query parameter.

        Returns:
            Iterator[EquityRiskPremium]: Items yielded lazily across pages.
        """

        def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.EquityRiskPremium], str | None]:
            result = self.equity_risk_premium_history(
                country=country, cursor=next_cursor, end=end, limit=limit, start=start
            )
            return [item for item in result.observations], result.next_cursor

        return iterate(page, cursor)

    def forecasts(
        self, country: str, *, edition: str | None = None, indicator: str
    ) -> models.Forecasts:
        """Get an official forecast for a country

        The IMF World Economic Outlook's forecast of one indicator for one country, year by year from the edition's own year. `edition` names the WEO round; omit it for the latest.

        Stability: stable.

        Args:
            country: Required path parameter. ISO 3166 alpha-3 country code, for example DEU.
            edition: Optional query parameter.
            indicator: Required query parameter. gdp_growth, inflation (average), inflation_end_of_period, unemployment, current_account_gdp, government_debt_gdp, government_balance_gdp or gdp_usd.

        Returns:
            Forecasts: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("edition", edition, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("indicator", indicator, "single", required=True, decimal=False)
        )
        return self._transport.request(
            "GET",
            encode_path("/v1/economics/{country}/forecasts", {"country": country}),
            _query,
            None,
            models.decode_Forecasts,
        )

    def foreign_direct_investment(self, country: str) -> models.CapitalFlow:
        """Get Foreign Direct Investment

        Stability: stable.

        Args:
            country: Required path parameter. ISO 3166 alpha-3 country code, for example DEU.

        Returns:
            CapitalFlow: Decoded response with header metadata.
        """
        _query: Query = []
        return self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/foreign-direct-investment",
                {"country": country},
            ),
            _query,
            None,
            models.decode_CapitalFlow,
        )

    def foreign_direct_investment_history(
        self, country: str, *, end: str | None = None, start: str | None = None
    ) -> models.CapitalFlowHistory:
        """Get Foreign Direct Investment History

        Stability: stable.

        Args:
            country: Required path parameter. ISO 3166 alpha-3 country code, for example DEU.
            end: Optional query parameter.
            start: Optional query parameter.

        Returns:
            CapitalFlowHistory: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        return self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/foreign-direct-investment/observations",
                {"country": country},
            ),
            _query,
            None,
            models.decode_CapitalFlowHistory,
        )

    def gdp(
        self, country: str, *, period: str | None = None, version_id: str | None = None
    ) -> models.Gdp:
        """Get Gdp

        Latest GDP at current prices for a country, or one period with `period`.

        Stability: stable.

        Args:
            country: Required path parameter. Uppercase three-letter country code, for example USA.
            period: Optional query parameter. Period to read: YYYY-QN. Omit it for the latest period.
            version_id: Optional query parameter. Immutable publication version to read. Omit it for the current version.

        Returns:
            Gdp: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("period", period, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "version_id", version_id, "single", required=False, decimal=False
            )
        )
        return self._transport.request(
            "GET",
            encode_path("/v1/economics/{country}/gdp", {"country": country}),
            _query,
            None,
            models.decode_Gdp,
        )

    def gdp_deflator(
        self, country: str, *, period: str | None = None, series_id: str | None = None
    ) -> models.GdpDeflatorLatest:
        """Get Depth Latest

        Stability: stable.

        Args:
            country: Required path parameter.
            period: Optional query parameter.
            series_id: Optional query parameter.

        Returns:
            GdpDeflatorLatest: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("period", period, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "series_id", series_id, "single", required=False, decimal=False
            )
        )
        return self._transport.request(
            "GET",
            encode_path("/v1/economics/{country}/gdp-deflator", {"country": country}),
            _query,
            None,
            models.decode_GdpDeflatorLatest,
        )

    def gdp_deflator_history(
        self,
        country: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        series_id: str | None = None,
        start: str | None = None,
    ) -> models.GdpDeflatorHistory:
        """Get Depth History

        Stability: stable.

        Args:
            country: Required path parameter.
            cursor: Optional query parameter.
            end: Optional query parameter.
            limit: Optional query parameter.
            series_id: Optional query parameter.
            start: Optional query parameter.

        Returns:
            GdpDeflatorHistory: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "series_id", series_id, "single", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        return self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/gdp-deflator/observations",
                {"country": country},
            ),
            _query,
            None,
            models.decode_GdpDeflatorHistory,
        )

    def gdp_deflator_history_iter(
        self,
        country: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        series_id: str | None = None,
        start: str | None = None,
    ) -> Iterator[models.DepthObservation]:
        """Get Depth History

        Stability: stable.

        Args:
            country: Required path parameter.
            cursor: Optional query parameter.
            end: Optional query parameter.
            limit: Optional query parameter.
            series_id: Optional query parameter.
            start: Optional query parameter.

        Returns:
            Iterator[DepthObservation]: Items yielded lazily across pages.
        """

        def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.DepthObservation], str | None]:
            result = self.gdp_deflator_history(
                country=country,
                cursor=next_cursor,
                end=end,
                limit=limit,
                series_id=series_id,
                start=start,
            )
            return [item for item in result.observations], result.next_cursor

        return iterate(page, cursor)

    def gdp_growth(
        self, country: str, *, period: str | None = None, version_id: str | None = None
    ) -> models.GdpGrowth:
        """Get Gdp Growth

        Latest real GDP growth for a country, or one period with `period`.

        Stability: stable.

        Args:
            country: Required path parameter. Uppercase three-letter country code, for example USA.
            period: Optional query parameter. Period to read: YYYY-QN. Omit it for the latest period.
            version_id: Optional query parameter. Immutable publication version to read. Omit it for the current version.

        Returns:
            GdpGrowth: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("period", period, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "version_id", version_id, "single", required=False, decimal=False
            )
        )
        return self._transport.request(
            "GET",
            encode_path("/v1/economics/{country}/gdp-growth", {"country": country}),
            _query,
            None,
            models.decode_GdpGrowth,
        )

    def gdp_growth_history(
        self,
        country: str,
        *,
        as_of: str | None = None,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        start: str | None = None,
        version: str | None = None,
    ) -> models.GdpGrowthHistory:
        """Get Gdp Growth History

        The real GDP growth by period, oldest first.

        Stability: stable.

        Args:
            country: Required path parameter. Uppercase three-letter country code, for example USA.
            as_of: Optional query parameter. The series as published up to the end of this UTC day.
            cursor: Optional query parameter. The next_cursor from the previous page.
            end: Optional query parameter. Last period to include: YYYY, YYYY-MM or YYYY-QN.
            limit: Optional query parameter. Maximum periods per page.
            start: Optional query parameter. First period to include: YYYY, YYYY-MM or YYYY-QN.
            version: Optional query parameter. first_reported: the first value stored per period.

        Returns:
            GdpGrowthHistory: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("as_of", as_of, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("version", version, "single", required=False, decimal=False)
        )
        return self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/gdp-growth/observations", {"country": country}
            ),
            _query,
            None,
            models.decode_GdpGrowthHistory,
        )

    def gdp_growth_history_iter(
        self,
        country: str,
        *,
        as_of: str | None = None,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        start: str | None = None,
        version: str | None = None,
    ) -> Iterator[models.GdpGrowthHistoryObservation]:
        """Get Gdp Growth History

        The real GDP growth by period, oldest first.

        Stability: stable.

        Args:
            country: Required path parameter. Uppercase three-letter country code, for example USA.
            as_of: Optional query parameter. The series as published up to the end of this UTC day.
            cursor: Optional query parameter. The next_cursor from the previous page.
            end: Optional query parameter. Last period to include: YYYY, YYYY-MM or YYYY-QN.
            limit: Optional query parameter. Maximum periods per page.
            start: Optional query parameter. First period to include: YYYY, YYYY-MM or YYYY-QN.
            version: Optional query parameter. first_reported: the first value stored per period.

        Returns:
            Iterator[GdpGrowthHistoryObservation]: Items yielded lazily across pages.
        """

        def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.GdpGrowthHistoryObservation], str | None]:
            result = self.gdp_growth_history(
                country=country,
                as_of=as_of,
                cursor=next_cursor,
                end=end,
                limit=limit,
                start=start,
                version=version,
            )
            return [item for item in result.observations], result.next_cursor

        return iterate(page, cursor)

    def gdp_history(
        self,
        country: str,
        *,
        as_of: str | None = None,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        start: str | None = None,
        version: str | None = None,
    ) -> models.GdpHistory:
        """Get Gdp History

        The GDP at current prices by period, oldest first.

        Stability: stable.

        Args:
            country: Required path parameter. Uppercase three-letter country code, for example USA.
            as_of: Optional query parameter. The series as published up to the end of this UTC day.
            cursor: Optional query parameter. The next_cursor from the previous page.
            end: Optional query parameter. Last period to include: YYYY, YYYY-MM or YYYY-QN.
            limit: Optional query parameter. Maximum periods per page.
            start: Optional query parameter. First period to include: YYYY, YYYY-MM or YYYY-QN.
            version: Optional query parameter. first_reported: the first value stored per period.

        Returns:
            GdpHistory: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("as_of", as_of, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("version", version, "single", required=False, decimal=False)
        )
        return self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/gdp/observations", {"country": country}
            ),
            _query,
            None,
            models.decode_GdpHistory,
        )

    def gdp_history_iter(
        self,
        country: str,
        *,
        as_of: str | None = None,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        start: str | None = None,
        version: str | None = None,
    ) -> Iterator[models.GdpHistoryObservation]:
        """Get Gdp History

        The GDP at current prices by period, oldest first.

        Stability: stable.

        Args:
            country: Required path parameter. Uppercase three-letter country code, for example USA.
            as_of: Optional query parameter. The series as published up to the end of this UTC day.
            cursor: Optional query parameter. The next_cursor from the previous page.
            end: Optional query parameter. Last period to include: YYYY, YYYY-MM or YYYY-QN.
            limit: Optional query parameter. Maximum periods per page.
            start: Optional query parameter. First period to include: YYYY, YYYY-MM or YYYY-QN.
            version: Optional query parameter. first_reported: the first value stored per period.

        Returns:
            Iterator[GdpHistoryObservation]: Items yielded lazily across pages.
        """

        def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.GdpHistoryObservation], str | None]:
            result = self.gdp_history(
                country=country,
                as_of=as_of,
                cursor=next_cursor,
                end=end,
                limit=limit,
                start=start,
                version=version,
            )
            return [item for item in result.observations], result.next_cursor

        return iterate(page, cursor)

    def government_balance(self, country: str) -> models.GovernmentFinance:
        """Get Government Balance

        Stability: stable.

        Args:
            country: Required path parameter. ISO 3166 alpha-3 country code, for example DEU.

        Returns:
            GovernmentFinance: Decoded response with header metadata.
        """
        _query: Query = []
        return self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/government/balance", {"country": country}
            ),
            _query,
            None,
            models.decode_GovernmentFinance,
        )

    def government_balance_history(
        self, country: str, *, end: str | None = None, start: str | None = None
    ) -> models.GovernmentFinanceHistory:
        """Get Government Balance History

        Stability: stable.

        Args:
            country: Required path parameter. ISO 3166 alpha-3 country code, for example DEU.
            end: Optional query parameter.
            start: Optional query parameter.

        Returns:
            GovernmentFinanceHistory: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        return self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/government/balance/observations",
                {"country": country},
            ),
            _query,
            None,
            models.decode_GovernmentFinanceHistory,
        )

    def government_consumption(
        self, country: str, *, period: str | None = None, series_id: str | None = None
    ) -> models.GovernmentConsumptionLatest:
        """Get Depth Latest

        Stability: stable.

        Args:
            country: Required path parameter.
            period: Optional query parameter.
            series_id: Optional query parameter.

        Returns:
            GovernmentConsumptionLatest: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("period", period, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "series_id", series_id, "single", required=False, decimal=False
            )
        )
        return self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/government-consumption", {"country": country}
            ),
            _query,
            None,
            models.decode_GovernmentConsumptionLatest,
        )

    def government_consumption_history(
        self,
        country: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        series_id: str | None = None,
        start: str | None = None,
    ) -> models.GovernmentConsumptionHistory:
        """Get Depth History

        Stability: stable.

        Args:
            country: Required path parameter.
            cursor: Optional query parameter.
            end: Optional query parameter.
            limit: Optional query parameter.
            series_id: Optional query parameter.
            start: Optional query parameter.

        Returns:
            GovernmentConsumptionHistory: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "series_id", series_id, "single", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        return self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/government-consumption/observations",
                {"country": country},
            ),
            _query,
            None,
            models.decode_GovernmentConsumptionHistory,
        )

    def government_consumption_history_iter(
        self,
        country: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        series_id: str | None = None,
        start: str | None = None,
    ) -> Iterator[models.DepthObservation]:
        """Get Depth History

        Stability: stable.

        Args:
            country: Required path parameter.
            cursor: Optional query parameter.
            end: Optional query parameter.
            limit: Optional query parameter.
            series_id: Optional query parameter.
            start: Optional query parameter.

        Returns:
            Iterator[DepthObservation]: Items yielded lazily across pages.
        """

        def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.DepthObservation], str | None]:
            result = self.government_consumption_history(
                country=country,
                cursor=next_cursor,
                end=end,
                limit=limit,
                series_id=series_id,
                start=start,
            )
            return [item for item in result.observations], result.next_cursor

        return iterate(page, cursor)

    def government_debt(self, country: str) -> models.GovernmentFinance:
        """Get Government Debt

        Stability: stable.

        Args:
            country: Required path parameter. ISO 3166 alpha-3 country code, for example DEU.

        Returns:
            GovernmentFinance: Decoded response with header metadata.
        """
        _query: Query = []
        return self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/government/debt", {"country": country}
            ),
            _query,
            None,
            models.decode_GovernmentFinance,
        )

    def government_debt_history(
        self, country: str, *, end: str | None = None, start: str | None = None
    ) -> models.GovernmentFinanceHistory:
        """Get Government Debt History

        Stability: stable.

        Args:
            country: Required path parameter. ISO 3166 alpha-3 country code, for example DEU.
            end: Optional query parameter.
            start: Optional query parameter.

        Returns:
            GovernmentFinanceHistory: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        return self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/government/debt/observations",
                {"country": country},
            ),
            _query,
            None,
            models.decode_GovernmentFinanceHistory,
        )

    def gross_fixed_capital_formation(
        self, country: str, *, period: str | None = None, series_id: str | None = None
    ) -> models.InvestmentLatest:
        """Get Depth Latest

        Stability: stable.

        Args:
            country: Required path parameter.
            period: Optional query parameter.
            series_id: Optional query parameter.

        Returns:
            InvestmentLatest: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("period", period, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "series_id", series_id, "single", required=False, decimal=False
            )
        )
        return self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/gross-fixed-capital-formation",
                {"country": country},
            ),
            _query,
            None,
            models.decode_InvestmentLatest,
        )

    def gross_fixed_capital_formation_history(
        self,
        country: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        series_id: str | None = None,
        start: str | None = None,
    ) -> models.InvestmentHistory:
        """Get Depth History

        Stability: stable.

        Args:
            country: Required path parameter.
            cursor: Optional query parameter.
            end: Optional query parameter.
            limit: Optional query parameter.
            series_id: Optional query parameter.
            start: Optional query parameter.

        Returns:
            InvestmentHistory: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "series_id", series_id, "single", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        return self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/gross-fixed-capital-formation/observations",
                {"country": country},
            ),
            _query,
            None,
            models.decode_InvestmentHistory,
        )

    def gross_fixed_capital_formation_history_iter(
        self,
        country: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        series_id: str | None = None,
        start: str | None = None,
    ) -> Iterator[models.DepthObservation]:
        """Get Depth History

        Stability: stable.

        Args:
            country: Required path parameter.
            cursor: Optional query parameter.
            end: Optional query parameter.
            limit: Optional query parameter.
            series_id: Optional query parameter.
            start: Optional query parameter.

        Returns:
            Iterator[DepthObservation]: Items yielded lazily across pages.
        """

        def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.DepthObservation], str | None]:
            result = self.gross_fixed_capital_formation_history(
                country=country,
                cursor=next_cursor,
                end=end,
                limit=limit,
                series_id=series_id,
                start=start,
            )
            return [item for item in result.observations], result.next_cursor

        return iterate(page, cursor)

    def harmonised_inflation(
        self, country: str, *, period: str | None = None, series_id: str | None = None
    ) -> models.HarmonisedInflationLatest:
        """Get Harmonised Inflation

        Latest monthly harmonised inflation (HICP) for a country, or one month with `period`. The annual rate by default; the index level with `series_id`. Not the national inflation route.

        Stability: stable.

        Args:
            country: Required path parameter. Uppercase three-letter country code from the coverage list.
            period: Optional query parameter. Month to read, YYYY-MM. Omit it for the latest month.
            series_id: Optional query parameter. Leave out for the annual rate. Pass the index level series id to read that. Find it with GET /v1/economics/{country}/series?family=harmonised-inflation: the series with unit index.

        Returns:
            HarmonisedInflationLatest: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("period", period, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "series_id", series_id, "single", required=False, decimal=False
            )
        )
        return self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/harmonised-inflation", {"country": country}
            ),
            _query,
            None,
            models.decode_HarmonisedInflationLatest,
        )

    def harmonised_inflation_history(
        self,
        country: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        series_id: str | None = None,
        start: str | None = None,
    ) -> models.HarmonisedInflationHistory:
        """Get Harmonised Inflation History

        Monthly harmonised inflation (HICP), oldest first. The annual rate by default; the index level with `series_id`. Not the national inflation route.

        Stability: stable.

        Args:
            country: Required path parameter. Uppercase three-letter country code from the coverage list.
            cursor: Optional query parameter. The next_cursor from the previous page.
            end: Optional query parameter. Last month to include, YYYY-MM.
            limit: Optional query parameter. Maximum months per page.
            series_id: Optional query parameter. Leave out for the annual rate. Pass the index level series id to read that. Find it with GET /v1/economics/{country}/series?family=harmonised-inflation: the series with unit index.
            start: Optional query parameter. First month to include, YYYY-MM.

        Returns:
            HarmonisedInflationHistory: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "series_id", series_id, "single", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        return self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/harmonised-inflation/observations",
                {"country": country},
            ),
            _query,
            None,
            models.decode_HarmonisedInflationHistory,
        )

    def harmonised_inflation_history_iter(
        self,
        country: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        series_id: str | None = None,
        start: str | None = None,
    ) -> Iterator[models.SignedDepthObservation]:
        """Get Harmonised Inflation History

        Monthly harmonised inflation (HICP), oldest first. The annual rate by default; the index level with `series_id`. Not the national inflation route.

        Stability: stable.

        Args:
            country: Required path parameter. Uppercase three-letter country code from the coverage list.
            cursor: Optional query parameter. The next_cursor from the previous page.
            end: Optional query parameter. Last month to include, YYYY-MM.
            limit: Optional query parameter. Maximum months per page.
            series_id: Optional query parameter. Leave out for the annual rate. Pass the index level series id to read that. Find it with GET /v1/economics/{country}/series?family=harmonised-inflation: the series with unit index.
            start: Optional query parameter. First month to include, YYYY-MM.

        Returns:
            Iterator[SignedDepthObservation]: Items yielded lazily across pages.
        """

        def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.SignedDepthObservation], str | None]:
            result = self.harmonised_inflation_history(
                country=country,
                cursor=next_cursor,
                end=end,
                limit=limit,
                series_id=series_id,
                start=start,
            )
            return [item for item in result.observations], result.next_cursor

        return iterate(page, cursor)

    def household_consumption(
        self, country: str, *, period: str | None = None, series_id: str | None = None
    ) -> models.HouseholdConsumptionLatest:
        """Get Depth Latest

        Stability: stable.

        Args:
            country: Required path parameter.
            period: Optional query parameter.
            series_id: Optional query parameter.

        Returns:
            HouseholdConsumptionLatest: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("period", period, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "series_id", series_id, "single", required=False, decimal=False
            )
        )
        return self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/household-consumption", {"country": country}
            ),
            _query,
            None,
            models.decode_HouseholdConsumptionLatest,
        )

    def household_consumption_history(
        self,
        country: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        series_id: str | None = None,
        start: str | None = None,
    ) -> models.HouseholdConsumptionHistory:
        """Get Depth History

        Stability: stable.

        Args:
            country: Required path parameter.
            cursor: Optional query parameter.
            end: Optional query parameter.
            limit: Optional query parameter.
            series_id: Optional query parameter.
            start: Optional query parameter.

        Returns:
            HouseholdConsumptionHistory: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "series_id", series_id, "single", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        return self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/household-consumption/observations",
                {"country": country},
            ),
            _query,
            None,
            models.decode_HouseholdConsumptionHistory,
        )

    def household_consumption_history_iter(
        self,
        country: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        series_id: str | None = None,
        start: str | None = None,
    ) -> Iterator[models.DepthObservation]:
        """Get Depth History

        Stability: stable.

        Args:
            country: Required path parameter.
            cursor: Optional query parameter.
            end: Optional query parameter.
            limit: Optional query parameter.
            series_id: Optional query parameter.
            start: Optional query parameter.

        Returns:
            Iterator[DepthObservation]: Items yielded lazily across pages.
        """

        def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.DepthObservation], str | None]:
            result = self.household_consumption_history(
                country=country,
                cursor=next_cursor,
                end=end,
                limit=limit,
                series_id=series_id,
                start=start,
            )
            return [item for item in result.observations], result.next_cursor

        return iterate(page, cursor)

    def industrial_production(
        self, country: str, *, period: str | None = None, series_id: str | None = None
    ) -> models.IndustrialProductionLatest:
        """Get Industrial Production

        Latest monthly industrial production index for a country, or one month with `period`.

        Stability: stable.

        Args:
            country: Required path parameter. Uppercase three-letter country code from the coverage list.
            period: Optional query parameter. Month to read, YYYY-MM. Omit it for the latest month.
            series_id: Optional query parameter. Leave out. Each country has one series.

        Returns:
            IndustrialProductionLatest: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("period", period, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "series_id", series_id, "single", required=False, decimal=False
            )
        )
        return self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/industrial-production", {"country": country}
            ),
            _query,
            None,
            models.decode_IndustrialProductionLatest,
        )

    def industrial_production_history(
        self,
        country: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        series_id: str | None = None,
        start: str | None = None,
    ) -> models.IndustrialProductionHistory:
        """Get Industrial Production History

        Monthly industrial production index, oldest first, from 2000-01.

        Stability: stable.

        Args:
            country: Required path parameter. Uppercase three-letter country code from the coverage list.
            cursor: Optional query parameter. The next_cursor from the previous page.
            end: Optional query parameter. Last month to include, YYYY-MM.
            limit: Optional query parameter. Maximum months per page.
            series_id: Optional query parameter. Leave out. Each country has one series.
            start: Optional query parameter. First month to include, YYYY-MM.

        Returns:
            IndustrialProductionHistory: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "series_id", series_id, "single", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        return self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/industrial-production/observations",
                {"country": country},
            ),
            _query,
            None,
            models.decode_IndustrialProductionHistory,
        )

    def industrial_production_history_iter(
        self,
        country: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        series_id: str | None = None,
        start: str | None = None,
    ) -> Iterator[models.IndustrialObservation]:
        """Get Industrial Production History

        Monthly industrial production index, oldest first, from 2000-01.

        Stability: stable.

        Args:
            country: Required path parameter. Uppercase three-letter country code from the coverage list.
            cursor: Optional query parameter. The next_cursor from the previous page.
            end: Optional query parameter. Last month to include, YYYY-MM.
            limit: Optional query parameter. Maximum months per page.
            series_id: Optional query parameter. Leave out. Each country has one series.
            start: Optional query parameter. First month to include, YYYY-MM.

        Returns:
            Iterator[IndustrialObservation]: Items yielded lazily across pages.
        """

        def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.IndustrialObservation], str | None]:
            result = self.industrial_production_history(
                country=country,
                cursor=next_cursor,
                end=end,
                limit=limit,
                series_id=series_id,
                start=start,
            )
            return [item for item in result.observations], result.next_cursor

        return iterate(page, cursor)

    def inflation(
        self, country: str, *, period: str | None = None, version_id: str | None = None
    ) -> models.Inflation:
        """Get Inflation

        Latest headline inflation for a country, or one period with `period`.

        Stability: stable.

        Args:
            country: Required path parameter. Uppercase three-letter country code, for example USA.
            period: Optional query parameter. Period to read: YYYY-MM, or YYYY-QN for a country that publishes the series quarterly. Omit it for the latest period.
            version_id: Optional query parameter. Immutable publication version to read. Omit it for the current version.

        Returns:
            Inflation: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("period", period, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "version_id", version_id, "single", required=False, decimal=False
            )
        )
        return self._transport.request(
            "GET",
            encode_path("/v1/economics/{country}/inflation", {"country": country}),
            _query,
            None,
            models.decode_Inflation,
        )

    def inflation_calculator(
        self, country: str, *, amount: Decimal | str, from_: str, to: str | None = None
    ) -> models.InflationCalculator:
        """Get Inflation Calculator

        Stability: stable.

        Args:
            country: Required path parameter. ISO 3166 alpha-3 country code, for example DEU.
            amount: Required query parameter.
            from_: Required query parameter.
            to: Optional query parameter.

        Returns:
            InflationCalculator: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("amount", amount, "single", required=True, decimal=True)
        )
        _query.extend(
            encode_query("from", from_, "single", required=True, decimal=False)
        )
        _query.extend(encode_query("to", to, "single", required=False, decimal=False))
        return self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/inflation/calculator", {"country": country}
            ),
            _query,
            None,
            models.decode_InflationCalculator,
        )

    def inflation_expectations(
        self, country: str, *, measure: str
    ) -> models.InflationExpectation:
        """Latest expected inflation

        The newest figure of one measure of expected inflation in the United States: a breakeven rate between two Treasury yields or the five year, five year forward rate, both computed by Narwhal, or the median of the New York Fed's household survey. The answer names its source.

        Stability: stable.

        Args:
            country: Required path parameter. USA; any other country is not covered.
            measure: Required query parameter. `breakeven_5y` or `breakeven_10y`: the Treasury nominal par yield minus the Treasury par real yield, by day. `forward_5y5y`: expected inflation over the five years that start five years ahead, computed from the 5 and 10 year breakevens, by day. `survey_1y`, `survey_3y` or `survey_5y`: the median expected inflation rate one, three or five years ahead in the New York Fed survey, by month.

        Returns:
            InflationExpectation: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("measure", measure, "single", required=True, decimal=False)
        )
        return self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/inflation-expectations", {"country": country}
            ),
            _query,
            None,
            models.decode_InflationExpectation,
        )

    def inflation_expectations_history(
        self,
        country: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        measure: str,
        start: str | None = None,
    ) -> models.InflationExpectationHistory:
        """Expected inflation history

        The history of one measure of expected inflation in the United States, oldest first: breakeven and forward rates by day, survey medians by month. An empty page costs nothing.

        Stability: stable.

        Args:
            country: Required path parameter. USA; any other country is not covered.
            cursor: Optional query parameter. The next_cursor from the previous page.
            end: Optional query parameter. Last day to return, YYYY-MM-DD.
            limit: Optional query parameter. Most observations in one page.
            measure: Required query parameter. `breakeven_5y` or `breakeven_10y`: the Treasury nominal par yield minus the Treasury par real yield, by day. `forward_5y5y`: expected inflation over the five years that start five years ahead, computed from the 5 and 10 year breakevens, by day. `survey_1y`, `survey_3y` or `survey_5y`: the median expected inflation rate one, three or five years ahead in the New York Fed survey, by month.
            start: Optional query parameter. First day to return, YYYY-MM-DD. A survey month is returned when it is the month of this day or later.

        Returns:
            InflationExpectationHistory: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("measure", measure, "single", required=True, decimal=False)
        )
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        return self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/inflation-expectations/observations",
                {"country": country},
            ),
            _query,
            None,
            models.decode_InflationExpectationHistory,
        )

    def inflation_expectations_history_iter(
        self,
        country: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        measure: str,
        start: str | None = None,
    ) -> Iterator[models.InflationExpectationPoint]:
        """Expected inflation history

        The history of one measure of expected inflation in the United States, oldest first: breakeven and forward rates by day, survey medians by month. An empty page costs nothing.

        Stability: stable.

        Args:
            country: Required path parameter. USA; any other country is not covered.
            cursor: Optional query parameter. The next_cursor from the previous page.
            end: Optional query parameter. Last day to return, YYYY-MM-DD.
            limit: Optional query parameter. Most observations in one page.
            measure: Required query parameter. `breakeven_5y` or `breakeven_10y`: the Treasury nominal par yield minus the Treasury par real yield, by day. `forward_5y5y`: expected inflation over the five years that start five years ahead, computed from the 5 and 10 year breakevens, by day. `survey_1y`, `survey_3y` or `survey_5y`: the median expected inflation rate one, three or five years ahead in the New York Fed survey, by month.
            start: Optional query parameter. First day to return, YYYY-MM-DD. A survey month is returned when it is the month of this day or later.

        Returns:
            Iterator[InflationExpectationPoint]: Items yielded lazily across pages.
        """

        def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.InflationExpectationPoint], str | None]:
            result = self.inflation_expectations_history(
                country=country,
                cursor=next_cursor,
                end=end,
                limit=limit,
                measure=measure,
                start=start,
            )
            return [item for item in result.observations], result.next_cursor

        return iterate(page, cursor)

    def inflation_history(
        self,
        country: str,
        *,
        as_of: str | None = None,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        start: str | None = None,
        version: str | None = None,
    ) -> models.InflationHistory:
        """Get Inflation History

        The headline inflation by period, oldest first.

        Stability: stable.

        Args:
            country: Required path parameter. Uppercase three-letter country code, for example USA.
            as_of: Optional query parameter. The series as published up to the end of this UTC day.
            cursor: Optional query parameter. The next_cursor from the previous page.
            end: Optional query parameter. Last period to include: YYYY, YYYY-MM or YYYY-QN.
            limit: Optional query parameter. Maximum periods per page.
            start: Optional query parameter. First period to include: YYYY, YYYY-MM or YYYY-QN.
            version: Optional query parameter. first_reported: the first value stored per period.

        Returns:
            InflationHistory: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("as_of", as_of, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("version", version, "single", required=False, decimal=False)
        )
        return self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/inflation/observations", {"country": country}
            ),
            _query,
            None,
            models.decode_InflationHistory,
        )

    def inflation_history_iter(
        self,
        country: str,
        *,
        as_of: str | None = None,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        start: str | None = None,
        version: str | None = None,
    ) -> Iterator[models.InflationHistoryObservation]:
        """Get Inflation History

        The headline inflation by period, oldest first.

        Stability: stable.

        Args:
            country: Required path parameter. Uppercase three-letter country code, for example USA.
            as_of: Optional query parameter. The series as published up to the end of this UTC day.
            cursor: Optional query parameter. The next_cursor from the previous page.
            end: Optional query parameter. Last period to include: YYYY, YYYY-MM or YYYY-QN.
            limit: Optional query parameter. Maximum periods per page.
            start: Optional query parameter. First period to include: YYYY, YYYY-MM or YYYY-QN.
            version: Optional query parameter. first_reported: the first value stored per period.

        Returns:
            Iterator[InflationHistoryObservation]: Items yielded lazily across pages.
        """

        def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.InflationHistoryObservation], str | None]:
            result = self.inflation_history(
                country=country,
                as_of=as_of,
                cursor=next_cursor,
                end=end,
                limit=limit,
                start=start,
                version=version,
            )
            return [item for item in result.observations], result.next_cursor

        return iterate(page, cursor)

    def job_vacancies(self, country: str) -> models.JobVacancies:
        """Get Job Vacancies

        Stability: stable.

        Args:
            country: Required path parameter. ISO 3166 alpha-3 country code, for example DEU.

        Returns:
            JobVacancies: Decoded response with header metadata.
        """
        _query: Query = []
        return self._transport.request(
            "GET",
            encode_path("/v1/economics/{country}/job-vacancies", {"country": country}),
            _query,
            None,
            models.decode_JobVacancies,
        )

    def job_vacancies_history(
        self,
        country: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        start: str | None = None,
    ) -> models.JobVacanciesHistory:
        """Get Job Vacancies History

        Stability: stable.

        Args:
            country: Required path parameter. ISO 3166 alpha-3 country code, for example DEU.
            cursor: Optional query parameter.
            end: Optional query parameter.
            limit: Optional query parameter.
            start: Optional query parameter.

        Returns:
            JobVacanciesHistory: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        return self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/job-vacancies/observations",
                {"country": country},
            ),
            _query,
            None,
            models.decode_JobVacanciesHistory,
        )

    def job_vacancies_history_iter(
        self,
        country: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        start: str | None = None,
    ) -> Iterator[models.JobVacanciesObservation]:
        """Get Job Vacancies History

        Stability: stable.

        Args:
            country: Required path parameter. ISO 3166 alpha-3 country code, for example DEU.
            cursor: Optional query parameter.
            end: Optional query parameter.
            limit: Optional query parameter.
            start: Optional query parameter.

        Returns:
            Iterator[JobVacanciesObservation]: Items yielded lazily across pages.
        """

        def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.JobVacanciesObservation], str | None]:
            result = self.job_vacancies_history(
                country=country, cursor=next_cursor, end=end, limit=limit, start=start
            )
            return [item for item in result.observations], result.next_cursor

        return iterate(page, cursor)

    def labour_costs(self, country: str) -> models.LabourCosts:
        """Get Labour Costs

        Stability: stable.

        Args:
            country: Required path parameter. ISO 3166 alpha-3 country code, for example DEU.

        Returns:
            LabourCosts: Decoded response with header metadata.
        """
        _query: Query = []
        return self._transport.request(
            "GET",
            encode_path("/v1/economics/{country}/labour-costs", {"country": country}),
            _query,
            None,
            models.decode_LabourCosts,
        )

    def labour_costs_history(
        self,
        country: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        start: str | None = None,
    ) -> models.LabourCostsHistory:
        """Get Labour Costs History

        Stability: stable.

        Args:
            country: Required path parameter. ISO 3166 alpha-3 country code, for example DEU.
            cursor: Optional query parameter.
            end: Optional query parameter.
            limit: Optional query parameter.
            start: Optional query parameter.

        Returns:
            LabourCostsHistory: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        return self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/labour-costs/observations",
                {"country": country},
            ),
            _query,
            None,
            models.decode_LabourCostsHistory,
        )

    def labour_costs_history_iter(
        self,
        country: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        start: str | None = None,
    ) -> Iterator[models.LabourCostsObservation]:
        """Get Labour Costs History

        Stability: stable.

        Args:
            country: Required path parameter. ISO 3166 alpha-3 country code, for example DEU.
            cursor: Optional query parameter.
            end: Optional query parameter.
            limit: Optional query parameter.
            start: Optional query parameter.

        Returns:
            Iterator[LabourCostsObservation]: Items yielded lazily across pages.
        """

        def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.LabourCostsObservation], str | None]:
            result = self.labour_costs_history(
                country=country, cursor=next_cursor, end=end, limit=limit, start=start
            )
            return [item for item in result.observations], result.next_cursor

        return iterate(page, cursor)

    def labour_force_participation(
        self, country: str, *, period: str | None = None, version_id: str | None = None
    ) -> models.LabourForceParticipation:
        """Get Labour Force Participation

        Latest labour-force participation rate for a country, or one period with `period`.

        Stability: stable.

        Args:
            country: Required path parameter. Uppercase three-letter country code, for example USA.
            period: Optional query parameter. Period to read: YYYY-MM, or YYYY-QN for a country that publishes the series quarterly. Omit it for the latest period.
            version_id: Optional query parameter. Immutable publication version to read. Omit it for the current version.

        Returns:
            LabourForceParticipation: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("period", period, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "version_id", version_id, "single", required=False, decimal=False
            )
        )
        return self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/labour-force-participation",
                {"country": country},
            ),
            _query,
            None,
            models.decode_LabourForceParticipation,
        )

    def labour_force_participation_history(
        self,
        country: str,
        *,
        as_of: str | None = None,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        start: str | None = None,
        version: str | None = None,
    ) -> models.RateHistory:
        """Get Labour Force Participation History

        The labour-force participation rate by period, oldest first.

        Stability: stable.

        Args:
            country: Required path parameter. Uppercase three-letter country code, for example USA.
            as_of: Optional query parameter. The series as published up to the end of this UTC day.
            cursor: Optional query parameter. The next_cursor from the previous page.
            end: Optional query parameter. Last period to include: YYYY, YYYY-MM or YYYY-QN.
            limit: Optional query parameter. Maximum periods per page.
            start: Optional query parameter. First period to include: YYYY, YYYY-MM or YYYY-QN.
            version: Optional query parameter. first_reported: the first value stored per period.

        Returns:
            RateHistory: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("as_of", as_of, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("version", version, "single", required=False, decimal=False)
        )
        return self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/labour-force-participation/observations",
                {"country": country},
            ),
            _query,
            None,
            models.decode_RateHistory,
        )

    def labour_force_participation_history_iter(
        self,
        country: str,
        *,
        as_of: str | None = None,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        start: str | None = None,
        version: str | None = None,
    ) -> Iterator[models.RateHistoryObservation]:
        """Get Labour Force Participation History

        The labour-force participation rate by period, oldest first.

        Stability: stable.

        Args:
            country: Required path parameter. Uppercase three-letter country code, for example USA.
            as_of: Optional query parameter. The series as published up to the end of this UTC day.
            cursor: Optional query parameter. The next_cursor from the previous page.
            end: Optional query parameter. Last period to include: YYYY, YYYY-MM or YYYY-QN.
            limit: Optional query parameter. Maximum periods per page.
            start: Optional query parameter. First period to include: YYYY, YYYY-MM or YYYY-QN.
            version: Optional query parameter. first_reported: the first value stored per period.

        Returns:
            Iterator[RateHistoryObservation]: Items yielded lazily across pages.
        """

        def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.RateHistoryObservation], str | None]:
            result = self.labour_force_participation_history(
                country=country,
                as_of=as_of,
                cursor=next_cursor,
                end=end,
                limit=limit,
                start=start,
                version=version,
            )
            return [item for item in result.observations], result.next_cursor

        return iterate(page, cursor)

    def money_supply(
        self, country: str, *, period: str | None = None, series_id: str | None = None
    ) -> models.MoneySupplyLatest:
        """Get Money Supply

        Latest monthly money supply for a country, or one month with `period`: broad money, the stock at month end, in whole units of the national currency, not seasonally adjusted. The International Monetary Fund distributes the series and `source` names the original publisher. The data is free from the IMF. Source: International Monetary Fund, Monetary and Financial Statistics (MFS), Monetary Aggregates.

        Stability: stable.

        Args:
            country: Required path parameter. Uppercase three-letter country code from the coverage list.
            period: Optional query parameter. Month to read, YYYY-MM. Omit it for the latest month.
            series_id: Optional query parameter. Leave out. Each country has one series.

        Returns:
            MoneySupplyLatest: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("period", period, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "series_id", series_id, "single", required=False, decimal=False
            )
        )
        return self._transport.request(
            "GET",
            encode_path("/v1/economics/{country}/money-supply", {"country": country}),
            _query,
            None,
            models.decode_MoneySupplyLatest,
        )

    def money_supply_history(
        self,
        country: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        series_id: str | None = None,
        start: str | None = None,
    ) -> models.MoneySupplyHistory:
        """Get Money Supply History

        Monthly money supply, oldest first: broad money, the stock at month end, in whole units of the national currency, not seasonally adjusted. The International Monetary Fund distributes the series and `source` names the original publisher. The data is free from the IMF. Source: International Monetary Fund, Monetary and Financial Statistics (MFS), Monetary Aggregates.

        Stability: stable.

        Args:
            country: Required path parameter. Uppercase three-letter country code from the coverage list.
            cursor: Optional query parameter. The next_cursor from the previous page.
            end: Optional query parameter. Last month to include, YYYY-MM.
            limit: Optional query parameter. Maximum periods per page.
            series_id: Optional query parameter. Leave out. Each country has one series.
            start: Optional query parameter. First month to include, YYYY-MM.

        Returns:
            MoneySupplyHistory: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "series_id", series_id, "single", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        return self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/money-supply/observations",
                {"country": country},
            ),
            _query,
            None,
            models.decode_MoneySupplyHistory,
        )

    def money_supply_history_iter(
        self,
        country: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        series_id: str | None = None,
        start: str | None = None,
    ) -> Iterator[models.DepthObservation]:
        """Get Money Supply History

        Monthly money supply, oldest first: broad money, the stock at month end, in whole units of the national currency, not seasonally adjusted. The International Monetary Fund distributes the series and `source` names the original publisher. The data is free from the IMF. Source: International Monetary Fund, Monetary and Financial Statistics (MFS), Monetary Aggregates.

        Stability: stable.

        Args:
            country: Required path parameter. Uppercase three-letter country code from the coverage list.
            cursor: Optional query parameter. The next_cursor from the previous page.
            end: Optional query parameter. Last month to include, YYYY-MM.
            limit: Optional query parameter. Maximum periods per page.
            series_id: Optional query parameter. Leave out. Each country has one series.
            start: Optional query parameter. First month to include, YYYY-MM.

        Returns:
            Iterator[DepthObservation]: Items yielded lazily across pages.
        """

        def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.DepthObservation], str | None]:
            result = self.money_supply_history(
                country=country,
                cursor=next_cursor,
                end=end,
                limit=limit,
                series_id=series_id,
                start=start,
            )
            return [item for item in result.observations], result.next_cursor

        return iterate(page, cursor)

    def policy_rate(
        self, country: str, *, date: str | None = None
    ) -> models.PolicyRate:
        """Get Policy Rate

        Stability: stable.

        Args:
            country: Required path parameter. Use an uppercase ISO alpha-3 code for `country`.
            date: Optional query parameter.

        Returns:
            PolicyRate: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("date", date, "single", required=False, decimal=False)
        )
        return self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/central-bank/policy-rate", {"country": country}
            ),
            _query,
            None,
            models.decode_PolicyRate,
        )

    def policy_rate_history(
        self,
        country: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        start: str | None = None,
    ) -> models.PolicyRateHistoryResponse:
        """Get Policy Rate History

        Stability: stable.

        Args:
            country: Required path parameter. Use an uppercase ISO alpha-3 code for `country`.
            cursor: Optional query parameter.
            end: Optional query parameter.
            limit: Optional query parameter.
            start: Optional query parameter.

        Returns:
            PolicyRateHistoryResponse: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        return self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/central-bank/policy-rate/history",
                {"country": country},
            ),
            _query,
            None,
            models.decode_PolicyRateHistoryResponse,
        )

    def policy_rate_history_iter(
        self,
        country: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        start: str | None = None,
    ) -> Iterator[models.PolicyRateObservation]:
        """Get Policy Rate History

        Stability: stable.

        Args:
            country: Required path parameter. Use an uppercase ISO alpha-3 code for `country`.
            cursor: Optional query parameter.
            end: Optional query parameter.
            limit: Optional query parameter.
            start: Optional query parameter.

        Returns:
            Iterator[PolicyRateObservation]: Items yielded lazily across pages.
        """

        def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.PolicyRateObservation], str | None]:
            result = self.policy_rate_history(
                country=country, cursor=next_cursor, end=end, limit=limit, start=start
            )
            return [item for item in result.observations], result.next_cursor

        return iterate(page, cursor)

    def population_history(
        self,
        country: str,
        *,
        as_of: str | None = None,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        start: str | None = None,
        version: str | None = None,
    ) -> models.PopulationHistory:
        """Get Population History

        Total population by year, oldest first: mid-year estimates in persons, from 1960.

        Stability: stable.

        Args:
            country: Required path parameter. Uppercase three-letter country code, for example USA.
            as_of: Optional query parameter. The series as published up to the end of this UTC day.
            cursor: Optional query parameter. The next_cursor from the previous page.
            end: Optional query parameter. Last period to include: YYYY, YYYY-MM or YYYY-QN.
            limit: Optional query parameter. Maximum periods per page.
            start: Optional query parameter. First period to include: YYYY, YYYY-MM or YYYY-QN.
            version: Optional query parameter. first_reported: the first value stored per period.

        Returns:
            PopulationHistory: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("as_of", as_of, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("version", version, "single", required=False, decimal=False)
        )
        return self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/population/observations", {"country": country}
            ),
            _query,
            None,
            models.decode_PopulationHistory,
        )

    def population_history_iter(
        self,
        country: str,
        *,
        as_of: str | None = None,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        start: str | None = None,
        version: str | None = None,
    ) -> Iterator[models.PopulationHistoryObservation]:
        """Get Population History

        Total population by year, oldest first: mid-year estimates in persons, from 1960.

        Stability: stable.

        Args:
            country: Required path parameter. Uppercase three-letter country code, for example USA.
            as_of: Optional query parameter. The series as published up to the end of this UTC day.
            cursor: Optional query parameter. The next_cursor from the previous page.
            end: Optional query parameter. Last period to include: YYYY, YYYY-MM or YYYY-QN.
            limit: Optional query parameter. Maximum periods per page.
            start: Optional query parameter. First period to include: YYYY, YYYY-MM or YYYY-QN.
            version: Optional query parameter. first_reported: the first value stored per period.

        Returns:
            Iterator[PopulationHistoryObservation]: Items yielded lazily across pages.
        """

        def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.PopulationHistoryObservation], str | None]:
            result = self.population_history(
                country=country,
                as_of=as_of,
                cursor=next_cursor,
                end=end,
                limit=limit,
                start=start,
                version=version,
            )
            return [item for item in result.observations], result.next_cursor

        return iterate(page, cursor)

    def producer_prices(
        self, country: str, *, period: str | None = None, series_id: str | None = None
    ) -> models.ProducerPricesLatest:
        """Get Producer Prices

        Latest monthly producer price index for a country, or one month with `period`.

        Stability: stable.

        Args:
            country: Required path parameter. Uppercase three-letter country code from the coverage list.
            period: Optional query parameter. Month to read, YYYY-MM. Omit it for the latest month.
            series_id: Optional query parameter. Leave out. Each country has one series.

        Returns:
            ProducerPricesLatest: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("period", period, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "series_id", series_id, "single", required=False, decimal=False
            )
        )
        return self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/producer-prices", {"country": country}
            ),
            _query,
            None,
            models.decode_ProducerPricesLatest,
        )

    def producer_prices_history(
        self,
        country: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        series_id: str | None = None,
        start: str | None = None,
    ) -> models.ProducerPricesHistory:
        """Get Producer Prices History

        Monthly producer price index, oldest first.

        Stability: stable.

        Args:
            country: Required path parameter. Uppercase three-letter country code from the coverage list.
            cursor: Optional query parameter. The next_cursor from the previous page.
            end: Optional query parameter. Last month to include, YYYY-MM.
            limit: Optional query parameter. Maximum months per page.
            series_id: Optional query parameter. Leave out. Each country has one series.
            start: Optional query parameter. First month to include, YYYY-MM.

        Returns:
            ProducerPricesHistory: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "series_id", series_id, "single", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        return self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/producer-prices/observations",
                {"country": country},
            ),
            _query,
            None,
            models.decode_ProducerPricesHistory,
        )

    def producer_prices_history_iter(
        self,
        country: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        series_id: str | None = None,
        start: str | None = None,
    ) -> Iterator[models.IndustrialObservation]:
        """Get Producer Prices History

        Monthly producer price index, oldest first.

        Stability: stable.

        Args:
            country: Required path parameter. Uppercase three-letter country code from the coverage list.
            cursor: Optional query parameter. The next_cursor from the previous page.
            end: Optional query parameter. Last month to include, YYYY-MM.
            limit: Optional query parameter. Maximum months per page.
            series_id: Optional query parameter. Leave out. Each country has one series.
            start: Optional query parameter. First month to include, YYYY-MM.

        Returns:
            Iterator[IndustrialObservation]: Items yielded lazily across pages.
        """

        def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.IndustrialObservation], str | None]:
            result = self.producer_prices_history(
                country=country,
                cursor=next_cursor,
                end=end,
                limit=limit,
                series_id=series_id,
                start=start,
            )
            return [item for item in result.observations], result.next_cursor

        return iterate(page, cursor)

    def property_prices(
        self, country: str, *, period: str | None = None, series_id: str | None = None
    ) -> models.PropertyPricesLatest:
        """Get Property Prices

        Latest quarterly house price index for a country, or one quarter with `period`. The index level by default; the quarter on quarter or year on year change, calculated by Narwhal from the index, with `series_id`.

        Stability: stable.

        Args:
            country: Required path parameter. Uppercase three-letter country code from the coverage list.
            period: Optional query parameter. Quarter to read, YYYY-Qn, for example 2026-Q2. Omit it for the latest quarter.
            series_id: Optional query parameter. Leave out for the index level. Pass a rate series id to read the quarter on quarter or year on year change. Find it with GET /v1/economics/{country}/series?family=property-prices: the series with unit percent.

        Returns:
            PropertyPricesLatest: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("period", period, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "series_id", series_id, "single", required=False, decimal=False
            )
        )
        return self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/property-prices", {"country": country}
            ),
            _query,
            None,
            models.decode_PropertyPricesLatest,
        )

    def property_prices_history(
        self,
        country: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        series_id: str | None = None,
        start: str | None = None,
    ) -> models.PropertyPricesHistory:
        """Get Property Prices History

        Quarterly house price index, oldest first. The index level by default; the quarter on quarter or year on year change, calculated by Narwhal from the index, with `series_id`.

        Stability: stable.

        Args:
            country: Required path parameter. Uppercase three-letter country code from the coverage list.
            cursor: Optional query parameter. The next_cursor from the previous page.
            end: Optional query parameter. Last quarter to include, YYYY-Qn.
            limit: Optional query parameter. Maximum quarters per page.
            series_id: Optional query parameter. Leave out for the index level. Pass a rate series id to read the quarter on quarter or year on year change. Find it with GET /v1/economics/{country}/series?family=property-prices: the series with unit percent.
            start: Optional query parameter. First quarter to include, YYYY-Qn.

        Returns:
            PropertyPricesHistory: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "series_id", series_id, "single", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        return self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/property-prices/observations",
                {"country": country},
            ),
            _query,
            None,
            models.decode_PropertyPricesHistory,
        )

    def property_prices_history_iter(
        self,
        country: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        series_id: str | None = None,
        start: str | None = None,
    ) -> Iterator[models.SignedDepthObservation]:
        """Get Property Prices History

        Quarterly house price index, oldest first. The index level by default; the quarter on quarter or year on year change, calculated by Narwhal from the index, with `series_id`.

        Stability: stable.

        Args:
            country: Required path parameter. Uppercase three-letter country code from the coverage list.
            cursor: Optional query parameter. The next_cursor from the previous page.
            end: Optional query parameter. Last quarter to include, YYYY-Qn.
            limit: Optional query parameter. Maximum quarters per page.
            series_id: Optional query parameter. Leave out for the index level. Pass a rate series id to read the quarter on quarter or year on year change. Find it with GET /v1/economics/{country}/series?family=property-prices: the series with unit percent.
            start: Optional query parameter. First quarter to include, YYYY-Qn.

        Returns:
            Iterator[SignedDepthObservation]: Items yielded lazily across pages.
        """

        def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.SignedDepthObservation], str | None]:
            result = self.property_prices_history(
                country=country,
                cursor=next_cursor,
                end=end,
                limit=limit,
                series_id=series_id,
                start=start,
            )
            return [item for item in result.observations], result.next_cursor

        return iterate(page, cursor)

    def rate_decisions(
        self,
        country: str,
        *,
        end: str | None = None,
        limit: int | None = None,
        start: str | None = None,
    ) -> models.RateDecisions:
        """Central bank rate decisions

        What the country's central bank decided at each meeting, newest first, holds included. This is not the rate in force: for that, use policy-rate. `action` is null when the bank's page did not state the move; null is not a hold. A member of a union (euro area, WAEMU, CEMAC, ECCU, CBCS, IEOM) gets the union's decision with `from_union` set. `coverage` says why a country has no decisions: it follows another country, its bank sets no policy rate, or we have no trusted source yet. Every economy we track gets a 200 with an empty `decisions` list in those cases; a country we do not track is not found.

        Stability: stable.

        Args:
            country: Required path parameter. An uppercase ISO 3166-1 alpha-3 country code, or the id of a union: `EMU`, `WAEMU`, `CEMAC`, `ECCU`, `CBCS` or `IEOM`. `EA20` is another name for `EMU`, and the response then shows `EMU`. A member of a union gets the union's decisions, see Union members.
            end: Optional query parameter.
            limit: Optional query parameter.
            start: Optional query parameter.

        Returns:
            RateDecisions: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        return self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/central-bank/decisions", {"country": country}
            ),
            _query,
            None,
            models.decode_RateDecisions,
        )

    def real_gdp(
        self, country: str, *, period: str | None = None, series_id: str | None = None
    ) -> models.RealGdpLatest:
        """Get Depth Latest

        Stability: stable.

        Args:
            country: Required path parameter.
            period: Optional query parameter.
            series_id: Optional query parameter.

        Returns:
            RealGdpLatest: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("period", period, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "series_id", series_id, "single", required=False, decimal=False
            )
        )
        return self._transport.request(
            "GET",
            encode_path("/v1/economics/{country}/real-gdp", {"country": country}),
            _query,
            None,
            models.decode_RealGdpLatest,
        )

    def real_gdp_history(
        self,
        country: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        series_id: str | None = None,
        start: str | None = None,
    ) -> models.RealGdpHistory:
        """Get Depth History

        Stability: stable.

        Args:
            country: Required path parameter.
            cursor: Optional query parameter.
            end: Optional query parameter.
            limit: Optional query parameter.
            series_id: Optional query parameter.
            start: Optional query parameter.

        Returns:
            RealGdpHistory: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "series_id", series_id, "single", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        return self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/real-gdp/observations", {"country": country}
            ),
            _query,
            None,
            models.decode_RealGdpHistory,
        )

    def real_gdp_history_iter(
        self,
        country: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        series_id: str | None = None,
        start: str | None = None,
    ) -> Iterator[models.DepthObservation]:
        """Get Depth History

        Stability: stable.

        Args:
            country: Required path parameter.
            cursor: Optional query parameter.
            end: Optional query parameter.
            limit: Optional query parameter.
            series_id: Optional query parameter.
            start: Optional query parameter.

        Returns:
            Iterator[DepthObservation]: Items yielded lazily across pages.
        """

        def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.DepthObservation], str | None]:
            result = self.real_gdp_history(
                country=country,
                cursor=next_cursor,
                end=end,
                limit=limit,
                series_id=series_id,
                start=start,
            )
            return [item for item in result.observations], result.next_cursor

        return iterate(page, cursor)

    def reference_rates(self, country: str) -> models.ReferenceRates:
        """Get Reference Rates

        Stability: stable.

        Args:
            country: Required path parameter. ISO 3166 alpha-3 country code, or EMU for the euro area, for example USA.

        Returns:
            ReferenceRates: Decoded response with header metadata.
        """
        _query: Query = []
        return self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/reference-rates", {"country": country}
            ),
            _query,
            None,
            models.decode_ReferenceRates,
        )

    def regional_cpi(
        self, country: str, region: str, *, period: str | None = None
    ) -> models.RegionalCpi:
        """Get Regional CPI

        Latest headline consumer price index of one Malaysian state or federal territory. The United States has no regional CPI (404). `index_base` names the base, for example 2010=100. Only the latest period is available for now: omit `period` or send exactly the latest, an earlier one is 404.

        Stability: stable.

        Args:
            country: Required path parameter. Uppercase three-letter country code. MYS is the only country with a regional CPI.
            region: Required path parameter. Uppercase ISO 3166-2 region code that belongs to `country`, for example MY-10 (Selangor) or US-CA (California).
            period: Optional query parameter. Period to read: YYYY-MM. Omit it for the latest period.

        Returns:
            RegionalCpi: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("period", period, "single", required=False, decimal=False)
        )
        return self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/regions/{region}/cpi",
                {"country": country, "region": region},
            ),
            _query,
            None,
            models.decode_RegionalCpi,
        )

    def regional_gdp(
        self, country: str, region: str, *, period: str | None = None
    ) -> models.RegionalGdp:
        """Get Regional GDP

        Latest GDP of one Malaysian state or federal territory (annual, constant 2015 prices, MYR) or one US state or DC (quarterly, current prices, seasonally adjusted at annual rates, USD). Putrajaya (MY-16) has no GDP of its own: DOSM counts it inside Kuala Lumpur (MY-14), so it is 404. Only the latest period is available for now: omit `period` or send exactly the latest, an earlier one is 404.

        Stability: stable.

        Args:
            country: Required path parameter. Uppercase three-letter country code: MYS or USA.
            region: Required path parameter. Uppercase ISO 3166-2 region code that belongs to `country`, for example MY-10 (Selangor) or US-CA (California).
            period: Optional query parameter. Period to read: YYYY for Malaysia, YYYY-QN for the United States. Omit it for the latest period.

        Returns:
            RegionalGdp: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("period", period, "single", required=False, decimal=False)
        )
        return self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/regions/{region}/gdp",
                {"country": country, "region": region},
            ),
            _query,
            None,
            models.decode_RegionalGdp,
        )

    def get_release(
        self, release_id: str, *, version_id: str | None = None
    ) -> models.EconomicReleaseDetail:
        """Get Economic Release

        One release calendar entry by release ID.

        Stability: stable.

        Args:
            release_id: Required path parameter. Release ID (UUID).
            version_id: Optional query parameter. Immutable release version to read. Omit it for the current one.

        Returns:
            EconomicReleaseDetail: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query(
                "version_id", version_id, "single", required=False, decimal=False
            )
        )
        return self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/calendar/{release_id}", {"release_id": release_id}
            ),
            _query,
            None,
            models.decode_EconomicReleaseDetail,
        )

    def remittances(self, country: str) -> models.CapitalFlow:
        """Get Remittances

        Stability: stable.

        Args:
            country: Required path parameter. ISO 3166 alpha-3 country code, for example DEU.

        Returns:
            CapitalFlow: Decoded response with header metadata.
        """
        _query: Query = []
        return self._transport.request(
            "GET",
            encode_path("/v1/economics/{country}/remittances", {"country": country}),
            _query,
            None,
            models.decode_CapitalFlow,
        )

    def remittances_history(
        self, country: str, *, end: str | None = None, start: str | None = None
    ) -> models.CapitalFlowHistory:
        """Get Remittances History

        Stability: stable.

        Args:
            country: Required path parameter. ISO 3166 alpha-3 country code, for example DEU.
            end: Optional query parameter.
            start: Optional query parameter.

        Returns:
            CapitalFlowHistory: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        return self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/remittances/observations", {"country": country}
            ),
            _query,
            None,
            models.decode_CapitalFlowHistory,
        )

    def retail_sales(
        self, country: str, *, period: str | None = None, series_id: str | None = None
    ) -> models.RetailSalesLatest:
        """Get Retail Sales

        Latest monthly retail sales volume index for a country, or one month with `period`.

        Stability: stable.

        Args:
            country: Required path parameter. Uppercase three-letter country code from the coverage list.
            period: Optional query parameter. Month to read, YYYY-MM. Omit it for the latest month.
            series_id: Optional query parameter. Leave out. Each country has one series.

        Returns:
            RetailSalesLatest: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("period", period, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "series_id", series_id, "single", required=False, decimal=False
            )
        )
        return self._transport.request(
            "GET",
            encode_path("/v1/economics/{country}/retail-sales", {"country": country}),
            _query,
            None,
            models.decode_RetailSalesLatest,
        )

    def retail_sales_history(
        self,
        country: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        series_id: str | None = None,
        start: str | None = None,
    ) -> models.RetailSalesHistory:
        """Get Retail Sales History

        Monthly retail sales volume index, oldest first.

        Stability: stable.

        Args:
            country: Required path parameter. Uppercase three-letter country code from the coverage list.
            cursor: Optional query parameter. The next_cursor from the previous page.
            end: Optional query parameter. Last month to include, YYYY-MM.
            limit: Optional query parameter. Maximum months per page.
            series_id: Optional query parameter. Leave out. Each country has one series.
            start: Optional query parameter. First month to include, YYYY-MM.

        Returns:
            RetailSalesHistory: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "series_id", series_id, "single", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        return self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/retail-sales/observations",
                {"country": country},
            ),
            _query,
            None,
            models.decode_RetailSalesHistory,
        )

    def retail_sales_history_iter(
        self,
        country: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        series_id: str | None = None,
        start: str | None = None,
    ) -> Iterator[models.RetailObservation]:
        """Get Retail Sales History

        Monthly retail sales volume index, oldest first.

        Stability: stable.

        Args:
            country: Required path parameter. Uppercase three-letter country code from the coverage list.
            cursor: Optional query parameter. The next_cursor from the previous page.
            end: Optional query parameter. Last month to include, YYYY-MM.
            limit: Optional query parameter. Maximum months per page.
            series_id: Optional query parameter. Leave out. Each country has one series.
            start: Optional query parameter. First month to include, YYYY-MM.

        Returns:
            Iterator[RetailObservation]: Items yielded lazily across pages.
        """

        def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.RetailObservation], str | None]:
            result = self.retail_sales_history(
                country=country,
                cursor=next_cursor,
                end=end,
                limit=limit,
                series_id=series_id,
                start=start,
            )
            return [item for item in result.observations], result.next_cursor

        return iterate(page, cursor)

    def tax_rates(self, country: str) -> models.TaxRates:
        """A country's headline tax rates

        The corporate income tax, VAT and top personal income tax rate of one country, each with its year and source. A rate we do not hold is null.

        Stability: stable.

        Args:
            country: Required path parameter. ISO 3166 alpha-3 country code, for example DEU.

        Returns:
            TaxRates: Decoded response with header metadata.
        """
        _query: Query = []
        return self._transport.request(
            "GET",
            encode_path("/v1/economics/{country}/tax-rates", {"country": country}),
            _query,
            None,
            models.decode_TaxRates,
        )

    def trade(
        self, country: str, *, period: str | None = None, version_id: str | None = None
    ) -> models.TradeSummary:
        """Get Trade

        Latest merchandise trade for a country, or one period with `period`.

        Stability: stable.

        Args:
            country: Required path parameter. Uppercase three-letter country code, for example USA.
            period: Optional query parameter. Period to read: YYYY or YYYY-MM. Omit it for the latest period.
            version_id: Optional query parameter. Immutable publication version to read. Omit it for the current version.

        Returns:
            TradeSummary: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("period", period, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "version_id", version_id, "single", required=False, decimal=False
            )
        )
        return self._transport.request(
            "GET",
            encode_path("/v1/economics/{country}/trade", {"country": country}),
            _query,
            None,
            models.decode_TradeSummary,
        )

    def trade_history(
        self,
        country: str,
        *,
        as_of: str | None = None,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        start: str | None = None,
        version: str | None = None,
    ) -> models.TradeHistory:
        """Get Trade History

        The merchandise trade by period, oldest first.

        Stability: stable.

        Args:
            country: Required path parameter. Uppercase three-letter country code, for example USA.
            as_of: Optional query parameter. The series as published up to the end of this UTC day.
            cursor: Optional query parameter. The next_cursor from the previous page.
            end: Optional query parameter. Last period to include: YYYY, YYYY-MM or YYYY-QN.
            limit: Optional query parameter. Maximum periods per page.
            start: Optional query parameter. First period to include: YYYY, YYYY-MM or YYYY-QN.
            version: Optional query parameter. first_reported: the first value stored per period.

        Returns:
            TradeHistory: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("as_of", as_of, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("version", version, "single", required=False, decimal=False)
        )
        return self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/trade/observations", {"country": country}
            ),
            _query,
            None,
            models.decode_TradeHistory,
        )

    def trade_history_iter(
        self,
        country: str,
        *,
        as_of: str | None = None,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        start: str | None = None,
        version: str | None = None,
    ) -> Iterator[models.TradeHistoryObservation]:
        """Get Trade History

        The merchandise trade by period, oldest first.

        Stability: stable.

        Args:
            country: Required path parameter. Uppercase three-letter country code, for example USA.
            as_of: Optional query parameter. The series as published up to the end of this UTC day.
            cursor: Optional query parameter. The next_cursor from the previous page.
            end: Optional query parameter. Last period to include: YYYY, YYYY-MM or YYYY-QN.
            limit: Optional query parameter. Maximum periods per page.
            start: Optional query parameter. First period to include: YYYY, YYYY-MM or YYYY-QN.
            version: Optional query parameter. first_reported: the first value stored per period.

        Returns:
            Iterator[TradeHistoryObservation]: Items yielded lazily across pages.
        """

        def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.TradeHistoryObservation], str | None]:
            result = self.trade_history(
                country=country,
                as_of=as_of,
                cursor=next_cursor,
                end=end,
                limit=limit,
                start=start,
                version=version,
            )
            return [item for item in result.observations], result.next_cursor

        return iterate(page, cursor)

    def trade_prices(self, country: str) -> models.TradePrices:
        """Get Trade Prices

        Stability: stable.

        Args:
            country: Required path parameter. ISO 3166 alpha-3 country code, for example DEU.

        Returns:
            TradePrices: Decoded response with header metadata.
        """
        _query: Query = []
        return self._transport.request(
            "GET",
            encode_path("/v1/economics/{country}/trade-prices", {"country": country}),
            _query,
            None,
            models.decode_TradePrices,
        )

    def trade_prices_history(
        self,
        country: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        start: str | None = None,
    ) -> models.TradePricesHistory:
        """Get Trade Prices History

        Stability: stable.

        Args:
            country: Required path parameter. ISO 3166 alpha-3 country code, for example DEU.
            cursor: Optional query parameter.
            end: Optional query parameter.
            limit: Optional query parameter.
            start: Optional query parameter.

        Returns:
            TradePricesHistory: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        return self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/trade-prices/observations",
                {"country": country},
            ),
            _query,
            None,
            models.decode_TradePricesHistory,
        )

    def trade_prices_history_iter(
        self,
        country: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        start: str | None = None,
    ) -> Iterator[models.TradePricesObservation]:
        """Get Trade Prices History

        Stability: stable.

        Args:
            country: Required path parameter. ISO 3166 alpha-3 country code, for example DEU.
            cursor: Optional query parameter.
            end: Optional query parameter.
            limit: Optional query parameter.
            start: Optional query parameter.

        Returns:
            Iterator[TradePricesObservation]: Items yielded lazily across pages.
        """

        def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.TradePricesObservation], str | None]:
            result = self.trade_prices_history(
                country=country, cursor=next_cursor, end=end, limit=limit, start=start
            )
            return [item for item in result.observations], result.next_cursor

        return iterate(page, cursor)

    def unemployment(
        self, country: str, *, period: str | None = None, version_id: str | None = None
    ) -> models.Unemployment:
        """Get Unemployment

        Latest unemployment rate for a country, or one period with `period`.

        Stability: stable.

        Args:
            country: Required path parameter. Uppercase three-letter country code, for example USA.
            period: Optional query parameter. Period to read: YYYY-MM, or YYYY-QN for a country that publishes the series quarterly. Omit it for the latest period.
            version_id: Optional query parameter. Immutable publication version to read. Omit it for the current version.

        Returns:
            Unemployment: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("period", period, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "version_id", version_id, "single", required=False, decimal=False
            )
        )
        return self._transport.request(
            "GET",
            encode_path("/v1/economics/{country}/unemployment", {"country": country}),
            _query,
            None,
            models.decode_Unemployment,
        )

    def unemployment_history(
        self,
        country: str,
        *,
        as_of: str | None = None,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        start: str | None = None,
        version: str | None = None,
    ) -> models.UnemploymentHistory:
        """Get Unemployment History

        The unemployment rate by period, oldest first.

        Stability: stable.

        Args:
            country: Required path parameter. Uppercase three-letter country code, for example USA.
            as_of: Optional query parameter. The series as published up to the end of this UTC day.
            cursor: Optional query parameter. The next_cursor from the previous page.
            end: Optional query parameter. Last period to include: YYYY, YYYY-MM or YYYY-QN.
            limit: Optional query parameter. Maximum periods per page.
            start: Optional query parameter. First period to include: YYYY, YYYY-MM or YYYY-QN.
            version: Optional query parameter. first_reported: the first value stored per period.

        Returns:
            UnemploymentHistory: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("as_of", as_of, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("version", version, "single", required=False, decimal=False)
        )
        return self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/unemployment/observations",
                {"country": country},
            ),
            _query,
            None,
            models.decode_UnemploymentHistory,
        )

    def unemployment_history_iter(
        self,
        country: str,
        *,
        as_of: str | None = None,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        start: str | None = None,
        version: str | None = None,
    ) -> Iterator[models.UnemploymentHistoryObservation]:
        """Get Unemployment History

        The unemployment rate by period, oldest first.

        Stability: stable.

        Args:
            country: Required path parameter. Uppercase three-letter country code, for example USA.
            as_of: Optional query parameter. The series as published up to the end of this UTC day.
            cursor: Optional query parameter. The next_cursor from the previous page.
            end: Optional query parameter. Last period to include: YYYY, YYYY-MM or YYYY-QN.
            limit: Optional query parameter. Maximum periods per page.
            start: Optional query parameter. First period to include: YYYY, YYYY-MM or YYYY-QN.
            version: Optional query parameter. first_reported: the first value stored per period.

        Returns:
            Iterator[UnemploymentHistoryObservation]: Items yielded lazily across pages.
        """

        def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.UnemploymentHistoryObservation], str | None]:
            result = self.unemployment_history(
                country=country,
                as_of=as_of,
                cursor=next_cursor,
                end=end,
                limit=limit,
                start=start,
                version=version,
            )
            return [item for item in result.observations], result.next_cursor

        return iterate(page, cursor)

    def wages(self, country: str) -> models.Wages:
        """Get Wages

        Stability: stable.

        Args:
            country: Required path parameter. ISO 3166 alpha-3 country code, for example DEU.

        Returns:
            Wages: Decoded response with header metadata.
        """
        _query: Query = []
        return self._transport.request(
            "GET",
            encode_path("/v1/economics/{country}/wages", {"country": country}),
            _query,
            None,
            models.decode_Wages,
        )

    def wages_history(
        self,
        country: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        start: str | None = None,
    ) -> models.WagesHistory:
        """Get Wages History

        Stability: stable.

        Args:
            country: Required path parameter. ISO 3166 alpha-3 country code, for example DEU.
            cursor: Optional query parameter.
            end: Optional query parameter.
            limit: Optional query parameter.
            start: Optional query parameter.

        Returns:
            WagesHistory: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        return self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/wages/observations", {"country": country}
            ),
            _query,
            None,
            models.decode_WagesHistory,
        )

    def wages_history_iter(
        self,
        country: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        start: str | None = None,
    ) -> Iterator[models.WagesObservation]:
        """Get Wages History

        Stability: stable.

        Args:
            country: Required path parameter. ISO 3166 alpha-3 country code, for example DEU.
            cursor: Optional query parameter.
            end: Optional query parameter.
            limit: Optional query parameter.
            start: Optional query parameter.

        Returns:
            Iterator[WagesObservation]: Items yielded lazily across pages.
        """

        def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.WagesObservation], str | None]:
            result = self.wages_history(
                country=country, cursor=next_cursor, end=end, limit=limit, start=start
            )
            return [item for item in result.observations], result.next_cursor

        return iterate(page, cursor)

    def yield_curve(
        self,
        country: str,
        *,
        curve_type: str | None = None,
        date: str | None = None,
        maturity: builtins.list[str] | None = None,
        spreads: bool | None = None,
        version_id: str | None = None,
    ) -> models.YieldCurve:
        """Get Yield Curve

        Government bond yield curve for one source date, in percent. `curve_type` shows how the country's source defines the curve. Omit `date` for the latest curve. Switzerland (CHE) is the Swiss National Bank's spot rates, added monthly, so its latest date can be a month old.

        Stability: stable.

        Args:
            country: Required path parameter. Uppercase three-letter country code, for example USA.
            curve_type: Optional query parameter.
            date: Optional query parameter. Source date, YYYY-MM-DD. Omit it for the latest curve.
            maturity: Optional query parameter. Comma-separated maturities to return, for example 2y,10y. Omit for all.
            spreads: Optional query parameter.
            version_id: Optional query parameter. Immutable publication version to read. Omit it for the current one.

        Returns:
            YieldCurve: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query(
                "curve_type", curve_type, "single", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query("date", date, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "maturity", maturity, "comma_join", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query("spreads", spreads, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "version_id", version_id, "single", required=False, decimal=False
            )
        )
        return self._transport.request(
            "GET",
            encode_path("/v1/economics/{country}/yield-curve", {"country": country}),
            _query,
            None,
            models.decode_YieldCurve,
        )

    def yield_curve_history(
        self,
        country: str,
        *,
        as_of: str | None = None,
        cursor: str | None = None,
        curve_type: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        maturity: builtins.list[str] | None = None,
        start: str | None = None,
    ) -> models.YieldCurveHistoryResponse:
        """Get Yield Curve History

        Government bond yield curves by source date, oldest first, in percent.

        Stability: stable.

        Args:
            country: Required path parameter. Uppercase three-letter country code, for example USA.
            as_of: Optional query parameter. The curves as published up to the end of this UTC day.
            cursor: Optional query parameter. The next_cursor from the previous page.
            curve_type: Optional query parameter.
            end: Optional query parameter. Last source date to include, YYYY-MM-DD.
            limit: Optional query parameter. Maximum rows per page.
            maturity: Optional query parameter. Comma-separated maturities to return, for example 2y,10y. Omit for all.
            start: Optional query parameter. First source date to include, YYYY-MM-DD.

        Returns:
            YieldCurveHistoryResponse: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("as_of", as_of, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "curve_type", curve_type, "single", required=False, decimal=False
            )
        )
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "maturity", maturity, "comma_join", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        return self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/yield-curve/history", {"country": country}
            ),
            _query,
            None,
            models.decode_YieldCurveHistoryResponse,
        )

    def yield_curve_history_iter(
        self,
        country: str,
        *,
        as_of: str | None = None,
        cursor: str | None = None,
        curve_type: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        maturity: builtins.list[str] | None = None,
        start: str | None = None,
    ) -> Iterator[models.YieldCurveHistoryObservation]:
        """Get Yield Curve History

        Government bond yield curves by source date, oldest first, in percent.

        Stability: stable.

        Args:
            country: Required path parameter. Uppercase three-letter country code, for example USA.
            as_of: Optional query parameter. The curves as published up to the end of this UTC day.
            cursor: Optional query parameter. The next_cursor from the previous page.
            curve_type: Optional query parameter.
            end: Optional query parameter. Last source date to include, YYYY-MM-DD.
            limit: Optional query parameter. Maximum rows per page.
            maturity: Optional query parameter. Comma-separated maturities to return, for example 2y,10y. Omit for all.
            start: Optional query parameter. First source date to include, YYYY-MM-DD.

        Returns:
            Iterator[YieldCurveHistoryObservation]: Items yielded lazily across pages.
        """

        def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.YieldCurveHistoryObservation], str | None]:
            result = self.yield_curve_history(
                country=country,
                as_of=as_of,
                cursor=next_cursor,
                curve_type=curve_type,
                end=end,
                limit=limit,
                maturity=maturity,
                start=start,
            )
            return [item for item in result.observations], result.next_cursor

        return iterate(page, cursor)

    def youth_unemployment(self, country: str) -> models.YouthUnemployment:
        """Get Youth Unemployment

        Stability: stable.

        Args:
            country: Required path parameter. ISO 3166 alpha-3 country code, for example DEU.

        Returns:
            YouthUnemployment: Decoded response with header metadata.
        """
        _query: Query = []
        return self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/youth-unemployment", {"country": country}
            ),
            _query,
            None,
            models.decode_YouthUnemployment,
        )

    def youth_unemployment_history(
        self,
        country: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        start: str | None = None,
    ) -> models.YouthUnemploymentHistory:
        """Get Youth Unemployment History

        Stability: stable.

        Args:
            country: Required path parameter. ISO 3166 alpha-3 country code, for example DEU.
            cursor: Optional query parameter.
            end: Optional query parameter.
            limit: Optional query parameter.
            start: Optional query parameter.

        Returns:
            YouthUnemploymentHistory: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        return self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/youth-unemployment/observations",
                {"country": country},
            ),
            _query,
            None,
            models.decode_YouthUnemploymentHistory,
        )

    def youth_unemployment_history_iter(
        self,
        country: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        start: str | None = None,
    ) -> Iterator[models.YouthUnemploymentObservation]:
        """Get Youth Unemployment History

        Stability: stable.

        Args:
            country: Required path parameter. ISO 3166 alpha-3 country code, for example DEU.
            cursor: Optional query parameter.
            end: Optional query parameter.
            limit: Optional query parameter.
            start: Optional query parameter.

        Returns:
            Iterator[YouthUnemploymentObservation]: Items yielded lazily across pages.
        """

        def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.YouthUnemploymentObservation], str | None]:
            result = self.youth_unemployment_history(
                country=country, cursor=next_cursor, end=end, limit=limit, start=start
            )
            return [item for item in result.observations], result.next_cursor

        return iterate(page, cursor)

    def list_credit_ratings(self) -> models.CreditRatingList:
        """List credit ratings for all countries

        The credit rating and default spread of every country in the table, sorted by country code, with the month the table was updated.

        Stability: stable.

        Returns:
            CreditRatingList: Decoded response with header metadata.
        """
        _query: Query = []
        return self._transport.request(
            "GET",
            encode_path("/v1/economics/credit-rating", {}),
            _query,
            None,
            models.decode_CreditRatingList,
        )

    def list_equity_risk_premium(self) -> models.EquityRiskPremiumList:
        """List equity risk premiums for all countries

        The latest equity risk premium of every country that has one, sorted by country.

        Stability: stable.

        Returns:
            EquityRiskPremiumList: Decoded response with header metadata.
        """
        _query: Query = []
        return self._transport.request(
            "GET",
            encode_path("/v1/economics/equity-risk-premium", {}),
            _query,
            None,
            models.decode_EquityRiskPremiumList,
        )

    def list_releases(
        self,
        *,
        countries: builtins.list[str] | None = None,
        cursor: str | None = None,
        end_date: str | None = None,
        importance: builtins.list[str] | None = None,
        indicator: builtins.list[str] | None = None,
        limit: int | None = None,
        start_date: str | None = None,
    ) -> models.EconomicCalendar:
        """List Economic Releases

        Release calendar entries for the chosen countries within a date window. Each entry has `last_checked_at`, and `sources` shows the same time for each source calendar. Past releases of USA and DEU reach back to 2019, and GBR releases carry values from 2019.

        Stability: stable.

        Args:
            countries: Optional query parameter. Uppercase three-letter country codes (EMU for the euro area). Omit for all.
            cursor: Optional query parameter. The next_cursor from the previous page.
            end_date: Optional query parameter. Last date of the window.
            importance: Optional query parameter. Keep only releases of these importance levels; repeat for more than one.
            indicator: Optional query parameter. Keep only releases of these indicators: each value matches a release's topic (consumer_prices), its series_id or the concept of one of its values. Repeat for more than one.
            limit: Optional query parameter. Maximum rows per page.
            start_date: Optional query parameter. First date of the window.

        Returns:
            EconomicCalendar: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query(
                "countries", countries, "repeat", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("end_date", end_date, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "importance", importance, "repeat", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query(
                "indicator", indicator, "repeat", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "start_date", start_date, "single", required=False, decimal=False
            )
        )
        return self._transport.request(
            "GET",
            encode_path("/v1/economics/calendar", {}),
            _query,
            None,
            models.decode_EconomicCalendar,
        )

    def list_releases_iter(
        self,
        *,
        countries: builtins.list[str] | None = None,
        cursor: str | None = None,
        end_date: str | None = None,
        importance: builtins.list[str] | None = None,
        indicator: builtins.list[str] | None = None,
        limit: int | None = None,
        start_date: str | None = None,
    ) -> Iterator[models.EconomicReleaseSummary]:
        """List Economic Releases

        Release calendar entries for the chosen countries within a date window. Each entry has `last_checked_at`, and `sources` shows the same time for each source calendar. Past releases of USA and DEU reach back to 2019, and GBR releases carry values from 2019.

        Stability: stable.

        Args:
            countries: Optional query parameter. Uppercase three-letter country codes (EMU for the euro area). Omit for all.
            cursor: Optional query parameter. The next_cursor from the previous page.
            end_date: Optional query parameter. Last date of the window.
            importance: Optional query parameter. Keep only releases of these importance levels; repeat for more than one.
            indicator: Optional query parameter. Keep only releases of these indicators: each value matches a release's topic (consumer_prices), its series_id or the concept of one of its values. Repeat for more than one.
            limit: Optional query parameter. Maximum rows per page.
            start_date: Optional query parameter. First date of the window.

        Returns:
            Iterator[EconomicReleaseSummary]: Items yielded lazily across pages.
        """

        def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.EconomicReleaseSummary], str | None]:
            result = self.list_releases(
                countries=countries,
                cursor=next_cursor,
                end_date=end_date,
                importance=importance,
                indicator=indicator,
                limit=limit,
                start_date=start_date,
            )
            return [item for item in result.releases], result.next_cursor

        return iterate(page, cursor)

    def list_series(
        self,
        country: str,
        *,
        cursor: str | None = None,
        family: str | None = None,
        limit: int | None = None,
    ) -> models.SeriesPage:
        """List Depth Series

        Stability: stable.

        Args:
            country: Required path parameter. ISO 3166 alpha-3 country code, for example FRA.
            cursor: Optional query parameter.
            family: Optional query parameter.
            limit: Optional query parameter.

        Returns:
            SeriesPage: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("family", family, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        return self._transport.request(
            "GET",
            encode_path("/v1/economics/{country}/series", {"country": country}),
            _query,
            None,
            models.decode_SeriesPage,
        )

    def list_series_iter(
        self,
        country: str,
        *,
        cursor: str | None = None,
        family: str | None = None,
        limit: int | None = None,
    ) -> Iterator[models.SeriesPageItem]:
        """List Depth Series

        Stability: stable.

        Args:
            country: Required path parameter. ISO 3166 alpha-3 country code, for example FRA.
            cursor: Optional query parameter.
            family: Optional query parameter.
            limit: Optional query parameter.

        Returns:
            Iterator[SeriesPageItem]: Items yielded lazily across pages.
        """

        def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.SeriesPageItem], str | None]:
            result = self.list_series(
                country=country, cursor=next_cursor, family=family, limit=limit
            )
            return [item for item in result.series], result.next_cursor

        return iterate(page, cursor)

    def list_treasury_auctions(
        self,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        start: str | None = None,
        type: str | None = None,
    ) -> models.TreasuryAuctions:
        """US Treasury auction results

        Results of US Treasury auctions of bills, notes, bonds, cash management bills, TIPS and floating rate notes, newest first: amounts in US dollars, rates in percent, bid-to-cover and the bidder split. History from 1979; older auctions lack some figures. One call a page; a page with no auction is free. Source: US Department of the Treasury, TreasuryDirect.

        Stability: stable.

        Args:
            cursor: Optional query parameter. `next_cursor` of the page before. Send the same filters with it.
            end: Optional query parameter. Last auction date, YYYY-MM-DD.
            limit: Optional query parameter. Auctions in a page, 1 to 500.
            start: Optional query parameter. First auction date, YYYY-MM-DD.
            type: Optional query parameter. bill, note, bond, cmb (cash management bill), tips or frn. Omit it for every type.

        Returns:
            TreasuryAuctions: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("type", type, "single", required=False, decimal=False)
        )
        return self._transport.request(
            "GET",
            encode_path("/v1/economics/USA/treasury/auctions", {}),
            _query,
            None,
            models.decode_TreasuryAuctions,
        )

    def list_treasury_auctions_iter(
        self,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        start: str | None = None,
        type: str | None = None,
    ) -> Iterator[models.TreasuryAuction]:
        """US Treasury auction results

        Results of US Treasury auctions of bills, notes, bonds, cash management bills, TIPS and floating rate notes, newest first: amounts in US dollars, rates in percent, bid-to-cover and the bidder split. History from 1979; older auctions lack some figures. One call a page; a page with no auction is free. Source: US Department of the Treasury, TreasuryDirect.

        Stability: stable.

        Args:
            cursor: Optional query parameter. `next_cursor` of the page before. Send the same filters with it.
            end: Optional query parameter. Last auction date, YYYY-MM-DD.
            limit: Optional query parameter. Auctions in a page, 1 to 500.
            start: Optional query parameter. First auction date, YYYY-MM-DD.
            type: Optional query parameter. bill, note, bond, cmb (cash management bill), tips or frn. Omit it for every type.

        Returns:
            Iterator[TreasuryAuction]: Items yielded lazily across pages.
        """

        def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.TreasuryAuction], str | None]:
            result = self.list_treasury_auctions(
                cursor=next_cursor, end=end, limit=limit, start=start, type=type
            )
            return [item for item in result.auctions], result.next_cursor

        return iterate(page, cursor)

    def list_upcoming_treasury_auctions(
        self, *, type: str | None = None
    ) -> models.UpcomingTreasuryAuctions:
        """Announced US Treasury auctions

        US Treasury auctions that are announced and have no result yet, soonest first, with the offering amount, the dates and the bid deadline. One call; an empty list is free. Source: US Department of the Treasury, TreasuryDirect.

        Stability: stable.

        Args:
            type: Optional query parameter. bill, note, bond, cmb (cash management bill), tips or frn. Omit it for every type.

        Returns:
            UpcomingTreasuryAuctions: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("type", type, "single", required=False, decimal=False)
        )
        return self._transport.request(
            "GET",
            encode_path("/v1/economics/USA/treasury/auctions/upcoming", {}),
            _query,
            None,
            models.decode_UpcomingTreasuryAuctions,
        )

    def read_catalogue_latest_batch(self, *, ids: str) -> models.CatalogueBulkLatest:
        """Read Catalogue Latest Batch

        Stability: stable.

        Args:
            ids: Required query parameter.

        Returns:
            CatalogueBulkLatest: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(encode_query("ids", ids, "single", required=True, decimal=False))
        return self._transport.request(
            "GET",
            encode_path("/v1/economics/catalogue/latest", {}),
            _query,
            None,
            models.decode_CatalogueBulkLatest,
        )

    def read_catalogue_observations(
        self,
        *,
        cursor: str | None = None,
        end: str | None = None,
        id: str,
        limit: int | None = None,
        start: str | None = None,
    ) -> models.CatalogueHistory:
        """Read Catalogue History

        Stability: stable.

        Args:
            cursor: Optional query parameter.
            end: Optional query parameter.
            id: Required query parameter.
            limit: Optional query parameter.
            start: Optional query parameter.

        Returns:
            CatalogueHistory: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(encode_query("id", id, "single", required=True, decimal=False))
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        return self._transport.request(
            "GET",
            encode_path("/v1/economics/catalogue/series/observations", {}),
            _query,
            None,
            models.decode_CatalogueHistory,
        )

    def read_catalogue_observations_iter(
        self,
        *,
        cursor: str | None = None,
        end: str | None = None,
        id: str,
        limit: int | None = None,
        start: str | None = None,
    ) -> Iterator[models.ResourceObservation]:
        """Read Catalogue History

        Stability: stable.

        Args:
            cursor: Optional query parameter.
            end: Optional query parameter.
            id: Required query parameter.
            limit: Optional query parameter.
            start: Optional query parameter.

        Returns:
            Iterator[ResourceObservation]: Items yielded lazily across pages.
        """

        def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.ResourceObservation], str | None]:
            result = self.read_catalogue_observations(
                cursor=next_cursor, end=end, id=id, limit=limit, start=start
            )
            return [item for item in result.observations], result.next_cursor

        return iterate(page, cursor)

    def read_catalogue_series(self, *, id: str) -> models.CatalogueSeries:
        """Read Catalogue Series

        Stability: stable.

        Args:
            id: Required query parameter.

        Returns:
            CatalogueSeries: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(encode_query("id", id, "single", required=True, decimal=False))
        return self._transport.request(
            "GET",
            encode_path("/v1/economics/catalogue/series", {}),
            _query,
            None,
            models.decode_CatalogueSeries,
        )

    def read_series_observations(
        self,
        series_id: str,
        *,
        as_of: str | None = None,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        start: str | None = None,
        version: str | None = None,
    ) -> models.ResourceHistory:
        """Read Resource History

        Observations of one economic series, oldest first.

        Stability: stable.

        Args:
            series_id: Required path parameter. Series ID (UUID).
            as_of: Optional query parameter. The series as published up to the end of this UTC day.
            cursor: Optional query parameter. The next_cursor from the previous page.
            end: Optional query parameter. Last observation period to include.
            limit: Optional query parameter. Maximum rows per page.
            start: Optional query parameter. First observation period to include.
            version: Optional query parameter. first_reported: the first value stored per period.

        Returns:
            ResourceHistory: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("as_of", as_of, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("version", version, "single", required=False, decimal=False)
        )
        return self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/series/{series_id}/observations",
                {"series_id": series_id},
            ),
            _query,
            None,
            models.decode_ResourceHistory,
        )

    def read_series_observations_iter(
        self,
        series_id: str,
        *,
        as_of: str | None = None,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        start: str | None = None,
        version: str | None = None,
    ) -> Iterator[models.ResourceObservation]:
        """Read Resource History

        Observations of one economic series, oldest first.

        Stability: stable.

        Args:
            series_id: Required path parameter. Series ID (UUID).
            as_of: Optional query parameter. The series as published up to the end of this UTC day.
            cursor: Optional query parameter. The next_cursor from the previous page.
            end: Optional query parameter. Last observation period to include.
            limit: Optional query parameter. Maximum rows per page.
            start: Optional query parameter. First observation period to include.
            version: Optional query parameter. first_reported: the first value stored per period.

        Returns:
            Iterator[ResourceObservation]: Items yielded lazily across pages.
        """

        def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.ResourceObservation], str | None]:
            result = self.read_series_observations(
                series_id=series_id,
                as_of=as_of,
                cursor=next_cursor,
                end=end,
                limit=limit,
                start=start,
                version=version,
            )
            return [item for item in result.observations], result.next_cursor

        return iterate(page, cursor)

    def search_catalogue(
        self,
        *,
        country: str | None = None,
        cursor: str | None = None,
        frequency: str | None = None,
        limit: int | None = None,
        q: str | None = None,
        source: str | None = None,
    ) -> models.CatalogueSearchPage:
        """Search Series Catalogue

        Stability: stable.

        Args:
            country: Optional query parameter.
            cursor: Optional query parameter.
            frequency: Optional query parameter.
            limit: Optional query parameter.
            q: Optional query parameter.
            source: Optional query parameter.

        Returns:
            CatalogueSearchPage: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("country", country, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "frequency", frequency, "single", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("q", q, "single", required=False, decimal=False))
        _query.extend(
            encode_query("source", source, "single", required=False, decimal=False)
        )
        return self._transport.request(
            "GET",
            encode_path("/v1/economics/catalogue", {}),
            _query,
            None,
            models.decode_CatalogueSearchPage,
        )

    def search_catalogue_iter(
        self,
        *,
        country: str | None = None,
        cursor: str | None = None,
        frequency: str | None = None,
        limit: int | None = None,
        q: str | None = None,
        source: str | None = None,
    ) -> Iterator[models.CatalogueEntry]:
        """Search Series Catalogue

        Stability: stable.

        Args:
            country: Optional query parameter.
            cursor: Optional query parameter.
            frequency: Optional query parameter.
            limit: Optional query parameter.
            q: Optional query parameter.
            source: Optional query parameter.

        Returns:
            Iterator[CatalogueEntry]: Items yielded lazily across pages.
        """

        def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.CatalogueEntry], str | None]:
            result = self.search_catalogue(
                country=country,
                cursor=next_cursor,
                frequency=frequency,
                limit=limit,
                q=q,
                source=source,
            )
            return [item for item in result.results], result.next_cursor

        return iterate(page, cursor)


class Equities:
    def __init__(self, transport: SyncTransport) -> None:
        self._transport = transport

    def bars(
        self,
        id: str,
        *,
        adjusted: bool | None = None,
        cursor: str | None = None,
        end: str | None = None,
        interval: str | None = None,
        start: str | None = None,
    ) -> models.EquityBars:
        """Price bars of one stock

        Bars, oldest first, as `1d` (default), `1m`, `5m`, `15m`, `1h`, `1w` or `1mo`: prices as traded, corrected for splits; send adjusted=true for prices also adjusted for dividends. History: everything, for every account. One-minute bars reach back to 2020 and cover at most 5 days a call (400 range_too_large). Today's daily bar appears after the exchange closes. Up to 5,000 bars a page, with `next_cursor`; a cursor that no longer matches the prices is 409 cursor_expired. One call a page.

        Stability: stable.

        Args:
            id: Required path parameter. Listing id: the exchange's four-letter code, a colon and the ticker, for example XNAS:MSFT or XNYS:BRK.B. A bare US ticker such as MSFT also works when it names one US listing; the answer carries the canonical id. Share classes use a dot (BRK.B); BRK-B is accepted.
            adjusted: Optional query parameter. Left out or `false`: prices as traded, corrected for splits. Send `adjusted=true` for prices also adjusted for dividends.
            cursor: Optional query parameter. `next_cursor` of the previous page, with the same other parameters. A cursor stops working when the prices behind it changed (a split or dividend): 409 cursor_expired.
            end: Optional query parameter. Last bar. `1d`: a date, inclusive; left out means the latest session whose bar is out. `1m`, `5m`, `15m`, `1h`: a UTC time, exclusive; left out means now, or five days after `start`. At most 5 days between `start` and `end` for these (400 range_too_large). `1w`, `1mo`: a date, inclusive.
            interval: Optional query parameter. `1d` (one bar per session), `1m` (one-minute bars), `5m`, `15m`, `1h` (built from the one-minute bars, buckets start at the session open), `1w` (Monday to Sunday) or `1mo` (calendar month; both built from the daily bars by the exchange's calendar). A bucket still forming is not shown. `5m`, `15m` and `1h` follow the `1m` rules: 5 days a call, from 2020. `1w` and `1mo` follow the `1d` rules and never carry a `next_cursor`. Anything else is 400 invalid_interval.
            start: Optional query parameter. First bar. `1d`: a date (YYYY-MM-DD), inclusive; left out means the oldest bar there is. `1m`, `5m`, `15m`, `1h`: a UTC time (YYYY-MM-DDTHH:MM:SSZ, or a date for 00:00 UTC), inclusive; left out means one day before `end`. `1w`, `1mo`: a date.

        Returns:
            EquityBars: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("adjusted", adjusted, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(
            encode_query("interval", interval, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        return self._transport.request(
            "GET",
            encode_path("/v1/equities/{id}/bars", {"id": id}),
            _query,
            None,
            models.decode_EquityBars,
        )

    def bars_iter(
        self,
        id: str,
        *,
        adjusted: bool | None = None,
        cursor: str | None = None,
        end: str | None = None,
        interval: str | None = None,
        start: str | None = None,
    ) -> Iterator[models.EquityBar]:
        """Price bars of one stock

        Bars, oldest first, as `1d` (default), `1m`, `5m`, `15m`, `1h`, `1w` or `1mo`: prices as traded, corrected for splits; send adjusted=true for prices also adjusted for dividends. History: everything, for every account. One-minute bars reach back to 2020 and cover at most 5 days a call (400 range_too_large). Today's daily bar appears after the exchange closes. Up to 5,000 bars a page, with `next_cursor`; a cursor that no longer matches the prices is 409 cursor_expired. One call a page.

        Stability: stable.

        Args:
            id: Required path parameter. Listing id: the exchange's four-letter code, a colon and the ticker, for example XNAS:MSFT or XNYS:BRK.B. A bare US ticker such as MSFT also works when it names one US listing; the answer carries the canonical id. Share classes use a dot (BRK.B); BRK-B is accepted.
            adjusted: Optional query parameter. Left out or `false`: prices as traded, corrected for splits. Send `adjusted=true` for prices also adjusted for dividends.
            cursor: Optional query parameter. `next_cursor` of the previous page, with the same other parameters. A cursor stops working when the prices behind it changed (a split or dividend): 409 cursor_expired.
            end: Optional query parameter. Last bar. `1d`: a date, inclusive; left out means the latest session whose bar is out. `1m`, `5m`, `15m`, `1h`: a UTC time, exclusive; left out means now, or five days after `start`. At most 5 days between `start` and `end` for these (400 range_too_large). `1w`, `1mo`: a date, inclusive.
            interval: Optional query parameter. `1d` (one bar per session), `1m` (one-minute bars), `5m`, `15m`, `1h` (built from the one-minute bars, buckets start at the session open), `1w` (Monday to Sunday) or `1mo` (calendar month; both built from the daily bars by the exchange's calendar). A bucket still forming is not shown. `5m`, `15m` and `1h` follow the `1m` rules: 5 days a call, from 2020. `1w` and `1mo` follow the `1d` rules and never carry a `next_cursor`. Anything else is 400 invalid_interval.
            start: Optional query parameter. First bar. `1d`: a date (YYYY-MM-DD), inclusive; left out means the oldest bar there is. `1m`, `5m`, `15m`, `1h`: a UTC time (YYYY-MM-DDTHH:MM:SSZ, or a date for 00:00 UTC), inclusive; left out means one day before `end`. `1w`, `1mo`: a date.

        Returns:
            Iterator[EquityBar]: Items yielded lazily across pages.
        """

        def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.EquityBar], str | None]:
            result = self.bars(
                id=id,
                adjusted=adjusted,
                cursor=next_cursor,
                end=end,
                interval=interval,
                start=start,
            )
            return [item for item in result.bars], result.next_cursor

        return iterate(page, cursor)

    def cost_of_capital(
        self,
        id: str,
        *,
        benchmark: str | None = None,
        beta: str | None = None,
        erp: str | None = None,
        frequency: str | None = None,
        period: str | None = None,
        risk_free: str | None = None,
        tax_rate: str | None = None,
        window: str | None = None,
    ) -> models.EquityCostOfCapital:
        """Beta, cost of equity, cost of debt and WACC of one stock

        Beta of one US or Korean stock against a benchmark ETF (weekly returns over two years by default, from prices adjusted for splits and dividends), the risk-free rate (the 10-year point of the country's government yield curve, or yours), the cost of equity (risk-free plus beta times the equity risk premium: yours in `erp`, or by default our own published total premium of the stock's country), the cost of debt (interest expense over average total debt from company filings, or, where that cannot be used, the risk-free rate plus a public table's default spread for the company's interest coverage; before and after tax, with the country's corporate tax rate from a public table unless you send `tax_rate`) and WACC, weighted by market cap and total debt. Every input is in the answer with its value, its basis and its date. Banks and insurers are 422 not_applicable; an input that cannot be worked out correctly is named in 422 inputs_unavailable, never repaired; a number that is shown but needs care comes with a `warnings` entry. One call.

        Stability: stable.

        Args:
            id: Required path parameter. Listing id: the exchange's four-letter code, a colon and the ticker, for example XNAS:MSFT or XNYS:BRK.B. A bare US ticker such as MSFT also works when it names one US listing; the answer carries the canonical id. Share classes use a dot (BRK.B); BRK-B is accepted.
            benchmark: Optional query parameter. Listing id of the market proxy beta is measured against: an ETF, fund or stock priced in the same currency as the stock. Left out, it is ARCX:SPY for a US stock, XKRX:069500 for a Korean one and XTKS:1306 for a Japanese one; any other market needs it.
            beta: Optional query parameter. Which beta feeds the cost of equity: `raw` (default) or `adjusted` (0.67 raw plus 0.33). Both are always in the answer.
            erp: Optional query parameter. Your equity risk premium, in percent (5 means 5%). Left out, it is our own published total equity risk premium of the stock's country (the answer names its date and basis). Where we publish none, without it the answer is 400 erp_required. Above 0 and at most 25.
            frequency: Optional query parameter. Return interval: `weekly` (default; the last common trading day of each ISO week) or `monthly`.
            period: Optional query parameter. Period of interest expense: the last 12 months (`ttm`, default) or the latest full fiscal year (`annual`). Korea and Japan have annual figures only, so `annual` is what they get.
            risk_free: Optional query parameter. Your own risk-free rate, in percent. Left out, it is the 10-year point of the country's government yield curve. Needed where we have no curve (Korea): without it the answer is 422 risk_free_unavailable.
            tax_rate: Optional query parameter. Your own tax rate for the debt shield, in percent. Left out, it is the corporate tax rate of the stock's country from Damodaran's public table (PwC rates). Between 0 and 60.
            window: Optional query parameter. How far back the returns reach: `2y` (default) or `5y`.

        Returns:
            EquityCostOfCapital: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query(
                "benchmark", benchmark, "single", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query("beta", beta, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("erp", erp, "single", required=False, decimal=False))
        _query.extend(
            encode_query(
                "frequency", frequency, "single", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query("period", period, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "risk_free", risk_free, "single", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query("tax_rate", tax_rate, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("window", window, "single", required=False, decimal=False)
        )
        return self._transport.request(
            "GET",
            encode_path("/v1/equities/{id}/cost-of-capital", {"id": id}),
            _query,
            None,
            models.decode_EquityCostOfCapital,
        )

    def dividends(
        self, id: str, *, cursor: str | None = None
    ) -> models.EquityDividends:
        """Dividends of one stock

        Cash dividends of one listing, newest ex-date first, paged. The list may include announced future rows. US common stocks add the declaration date and the type (regular or special) where the company's 8-K states them. Every account gets the full history. Upcoming rows are never cut. Each request counts one call. An unknown id is 404 not_found; a market without data yet is 404 not_covered.

        Stability: stable.

        Args:
            id: Required path parameter. Listing id: the exchange's four-letter code, a colon and the ticker, for example XNAS:MSFT or XNYS:BRK.B. A bare US ticker such as MSFT also works when it names one US listing; the answer carries the canonical id. Share classes use a dot (BRK.B); BRK-B is accepted.
            cursor: Optional query parameter.

        Returns:
            EquityDividends: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        return self._transport.request(
            "GET",
            encode_path("/v1/equities/{id}/dividends", {"id": id}),
            _query,
            None,
            models.decode_EquityDividends,
        )

    def dividends_iter(
        self, id: str, *, cursor: str | None = None
    ) -> Iterator[models.EquityDividend]:
        """Dividends of one stock

        Cash dividends of one listing, newest ex-date first, paged. The list may include announced future rows. US common stocks add the declaration date and the type (regular or special) where the company's 8-K states them. Every account gets the full history. Upcoming rows are never cut. Each request counts one call. An unknown id is 404 not_found; a market without data yet is 404 not_covered.

        Stability: stable.

        Args:
            id: Required path parameter. Listing id: the exchange's four-letter code, a colon and the ticker, for example XNAS:MSFT or XNYS:BRK.B. A bare US ticker such as MSFT also works when it names one US listing; the answer carries the canonical id. Share classes use a dot (BRK.B); BRK-B is accepted.
            cursor: Optional query parameter.

        Returns:
            Iterator[EquityDividend]: Items yielded lazily across pages.
        """

        def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.EquityDividend], str | None]:
            result = self.dividends(id=id, cursor=next_cursor)
            return [item for item in result.dividends], result.next_cursor

        return iterate(page, cursor)

    def earnings(self, id: str, *, cursor: str | None = None) -> models.EquityEarnings:
        """Earnings of one stock

        Past earnings reports of one listing (dated today or earlier at the exchange), with estimate, actual and surprise, newest first, paged. Upcoming report dates are not included yet. `surprise_percent` is in percent. `eps_actual` is on the market data basis and can differ from the filings EPS in the valuation. `filing_id` names the annual or quarterly report that covers a past report when we hold it. Every account gets the full history. Each request counts one call. An unknown id is 404 not_found; a market without data yet is 404 not_covered.

        Stability: stable.

        Args:
            id: Required path parameter. Listing id: the exchange's four-letter code, a colon and the ticker, for example XNAS:MSFT or XNYS:BRK.B. A bare US ticker such as MSFT also works when it names one US listing; the answer carries the canonical id. Share classes use a dot (BRK.B); BRK-B is accepted.
            cursor: Optional query parameter.

        Returns:
            EquityEarnings: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        return self._transport.request(
            "GET",
            encode_path("/v1/equities/{id}/earnings", {"id": id}),
            _query,
            None,
            models.decode_EquityEarnings,
        )

    def earnings_iter(
        self, id: str, *, cursor: str | None = None
    ) -> Iterator[models.EquityEarning]:
        """Earnings of one stock

        Past earnings reports of one listing (dated today or earlier at the exchange), with estimate, actual and surprise, newest first, paged. Upcoming report dates are not included yet. `surprise_percent` is in percent. `eps_actual` is on the market data basis and can differ from the filings EPS in the valuation. `filing_id` names the annual or quarterly report that covers a past report when we hold it. Every account gets the full history. Each request counts one call. An unknown id is 404 not_found; a market without data yet is 404 not_covered.

        Stability: stable.

        Args:
            id: Required path parameter. Listing id: the exchange's four-letter code, a colon and the ticker, for example XNAS:MSFT or XNYS:BRK.B. A bare US ticker such as MSFT also works when it names one US listing; the answer carries the canonical id. Share classes use a dot (BRK.B); BRK-B is accepted.
            cursor: Optional query parameter.

        Returns:
            Iterator[EquityEarning]: Items yielded lazily across pages.
        """

        def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.EquityEarning], str | None]:
            result = self.earnings(id=id, cursor=next_cursor)
            return [item for item in result.earnings], result.next_cursor

        return iterate(page, cursor)

    def movers(
        self, *, direction: str | None = None, market: str | None = None
    ) -> models.EquityMovers:
        """Top US stock movers

        The top 25 US stocks and ETFs by `direction`: `gainers`, `losers` or `active` (most traded by value among the day's biggest gainers and losers, not the whole market). Only ordinary shares and ETFs priced at $1 or more, with at least 100,000 shares and $1 million traded today; ranked by us and cached for 10 minutes. `change_percent` is in percent. `market` is `us` for now; another market is 404 not_covered, an unknown `direction` is 400 invalid_query. One call.

        Stability: stable.

        Args:
            direction: Optional query parameter. `gainers` (biggest rise), `losers` (biggest fall) or `active` (most traded by value among the day's biggest gainers and losers, not the whole market). Anything else is 400 invalid_query.
            market: Optional query parameter. Market to rank. Only `us` for now; another market is 404 not_covered.

        Returns:
            EquityMovers: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query(
                "direction", direction, "single", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query("market", market, "single", required=False, decimal=False)
        )
        return self._transport.request(
            "GET",
            encode_path("/v1/equities/movers", {}),
            _query,
            None,
            models.decode_EquityMovers,
        )

    def price(self, id: str) -> models.EquityPrice:
        """Latest price of one stock

        Latest price of one listing. `change_percent` is in percent. An unknown id is 404 not_found; a market without prices yet is 404 not_covered.

        Stability: stable.

        Args:
            id: Required path parameter. Listing id: the exchange's four-letter code, a colon and the ticker, for example XNAS:MSFT or XNYS:BRK.B. A bare US ticker such as MSFT also works when it names one US listing; the answer carries the canonical id. Share classes use a dot (BRK.B); BRK-B is accepted.

        Returns:
            EquityPrice: Decoded response with header metadata.
        """
        _query: Query = []
        return self._transport.request(
            "GET",
            encode_path("/v1/equities/{id}/price", {"id": id}),
            _query,
            None,
            models.decode_EquityPrice,
        )

    def prices(self, *, ids: str) -> models.EquityPrices:
        """Latest prices for up to 50 stocks

        Latest price of each listed id. One call is counted for each id that returns a price, taken in one step: if your balance cannot pay for the ids that resolved, the whole request is refused with 402 insufficient_credits. Ids that return no price are listed in `errors` and cost nothing. `change_percent` is in percent.

        Stability: stable.

        Args:
            ids: Required query parameter. Comma-separated listing ids, at most 50 after duplicates are removed. Each id follows the same rules as the single-price route. One call is counted for each id that returns a price.

        Returns:
            EquityPrices: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(encode_query("ids", ids, "single", required=True, decimal=False))
        return self._transport.request(
            "GET",
            encode_path("/v1/equities/prices", {}),
            _query,
            None,
            models.decode_EquityPrices,
        )

    def profile(self, id: str) -> models.EquityProfile:
        """Profile of one stock

        The listing (symbol, name, type, exchange, country, currency), the company's sector and website, where known, and `company_id` when the listing matches a company in our filings. Open to every account. Japan listings carry only name, exchange, country, currency and `company_id`. Fields that are not known are left out.

        Stability: stable.

        Args:
            id: Required path parameter. Listing id: the exchange's four-letter code, a colon and the ticker, for example XNAS:MSFT or XNYS:BRK.B. A bare US ticker such as MSFT also works when it names one US listing; the answer carries the canonical id. Share classes use a dot (BRK.B); BRK-B is accepted.

        Returns:
            EquityProfile: Decoded response with header metadata.
        """
        _query: Query = []
        return self._transport.request(
            "GET",
            encode_path("/v1/equities/{id}", {"id": id}),
            _query,
            None,
            models.decode_EquityProfile,
        )

    def short_interest(self, id: str) -> models.EquityShortInterest:
        """Latest short interest of one stock

        FINRA's latest short interest of one US listing: shares sold short at the newest settlement date, the figure before it, the change in percent, FINRA's average daily volume and days to cover (null when the volume is 0, where FINRA writes a placeholder). Published twice a month, about two weeks after the settlement date. Every answer names FINRA as the source. A listing outside the US, or one FINRA has no row for, is 404 not_covered. One call.

        Stability: stable.

        Args:
            id: Required path parameter. Listing id: the exchange's four-letter code, a colon and the ticker, for example XNAS:MSFT or XNYS:BRK.B. A bare US ticker such as MSFT also works when it names one US listing; the answer carries the canonical id. Share classes use a dot (BRK.B); BRK-B is accepted.

        Returns:
            EquityShortInterest: Decoded response with header metadata.
        """
        _query: Query = []
        return self._transport.request(
            "GET",
            encode_path("/v1/equities/{id}/short-interest", {"id": id}),
            _query,
            None,
            models.decode_EquityShortInterest,
        )

    def short_interest_history(
        self,
        id: str,
        *,
        cursor: str | None = None,
        dataset: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        start: str | None = None,
    ) -> models.EquityShortHistory:
        """Short interest history of one stock

        FINRA's short interest of one US listing at each settlement date (the 15th and the last day of a month, moved back to a business day), newest first: shares sold short, the figure before it, the change in percent, FINRA's average daily volume and days to cover (null when the volume is 0). Every answer names FINRA as the source. Figures come out about two weeks after the settlement date. `dataset` chooses what is returned: `short_interest` (default), `short_volume` (FINRA's daily short sale volume of trades reported to its trade reporting facilities, the TRFs and the ORF, not exchange volume; from 2023-01-01) or `fails_to_deliver` (the SEC's fails to deliver by settlement day). `start` and `end` limit the dates; up to 500 dates a page, with `next_cursor`. A listing outside the US, or one FINRA has no row for, is 404 not_covered. One call a page, whatever the dataset.

        Stability: stable.

        Args:
            id: Required path parameter. Listing id: the exchange's four-letter code, a colon and the ticker, for example XNAS:MSFT or XNYS:BRK.B. A bare US ticker such as MSFT also works when it names one US listing; the answer carries the canonical id. Share classes use a dot (BRK.B); BRK-B is accepted.
            cursor: Optional query parameter. The `next_cursor` of the last page.
            dataset: Optional query parameter. `short_interest` (default), `short_volume` (FINRA daily short sale volume of trades reported to its trade reporting facilities, not exchange volume) or `fails_to_deliver` (SEC).
            end: Optional query parameter. Last date, YYYY-MM-DD (inclusive).
            limit: Optional query parameter. Dates a page, newest first.
            start: Optional query parameter. First date, YYYY-MM-DD (inclusive).

        Returns:
            EquityShortHistory: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("dataset", dataset, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        return self._transport.request(
            "GET",
            encode_path("/v1/equities/{id}/short-interest/history", {"id": id}),
            _query,
            None,
            models.decode_EquityShortHistory,
        )

    def splits(self, id: str) -> models.EquitySplits:
        """Splits of one stock

        Share splits of one listing, newest first. Every account gets the full history. Upcoming rows are never cut. Each request counts one call. An unknown id is 404 not_found; a market without data yet is 404 not_covered.

        Stability: stable.

        Args:
            id: Required path parameter. Listing id: the exchange's four-letter code, a colon and the ticker, for example XNAS:MSFT or XNYS:BRK.B. A bare US ticker such as MSFT also works when it names one US listing; the answer carries the canonical id. Share classes use a dot (BRK.B); BRK-B is accepted.

        Returns:
            EquitySplits: Decoded response with header metadata.
        """
        _query: Query = []
        return self._transport.request(
            "GET",
            encode_path("/v1/equities/{id}/splits", {"id": id}),
            _query,
            None,
            models.decode_EquitySplits,
        )

    def technicals(
        self,
        id: str,
        *,
        acceleration: str | None = None,
        cursor: str | None = None,
        end: str | None = None,
        fast_dperiod: int | None = None,
        fast_kperiod: int | None = None,
        fast_period: int | None = None,
        function: str,
        maximum: str | None = None,
        period: int | None = None,
        signal_period: int | None = None,
        slow_dperiod: int | None = None,
        slow_kperiod: int | None = None,
        slow_period: int | None = None,
        start: str | None = None,
    ) -> models.EquityTechnicals:
        """Technical indicators of one stock

        One technical indicator of one stock, worked out from its split- and dividend-adjusted daily bars: `sma`, `ema`, `wma`, `rsi`, `macd`, `bbands`, `atr`, `stochastic`, `adx`, `dmi`, `cci`, `sar` or `stochrsi` (EODHD's names and field names). Every value is worked out from the listing's first bar with the TA-Lib method, so it does not depend on `start`; `start` and `end` only choose the dates returned. Defaults are the usual ones (RSI 14, SMA 50, MACD 12/26/9). Oldest date first, up to 5,000 rows a page with `next_cursor`; a cursor that no longer matches the prices is 409 cursor_expired. A listing with too few bars is 404 not_covered. One call a page.

        Stability: stable.

        Args:
            id: Required path parameter. Listing id: the exchange's four-letter code, a colon and the ticker, for example XNAS:MSFT or XNYS:BRK.B. A bare US ticker such as MSFT also works when it names one US listing; the answer carries the canonical id. Share classes use a dot (BRK.B); BRK-B is accepted.
            acceleration: Optional query parameter. `sar` acceleration factor, 0.001 to 1 (up to 4 decimals), default 0.02.
            cursor: Optional query parameter. The `next_cursor` of the previous page.
            end: Optional query parameter. Last date to return (inclusive).
            fast_dperiod: Optional query parameter. `stochrsi` %D average, 2 to 400, default 3.
            fast_kperiod: Optional query parameter. `stochastic` fast %K window, or `stochrsi` RSI period and %K window, 2 to 400, default 14.
            fast_period: Optional query parameter. `macd` fast EMA, 2 to 400, default 12. Less than `slow_period`.
            function: Required query parameter. `sma`, `ema`, `wma`, `rsi`, `macd`, `bbands`, `atr`, `stochastic`, `adx`, `dmi`, `cci`, `sar` or `stochrsi`. Each is worked out from the listing's first bar, so a value does not change with `start`.
            maximum: Optional query parameter. `sar` largest acceleration factor, 0.001 to 1, default 0.2. At least `acceleration`.
            period: Optional query parameter. Bars in the window, 2 to 400, for `sma`, `ema`, `wma`, `rsi`, `bbands`, `atr`, `adx`, `dmi` and `cci`. Defaults: 50 for `sma`, `ema` and `wma`, 14 for `rsi`, `atr`, `adx` and `dmi`, 20 for `bbands` and `cci`.
            signal_period: Optional query parameter. `macd` signal EMA, 2 to 400, default 9.
            slow_dperiod: Optional query parameter. `stochastic` %D average, 2 to 400, default 3.
            slow_kperiod: Optional query parameter. `stochastic` slow %K average, 2 to 400, default 3.
            slow_period: Optional query parameter. `macd` slow EMA, 2 to 400, default 26.
            start: Optional query parameter. First date to return (inclusive). The calculation starts at the first bar.

        Returns:
            EquityTechnicals: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query(
                "acceleration", acceleration, "single", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(
            encode_query(
                "fast_dperiod", fast_dperiod, "single", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query(
                "fast_kperiod", fast_kperiod, "single", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query(
                "fast_period", fast_period, "single", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query("function", function, "single", required=True, decimal=False)
        )
        _query.extend(
            encode_query("maximum", maximum, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("period", period, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "signal_period", signal_period, "single", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query(
                "slow_dperiod", slow_dperiod, "single", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query(
                "slow_kperiod", slow_kperiod, "single", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query(
                "slow_period", slow_period, "single", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        return self._transport.request(
            "GET",
            encode_path("/v1/equities/{id}/technicals", {"id": id}),
            _query,
            None,
            models.decode_EquityTechnicals,
        )

    def technicals_iter(
        self,
        id: str,
        *,
        acceleration: str | None = None,
        cursor: str | None = None,
        end: str | None = None,
        fast_dperiod: int | None = None,
        fast_kperiod: int | None = None,
        fast_period: int | None = None,
        function: str,
        maximum: str | None = None,
        period: int | None = None,
        signal_period: int | None = None,
        slow_dperiod: int | None = None,
        slow_kperiod: int | None = None,
        slow_period: int | None = None,
        start: str | None = None,
    ) -> Iterator[models.TechnicalValue]:
        """Technical indicators of one stock

        One technical indicator of one stock, worked out from its split- and dividend-adjusted daily bars: `sma`, `ema`, `wma`, `rsi`, `macd`, `bbands`, `atr`, `stochastic`, `adx`, `dmi`, `cci`, `sar` or `stochrsi` (EODHD's names and field names). Every value is worked out from the listing's first bar with the TA-Lib method, so it does not depend on `start`; `start` and `end` only choose the dates returned. Defaults are the usual ones (RSI 14, SMA 50, MACD 12/26/9). Oldest date first, up to 5,000 rows a page with `next_cursor`; a cursor that no longer matches the prices is 409 cursor_expired. A listing with too few bars is 404 not_covered. One call a page.

        Stability: stable.

        Args:
            id: Required path parameter. Listing id: the exchange's four-letter code, a colon and the ticker, for example XNAS:MSFT or XNYS:BRK.B. A bare US ticker such as MSFT also works when it names one US listing; the answer carries the canonical id. Share classes use a dot (BRK.B); BRK-B is accepted.
            acceleration: Optional query parameter. `sar` acceleration factor, 0.001 to 1 (up to 4 decimals), default 0.02.
            cursor: Optional query parameter. The `next_cursor` of the previous page.
            end: Optional query parameter. Last date to return (inclusive).
            fast_dperiod: Optional query parameter. `stochrsi` %D average, 2 to 400, default 3.
            fast_kperiod: Optional query parameter. `stochastic` fast %K window, or `stochrsi` RSI period and %K window, 2 to 400, default 14.
            fast_period: Optional query parameter. `macd` fast EMA, 2 to 400, default 12. Less than `slow_period`.
            function: Required query parameter. `sma`, `ema`, `wma`, `rsi`, `macd`, `bbands`, `atr`, `stochastic`, `adx`, `dmi`, `cci`, `sar` or `stochrsi`. Each is worked out from the listing's first bar, so a value does not change with `start`.
            maximum: Optional query parameter. `sar` largest acceleration factor, 0.001 to 1, default 0.2. At least `acceleration`.
            period: Optional query parameter. Bars in the window, 2 to 400, for `sma`, `ema`, `wma`, `rsi`, `bbands`, `atr`, `adx`, `dmi` and `cci`. Defaults: 50 for `sma`, `ema` and `wma`, 14 for `rsi`, `atr`, `adx` and `dmi`, 20 for `bbands` and `cci`.
            signal_period: Optional query parameter. `macd` signal EMA, 2 to 400, default 9.
            slow_dperiod: Optional query parameter. `stochastic` %D average, 2 to 400, default 3.
            slow_kperiod: Optional query parameter. `stochastic` slow %K average, 2 to 400, default 3.
            slow_period: Optional query parameter. `macd` slow EMA, 2 to 400, default 26.
            start: Optional query parameter. First date to return (inclusive). The calculation starts at the first bar.

        Returns:
            Iterator[TechnicalValue]: Items yielded lazily across pages.
        """

        def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.TechnicalValue], str | None]:
            result = self.technicals(
                id=id,
                acceleration=acceleration,
                cursor=next_cursor,
                end=end,
                fast_dperiod=fast_dperiod,
                fast_kperiod=fast_kperiod,
                fast_period=fast_period,
                function=function,
                maximum=maximum,
                period=period,
                signal_period=signal_period,
                slow_dperiod=slow_dperiod,
                slow_kperiod=slow_kperiod,
                slow_period=slow_period,
                start=start,
            )
            return [item for item in result.values], result.next_cursor

        return iterate(page, cursor)

    def valuation(self, id: str) -> models.EquityValuation:
        """Market cap, P/E, P/S, P/B and dividend yield of one stock

        Market cap (latest price times shares outstanding), P/E (latest price over trailing 12-month diluted EPS from company filings, GAAP or IFRS as reported), P/S (market cap over trailing 12-month revenue), P/B (market cap over total equity of the latest balance sheet) and dividend yield (trailing 12-month dividends per share over the price, in percent) of one US or Korean listing, with the inputs and the dates they are as of. Korea has P/E only for now; market cap, P/S, P/B and yield come with share counts and dividends. A figure that cannot be worked out correctly is left out, never sent as 0: market cap after a split since the share count, for several share classes whose cover page gives no count for each, and for a depositary receipt or foreign filer; P/E when EPS is negative or under 0.01, reported in another currency, or for a depositary receipt. Another class of a company, such as a preferred line, has no figures of its own and shows none. A listing outside the US and Korea, or without a clean company match, is 404 not_covered. One call.

        Stability: stable.

        Args:
            id: Required path parameter. Listing id: the exchange's four-letter code, a colon and the ticker, for example XNAS:MSFT or XNYS:BRK.B. A bare US ticker such as MSFT also works when it names one US listing; the answer carries the canonical id. Share classes use a dot (BRK.B); BRK-B is accepted.

        Returns:
            EquityValuation: Decoded response with header metadata.
        """
        _query: Query = []
        return self._transport.request(
            "GET",
            encode_path("/v1/equities/{id}/valuation", {"id": id}),
            _query,
            None,
            models.decode_EquityValuation,
        )

    def valuation_history(self, id: str) -> models.EquityValuationHistory:
        """Valuation history of one stock

        Market cap, P/E, P/S, P/B and dividend yield at every fiscal period end (quarter or year end) of one US or Korean listing, oldest first. Each point is the closing price on or just before that day, adjusted for splits only, and the figures filed for that period (trailing 12-month EPS, revenue and dividends, total equity, the nearest share count), so a later restatement is in it. A figure that cannot be worked out is left out, never sent as 0, by the same rules as the valuation. History: everything, for every account. A listing outside the US and Korea, or without a clean company match, is 404 not_covered. One call.

        Stability: stable.

        Args:
            id: Required path parameter. Listing id: the exchange's four-letter code, a colon and the ticker, for example XNAS:MSFT or XNYS:BRK.B. A bare US ticker such as MSFT also works when it names one US listing; the answer carries the canonical id. Share classes use a dot (BRK.B); BRK-B is accepted.

        Returns:
            EquityValuationHistory: Decoded response with header metadata.
        """
        _query: Query = []
        return self._transport.request(
            "GET",
            encode_path("/v1/equities/{id}/valuation/history", {"id": id}),
            _query,
            None,
            models.decode_EquityValuationHistory,
        )

    def list_symbols(
        self,
        *,
        cursor: str | None = None,
        mic: str,
        status: str | None = None,
        type: str | None = None,
    ) -> models.EquitySymbolList:
        """Stocks and ETFs listed on one exchange

        Every stock and ETF we list on one exchange, by its four-letter code `mic` (for example XIDX): id, ticker, name, type, currency, exchange, country, and ISIN, FIGI and CIK where known, in the order of the ids. Optional `type`. `status` `delisted` lists the names that left the exchange instead; they carry an ISIN only where our symbol list gave one, and no FIGI or CIK. Up to 1,000 a page, with `next_cursor`. Read from our own symbol list. Nothing to list is 404 not_found. One call a page.

        Stability: stable.

        Args:
            cursor: Optional query parameter. `next_cursor` of the previous page, with the same other parameters.
            mic: Required query parameter. The exchange's four-letter code, any case (for example XIDX).
            status: Optional query parameter. `delisted` lists the names that left the exchange (recorded from 27 October 2026) in place of those listed now. A delisted name carries an ISIN only where our symbol list gave one, and no FIGI or CIK.
            type: Optional query parameter. Only this kind of listing.

        Returns:
            EquitySymbolList: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("mic", mic, "single", required=True, decimal=False))
        _query.extend(
            encode_query("status", status, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("type", type, "single", required=False, decimal=False)
        )
        return self._transport.request(
            "GET",
            encode_path("/v1/equities/symbols", {}),
            _query,
            None,
            models.decode_EquitySymbolList,
        )

    def list_symbols_iter(
        self,
        *,
        cursor: str | None = None,
        mic: str,
        status: str | None = None,
        type: str | None = None,
    ) -> Iterator[models.ListedSecurity]:
        """Stocks and ETFs listed on one exchange

        Every stock and ETF we list on one exchange, by its four-letter code `mic` (for example XIDX): id, ticker, name, type, currency, exchange, country, and ISIN, FIGI and CIK where known, in the order of the ids. Optional `type`. `status` `delisted` lists the names that left the exchange instead; they carry an ISIN only where our symbol list gave one, and no FIGI or CIK. Up to 1,000 a page, with `next_cursor`. Read from our own symbol list. Nothing to list is 404 not_found. One call a page.

        Stability: stable.

        Args:
            cursor: Optional query parameter. `next_cursor` of the previous page, with the same other parameters.
            mic: Required query parameter. The exchange's four-letter code, any case (for example XIDX).
            status: Optional query parameter. `delisted` lists the names that left the exchange (recorded from 27 October 2026) in place of those listed now. A delisted name carries an ISIN only where our symbol list gave one, and no FIGI or CIK.
            type: Optional query parameter. Only this kind of listing.

        Returns:
            Iterator[ListedSecurity]: Items yielded lazily across pages.
        """

        def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.ListedSecurity], str | None]:
            result = self.list_symbols(
                cursor=next_cursor, mic=mic, status=status, type=type
            )
            return [item for item in result.symbols], result.next_cursor

        return iterate(page, cursor)

    def search(
        self,
        *,
        cik: str | None = None,
        country: str | None = None,
        cursor: str | None = None,
        figi: str | None = None,
        isin: str | None = None,
        q: str | None = None,
        type: str | None = None,
    ) -> models.EquitySearchResults:
        """Search stocks by ticker, name or identifier

        Listings whose ticker or name starts with `q`, any case: an exact ticker first, then other tickers, then names. Or send `isin`, `figi` or `cik` in place of `q`: every stock carrying that identifier, with its identifiers and `status`; none is 404 not_found. A delisted stock carries an ISIN only where our symbol list gave one and never a FIGI or CIK, so a FIGI or CIK search does not find it. Optional `country` (three letters) and `type` filters. Up to 50 a page, with `next_cursor`. Read from our own symbol list, so it is open to every account and counts one call.

        Stability: stable.

        Args:
            cik: Optional query parameter. Every stock of the company with this SEC Central Index Key.
            country: Optional query parameter. Only listings in this country, three letters (USA, KOR).
            cursor: Optional query parameter. `next_cursor` of the previous page, with the same other parameters.
            figi: Optional query parameter. Every stock whose listing, composite or share class FIGI is this one.
            isin: Optional query parameter. Every stock with this ISIN, any case, in the order of the ids.
            q: Optional query parameter. Start of a ticker or of a company name, any case, at least 2 characters (for example `ms` or `micro`). Order: the exact ticker, other tickers, the start of a name, then the start of a later word of a name; US primary listings first within each. Give exactly one of `q`, `isin`, `figi` and `cik`.
            type: Optional query parameter. Only this kind of listing.

        Returns:
            EquitySearchResults: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(encode_query("cik", cik, "single", required=False, decimal=False))
        _query.extend(
            encode_query("country", country, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("figi", figi, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("isin", isin, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("q", q, "single", required=False, decimal=False))
        _query.extend(
            encode_query("type", type, "single", required=False, decimal=False)
        )
        return self._transport.request(
            "GET",
            encode_path("/v1/equities/search", {}),
            _query,
            None,
            models.decode_EquitySearchResults,
        )

    def search_iter(
        self,
        *,
        cik: str | None = None,
        country: str | None = None,
        cursor: str | None = None,
        figi: str | None = None,
        isin: str | None = None,
        q: str | None = None,
        type: str | None = None,
    ) -> Iterator[models.EquitySearchResult]:
        """Search stocks by ticker, name or identifier

        Listings whose ticker or name starts with `q`, any case: an exact ticker first, then other tickers, then names. Or send `isin`, `figi` or `cik` in place of `q`: every stock carrying that identifier, with its identifiers and `status`; none is 404 not_found. A delisted stock carries an ISIN only where our symbol list gave one and never a FIGI or CIK, so a FIGI or CIK search does not find it. Optional `country` (three letters) and `type` filters. Up to 50 a page, with `next_cursor`. Read from our own symbol list, so it is open to every account and counts one call.

        Stability: stable.

        Args:
            cik: Optional query parameter. Every stock of the company with this SEC Central Index Key.
            country: Optional query parameter. Only listings in this country, three letters (USA, KOR).
            cursor: Optional query parameter. `next_cursor` of the previous page, with the same other parameters.
            figi: Optional query parameter. Every stock whose listing, composite or share class FIGI is this one.
            isin: Optional query parameter. Every stock with this ISIN, any case, in the order of the ids.
            q: Optional query parameter. Start of a ticker or of a company name, any case, at least 2 characters (for example `ms` or `micro`). Order: the exact ticker, other tickers, the start of a name, then the start of a later word of a name; US primary listings first within each. Give exactly one of `q`, `isin`, `figi` and `cik`.
            type: Optional query parameter. Only this kind of listing.

        Returns:
            Iterator[EquitySearchResult]: Items yielded lazily across pages.
        """

        def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.EquitySearchResult], str | None]:
            result = self.search(
                cik=cik,
                country=country,
                cursor=next_cursor,
                figi=figi,
                isin=isin,
                q=q,
                type=type,
            )
            return [item for item in result.results], result.next_cursor

        return iterate(page, cursor)


class Events:
    def __init__(self, transport: SyncTransport) -> None:
        self._transport = transport

    def get(self, event_id: str) -> models.EventDetail:
        """Get Delivery Event

        One delivery event by ID.

        Stability: stable.

        Args:
            event_id: Required path parameter. Event ID (UUID).

        Returns:
            EventDetail: Decoded response with header metadata.
        """
        _query: Query = []
        return self._transport.request(
            "GET",
            encode_path("/v1/events/{event_id}", {"event_id": event_id}),
            _query,
            None,
            models.decode_EventDetail,
        )

    def list(
        self,
        *,
        countries: builtins.list[str] | None = None,
        cursor: str | None = None,
        limit: int | None = None,
    ) -> models.EventsPage:
        """List Delivery Events

        A page of delivery events, oldest first. `next_cursor` is null at the head.

        Stability: stable.

        Args:
            countries: Optional query parameter. Uppercase three-letter country codes (EMU for the euro area). Omit for all.
            cursor: Optional query parameter. Event position to read from: the cursor or next_cursor of an earlier page.
            limit: Optional query parameter. Maximum events per page.

        Returns:
            EventsPage: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query(
                "countries", countries, "repeat", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        return self._transport.request(
            "GET", encode_path("/v1/events", {}), _query, None, models.decode_EventsPage
        )

    def list_iter(
        self,
        *,
        countries: builtins.list[str] | None = None,
        cursor: str | None = None,
        limit: int | None = None,
    ) -> Iterator[models.DeliveryEvent]:
        """List Delivery Events

        A page of delivery events, oldest first. `next_cursor` is null at the head.

        Stability: stable.

        Args:
            countries: Optional query parameter. Uppercase three-letter country codes (EMU for the euro area). Omit for all.
            cursor: Optional query parameter. Event position to read from: the cursor or next_cursor of an earlier page.
            limit: Optional query parameter. Maximum events per page.

        Returns:
            Iterator[DeliveryEvent]: Items yielded lazily across pages.
        """

        def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.DeliveryEvent], str | None]:
            result = self.list(countries=countries, cursor=next_cursor, limit=limit)
            return [item for item in result.events], result.next_cursor

        return iterate(page, cursor)


class Filings:
    def __init__(self, transport: SyncTransport) -> None:
        self._transport = transport

    def as_reported(self, filing_id: str) -> models.AsReportedPage:
        """Get financials as reported

        The financial facts of one filing exactly as the company tagged them, with the filing's own concept names and no standardisation. US filings list every concept in SEC companyfacts (not the dimensional facts, and not the company's own extension concepts, which companyfacts leaves out). Korean filings list every account line DART gives a concept id (`account_id`), labelled with its Korean name. Japanese filings list every numeric element of the filing without a dimension, by its EDINET element id, labelled with its Japanese item name. EU, EEA and UK filings (ESEF) list every numeric fact without a dimension, by its concept name, with no label. Taiwan gives no concept names and is not served (`404 as_reported_unavailable`). Each concept lists the standard items it feeds in `standard_items`, `[]` when none. Values are what was tagged, so a payment is positive and a change in an asset is an increase. `filing_id` combines the company id and the registry's accession number, for example `usa:0000320193:0000320193-25-000079`.

        Stability: stable.

        Args:
            filing_id: Required path parameter. A filing id, such as usa:0000320193:0000320193-25-000079.

        Returns:
            AsReportedPage: Decoded response with header metadata.
        """
        _query: Query = []
        return self._transport.request(
            "GET",
            encode_path(
                "/v1/filings/{filing_id}/financials/as-reported",
                {"filing_id": filing_id},
            ),
            _query,
            None,
            models.decode_AsReportedPage,
        )

    def company(
        self, company_id: str, *, as_of: str | None = None, lang: str | None = None
    ) -> models.CompanyWithListings:
        """Get a company

        A company's identity, reporting standard, name history, securities and related companies. `id` is the company id search returned, for example `usa:0000320193`; a ticker alias such as `usa:AAPL` is accepted and resolves to it. `fiscal_year_end` is `MMDD`.

        Stability: stable.

        Args:
            company_id: Required path parameter. A company id such as usa:0000789019, or a ticker alias such as usa:MSFT.
            as_of: Optional query parameter.
            lang: Optional query parameter.

        Returns:
            CompanyWithListings: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("as_of", as_of, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("lang", lang, "single", required=False, decimal=False)
        )
        return self._transport.request(
            "GET",
            encode_path("/v1/companies/{company_id}", {"company_id": company_id}),
            _query,
            None,
            models.decode_CompanyWithListings,
        )

    def financials(
        self,
        company_id: str,
        *,
        as_of: str | None = None,
        basis: str | None = None,
        fields: str | None = None,
        fiscal_year: int | None = None,
        growth: bool | None = None,
        period: str | None = None,
        segments: bool | None = None,
        statement: str | None = None,
        version: str | None = None,
    ) -> models.Financials:
        """Get financials

        Standard financial items for a company's fiscal periods, newest first, in the filing's own currency without conversion. Pick items with `fields` or `statement`, the period with `period` and `fiscal_year`, and the figures as first reported or as known on a date with `version` and `as_of`. The rows sit under `annual`, `semiannual` or `quarterly`, according to `period`. `segments=true` adds the company's segments. An annual period shows the figure in its own annual report; a later filing's different figure is listed in the row's `restated`, keyed by item. `fy` is the calendar year in which the fiscal year ends, and a year end on 1 to 7 January counts as the year before.

        Stability: stable.

        Args:
            company_id: Required path parameter. A company id such as usa:0000789019, or a ticker alias such as usa:MSFT.
            as_of: Optional query parameter.
            basis: Optional query parameter.
            fields: Optional query parameter.
            fiscal_year: Optional query parameter.
            growth: Optional query parameter. `true` adds `growth` to each annual, semiannual or quarterly row: the year on year change of each item, computed by Narwhal. `period=ttm` rows carry it without asking.
            period: Optional query parameter.
            segments: Optional query parameter. `true` adds `segments`: the revenue, operating income, assets, capex, depreciation, goodwill and long-lived assets that filers break down by segment, product or geography, for the periods in the answer. Labels are the company's own, in the filing's language, and each figure carries its `currency`. A figure is given as filed in the report of its own period (`value`, `filing_id`) and, where a later filing changed it, as `restated` with that filing; `version=first_reported` gives the figures as filed only. A period whose report has not been read for segments is named in `segments_unread`, and its rows come from later filings. A company of a country the breakdown does not cover is 404 `not_covered`.
            statement: Optional query parameter.
            version: Optional query parameter.

        Returns:
            Financials: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("as_of", as_of, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("basis", basis, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("fields", fields, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "fiscal_year", fiscal_year, "single", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query("growth", growth, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("period", period, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("segments", segments, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "statement", statement, "single", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query("version", version, "single", required=False, decimal=False)
        )
        return self._transport.request(
            "GET",
            encode_path(
                "/v1/companies/{company_id}/financials", {"company_id": company_id}
            ),
            _query,
            None,
            models.decode_Financials,
        )

    def screen_filters(self) -> models.ScreenFilters:
        """List the screener's fields and limits

        Every field a screen can filter, order and return, with its type, unit and operators, the bases, the currencies and registries the screener holds, and its limits. Free: this route is not charged.

        Stability: stable.

        Returns:
            ScreenFilters: Decoded response with header metadata.
        """
        _query: Query = []
        return self._transport.request(
            "GET",
            encode_path("/v1/companies/screen/filters", {}),
            _query,
            None,
            models.decode_ScreenFilters,
        )

    def list_company_funds(
        self,
        company_id: str,
        *,
        cursor: str | None = None,
        limit: int | None = None,
        period: str | None = None,
    ) -> models.CompanyFundsPage:
        """List the funds that hold a company

        The ETFs and funds that reported a position in a company on Form N-PORT, largest value first. Each row is one position of one fund, from that fund's report.

        Stability: stable.

        Args:
            company_id: Required path parameter. A company id such as usa:0000789019, or a ticker alias such as usa:MSFT.
            cursor: Optional query parameter.
            limit: Optional query parameter.
            period: Optional query parameter.

        Returns:
            CompanyFundsPage: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("period", period, "single", required=False, decimal=False)
        )
        return self._transport.request(
            "GET",
            encode_path("/v1/companies/{company_id}/funds", {"company_id": company_id}),
            _query,
            None,
            models.decode_CompanyFundsPage,
        )

    def list_company_funds_iter(
        self,
        company_id: str,
        *,
        cursor: str | None = None,
        limit: int | None = None,
        period: str | None = None,
    ) -> Iterator[models.CompanyFund]:
        """List the funds that hold a company

        The ETFs and funds that reported a position in a company on Form N-PORT, largest value first. Each row is one position of one fund, from that fund's report.

        Stability: stable.

        Args:
            company_id: Required path parameter. A company id such as usa:0000789019, or a ticker alias such as usa:MSFT.
            cursor: Optional query parameter.
            limit: Optional query parameter.
            period: Optional query parameter.

        Returns:
            Iterator[CompanyFund]: Items yielded lazily across pages.
        """

        def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.CompanyFund], str | None]:
            result = self.list_company_funds(
                company_id=company_id, cursor=next_cursor, limit=limit, period=period
            )
            return [item for item in result.funds], result.next_cursor

        return iterate(page, cursor)

    def list_fund_holdings(
        self,
        fund_id: str,
        *,
        as_of: str | None = None,
        asset_class: str | None = None,
        cursor: str | None = None,
        limit: int | None = None,
        period: str | None = None,
    ) -> models.FundHoldingsPage:
        """List what an ETF or fund holds

        Every holding one ETF or fund reported on Form N-PORT, largest value first, with the fund's totals and its composition by asset class. `fund_id` is a series id, a ticker or a listing id. One report at a time.

        Stability: stable.

        Args:
            fund_id: Required path parameter. Fund id: a series id, a registrant CIK, a fund ticker or a listing id, for example S000002839 or SPY.
            as_of: Optional query parameter.
            asset_class: Optional query parameter.
            cursor: Optional query parameter.
            limit: Optional query parameter.
            period: Optional query parameter.

        Returns:
            FundHoldingsPage: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("as_of", as_of, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "asset_class", asset_class, "single", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("period", period, "single", required=False, decimal=False)
        )
        return self._transport.request(
            "GET",
            encode_path("/v1/funds/{fund_id}/holdings", {"fund_id": fund_id}),
            _query,
            None,
            models.decode_FundHoldingsPage,
        )

    def list_fund_holdings_iter(
        self,
        fund_id: str,
        *,
        as_of: str | None = None,
        asset_class: str | None = None,
        cursor: str | None = None,
        limit: int | None = None,
        period: str | None = None,
    ) -> Iterator[models.FundHolding]:
        """List what an ETF or fund holds

        Every holding one ETF or fund reported on Form N-PORT, largest value first, with the fund's totals and its composition by asset class. `fund_id` is a series id, a ticker or a listing id. One report at a time.

        Stability: stable.

        Args:
            fund_id: Required path parameter. Fund id: a series id, a registrant CIK, a fund ticker or a listing id, for example S000002839 or SPY.
            as_of: Optional query parameter.
            asset_class: Optional query parameter.
            cursor: Optional query parameter.
            limit: Optional query parameter.
            period: Optional query parameter.

        Returns:
            Iterator[FundHolding]: Items yielded lazily across pages.
        """

        def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.FundHolding], str | None]:
            result = self.list_fund_holdings(
                fund_id=fund_id,
                as_of=as_of,
                asset_class=asset_class,
                cursor=next_cursor,
                limit=limit,
                period=period,
            )
            return [item for item in result.holdings], result.next_cursor

        return iterate(page, cursor)

    def screen_companies(
        self,
        *,
        as_of: str | None | Unset = UNSET,
        basis: str | None | Unset = UNSET,
        currency: str | None | Unset = UNSET,
        cursor: str | None | Unset = UNSET,
        fields: builtins.list[str] | None | Unset = UNSET,
        filters: object | None | Unset = UNSET,
        lang: str | None | Unset = UNSET,
        limit: int | None | Unset = UNSET,
        order: str | None | Unset = UNSET,
        order_by: str | None | Unset = UNSET,
    ) -> models.ScreenPage:
        """Screen companies by their fundamentals

        Find listed companies by their fundamentals across the filings registries: a list of `filters` on the fields from the filter list, `basis` (`annual` by default, `quarterly` or `ttm`), an optional order and the fields to return. 25 companies a page by default, at most 100. Paged with `next_cursor`. `filed_on` is the date of the company's own annual report that the row's figures come from. Amounts are in the company's own currency; the `_usd` fields convert them. The price depends on the companies returned: one call for every 10, rounded up.

        Stability: stable.

        Args:
            as_of: Optional body parameter. Screen the companies as they stood on this day: each company's newest row built from filings made by then, from 2010-01-31 on. Rows are kept for month ends, so a filing shows from the month end after it was made (never earlier). Only companies that are listed today are covered, and a company whose newest figures end more than 18 months before the day is left out. The price fields (`close`, `market_cap`, the price ratios and yields) are not kept and cannot be used with it.
            basis: Optional body parameter. Which row of each company to screen: `annual`: The newest fiscal year. Flows cover the year; balances are at its end.; `quarterly`: The newest quarter. Flows cover that quarter alone (a fourth quarter that is not filed on its own is the year minus the first three); balances are at its end. Growth is against the same quarter a year before. A company that files only annually has no quarterly row.; `ttm`: The last four quarters added up (the fiscal year itself for a company that files only annually or whose quarters are not four in a row); balances are at the end of the last quarter. Growth is against the four quarters ending a year before. Price ratios, where offered, use this basis whatever row is asked for.
            currency: Optional body parameter. Only companies that report in this currency. Amounts are not converted, so a filter or order on an amount or per-share field needs one currency here or a `currency` `eq` filter.
            cursor: Optional body parameter.
            fields: Optional body parameter. Numeric fields to return. Default: the ones filtered or ordered on.
            filters: Optional body parameter.
            lang: Optional body parameter.
            limit: Optional body parameter.
            order: Optional body parameter.
            order_by: Optional body parameter. A numeric field. Default: company id.

        Returns:
            ScreenPage: Decoded response with header metadata.
        """
        _query: Query = []
        return self._transport.request(
            "POST",
            encode_path("/v1/companies/screen", {}),
            _query,
            encode_body(
                {
                    "as_of": as_of,
                    "basis": basis,
                    "currency": currency,
                    "cursor": cursor,
                    "fields": fields,
                    "filters": filters,
                    "lang": lang,
                    "limit": limit,
                    "order": order,
                    "order_by": order_by,
                }
            ),
            models.decode_ScreenPage,
        )

    def search_companies(
        self,
        *,
        as_of: str | None = None,
        country: str | None = None,
        lang: str | None = None,
        limit: int | None = None,
        q: str | None = None,
        registry: str | None = None,
    ) -> models.CompanySearchPage:
        """Search companies

        Find companies by name, ticker or code, with optional `country` and `registry` filters. `registry` is where the company files, the regulator or register it reports to; it is the prefix of the company `id`. `country` is where the company is incorporated. The two can differ: a company in the `gbr` registry is not always incorporated in the UK. `as_of` selects the ticker in force on a date. Each company carries `matched`, which says whether `id`, `code`, `name`, `former_code` or `former_name` matched. Without `q` the answer also holds `coverage`, the number of companies loaded per registry.

        Stability: stable.

        Args:
            as_of: Optional query parameter.
            country: Optional query parameter. Where the company is incorporated, as a three-letter ISO 3166-1 code. Not the same as `registry`.
            lang: Optional query parameter.
            limit: Optional query parameter.
            q: Optional query parameter.
            registry: Optional query parameter. Where the company files its reports, which is the prefix of its id. Not the same as `country`.

        Returns:
            CompanySearchPage: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("as_of", as_of, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("country", country, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("lang", lang, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("q", q, "single", required=False, decimal=False))
        _query.extend(
            encode_query("registry", registry, "single", required=False, decimal=False)
        )
        return self._transport.request(
            "GET",
            encode_path("/v1/companies", {}),
            _query,
            None,
            models.decode_CompanySearchPage,
        )

    def search_line_items(
        self,
        *,
        end_date: str | None | Unset = UNSET,
        limit: int | None | Unset = UNSET,
        line_items: builtins.list[str],
        period: str | None | Unset = UNSET,
        start_date: str | None | Unset = UNSET,
        tickers: builtins.list[str],
    ) -> models.LineItemsPage:
        """Get chosen line items for up to 10 companies

        Chosen financial line items for up to 10 `tickers` in one request: the periods of each company, newest first. A line item is a standard item or, for a company of the US, Korea, Japan, the EU, the EEA or the UK, the name of any concept its filings report, as `filings_get_as_reported` lists it (Taiwan companies take standard items only). Tickers that match no company are listed in `not_found`. One call for each company found.

        Stability: stable.

        Args:
            end_date: Optional body parameter. Only periods ending on or before this day.
            limit: Optional body parameter. Periods per company, newest first. Default: 1, or every period in the date range (at most 40) when a date is given.
            line_items: Required body parameter. Standard item names, as `fields` of the financials route, or the name of any concept the company reports, exactly as `filings_get_as_reported` lists it (`PaymentsForProceedsFromOtherInvestingActivities`; companies of the US, Korea, Japan, the EU, the EEA and the UK; Taiwan companies take standard items only). A name that is neither is `unknown_field`. A concept figure is the one the period's own filing gives for that period, in the concept's own unit (named in the row's `units`); it works with `period` annual, semiannual and quarterly, not ttm.
            period: Optional body parameter. `ttm` is the last four quarters added up at each quarter end (balance-sheet items are those of the last quarter; a company that files only annually gets its fiscal years). The others are as on the financials route.
            start_date: Optional body parameter. Only periods ending on or after this day.
            tickers: Required body parameter. Company ids (usa:0000320193), registry tickers (usa:AAPL, jpn:7203) or bare US tickers (AAPL).

        Returns:
            LineItemsPage: Decoded response with header metadata.
        """
        _query: Query = []
        return self._transport.request(
            "POST",
            encode_path("/v1/companies/line-items", {}),
            _query,
            encode_body(
                {
                    "end_date": end_date,
                    "limit": limit,
                    "line_items": line_items,
                    "period": period,
                    "start_date": start_date,
                    "tickers": tickers,
                }
            ),
            models.decode_LineItemsPage,
        )


class Funds:
    def __init__(self, transport: SyncTransport) -> None:
        self._transport = transport

    def bars(
        self,
        id: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        interval: str | None = None,
        start: str | None = None,
    ) -> models.EquityBars:
        """Price bars of one fund

        Bars, oldest first, in the stock bar shape, as `1d` (default), `1m`, `5m`, `15m`, `1h`, `1w` or `1mo`. A mutual fund's daily bar is its daily NAV (open, high, low and close are the NAV, no volume); it has no intraday bars (400 invalid_interval). Intraday bars are for ETFs only. History: everything, for every account. Up to 5,000 bars a page, with `next_cursor`; a cursor that no longer matches the prices is 409 cursor_expired. One call a page.

        Stability: stable.

        Args:
            id: Required path parameter. Fund id. An ETF is its listing id: the exchange's four-letter code, a colon and the ticker (ARCX:SPY). A mutual fund is FUND, a colon and its ticker (FUND:VFIAX). A bare US ticker such as SPY also works when it names one US listing; the answer carries the canonical id.
            cursor: Optional query parameter. `next_cursor` of the previous page, with the same other parameters. A cursor stops working when the prices behind it changed (a split or dividend): 409 cursor_expired.
            end: Optional query parameter. Last bar. `1d`: a date, inclusive; left out means the latest session whose bar is out. `1m`, `5m`, `15m`, `1h`: a UTC time, exclusive; left out means now, or five days after `start`. At most 5 days between `start` and `end` for these (400 range_too_large). `1w`, `1mo`: a date, inclusive.
            interval: Optional query parameter. `1d` (one bar per session; a mutual fund's bar is its daily NAV), `1m`, `5m`, `15m` or `1h` (ETFs only; `5m`, `15m` and `1h` are built from the one-minute bars, buckets start at the session open), `1w` (Monday to Sunday) or `1mo` (calendar month; both built from the daily bars, also for a mutual fund). A bucket still forming is not shown. Anything else is 400 invalid_interval.
            start: Optional query parameter. First bar. `1d`: a date (YYYY-MM-DD), inclusive; left out means the oldest bar there is. `1m`, `5m`, `15m`, `1h`: a UTC time (YYYY-MM-DDTHH:MM:SSZ, or a date for 00:00 UTC), inclusive; left out means one day before `end`. `1w`, `1mo`: a date.

        Returns:
            EquityBars: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(
            encode_query("interval", interval, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        return self._transport.request(
            "GET",
            encode_path("/v1/funds/{id}/bars", {"id": id}),
            _query,
            None,
            models.decode_EquityBars,
        )

    def bars_iter(
        self,
        id: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        interval: str | None = None,
        start: str | None = None,
    ) -> Iterator[models.EquityBar]:
        """Price bars of one fund

        Bars, oldest first, in the stock bar shape, as `1d` (default), `1m`, `5m`, `15m`, `1h`, `1w` or `1mo`. A mutual fund's daily bar is its daily NAV (open, high, low and close are the NAV, no volume); it has no intraday bars (400 invalid_interval). Intraday bars are for ETFs only. History: everything, for every account. Up to 5,000 bars a page, with `next_cursor`; a cursor that no longer matches the prices is 409 cursor_expired. One call a page.

        Stability: stable.

        Args:
            id: Required path parameter. Fund id. An ETF is its listing id: the exchange's four-letter code, a colon and the ticker (ARCX:SPY). A mutual fund is FUND, a colon and its ticker (FUND:VFIAX). A bare US ticker such as SPY also works when it names one US listing; the answer carries the canonical id.
            cursor: Optional query parameter. `next_cursor` of the previous page, with the same other parameters. A cursor stops working when the prices behind it changed (a split or dividend): 409 cursor_expired.
            end: Optional query parameter. Last bar. `1d`: a date, inclusive; left out means the latest session whose bar is out. `1m`, `5m`, `15m`, `1h`: a UTC time, exclusive; left out means now, or five days after `start`. At most 5 days between `start` and `end` for these (400 range_too_large). `1w`, `1mo`: a date, inclusive.
            interval: Optional query parameter. `1d` (one bar per session; a mutual fund's bar is its daily NAV), `1m`, `5m`, `15m` or `1h` (ETFs only; `5m`, `15m` and `1h` are built from the one-minute bars, buckets start at the session open), `1w` (Monday to Sunday) or `1mo` (calendar month; both built from the daily bars, also for a mutual fund). A bucket still forming is not shown. Anything else is 400 invalid_interval.
            start: Optional query parameter. First bar. `1d`: a date (YYYY-MM-DD), inclusive; left out means the oldest bar there is. `1m`, `5m`, `15m`, `1h`: a UTC time (YYYY-MM-DDTHH:MM:SSZ, or a date for 00:00 UTC), inclusive; left out means one day before `end`. `1w`, `1mo`: a date.

        Returns:
            Iterator[EquityBar]: Items yielded lazily across pages.
        """

        def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.EquityBar], str | None]:
            result = self.bars(
                id=id, cursor=next_cursor, end=end, interval=interval, start=start
            )
            return [item for item in result.bars], result.next_cursor

        return iterate(page, cursor)

    def distributions(
        self, id: str, *, cursor: str | None = None
    ) -> models.FundDistributions:
        """Distributions of one fund

        Distributions of one fund, newest ex-date first, paged. Every account gets the full history. Each request counts one call. An unknown id is 404 not_found.

        Stability: stable.

        Args:
            id: Required path parameter. Fund id. An ETF is its listing id: the exchange's four-letter code, a colon and the ticker (ARCX:SPY). A mutual fund is FUND, a colon and its ticker (FUND:VFIAX). A bare US ticker such as SPY also works when it names one US listing; the answer carries the canonical id.
            cursor: Optional query parameter.

        Returns:
            FundDistributions: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        return self._transport.request(
            "GET",
            encode_path("/v1/funds/{id}/distributions", {"id": id}),
            _query,
            None,
            models.decode_FundDistributions,
        )

    def distributions_iter(
        self, id: str, *, cursor: str | None = None
    ) -> Iterator[models.FundDistribution]:
        """Distributions of one fund

        Distributions of one fund, newest ex-date first, paged. Every account gets the full history. Each request counts one call. An unknown id is 404 not_found.

        Stability: stable.

        Args:
            id: Required path parameter. Fund id. An ETF is its listing id: the exchange's four-letter code, a colon and the ticker (ARCX:SPY). A mutual fund is FUND, a colon and its ticker (FUND:VFIAX). A bare US ticker such as SPY also works when it names one US listing; the answer carries the canonical id.
            cursor: Optional query parameter.

        Returns:
            Iterator[FundDistribution]: Items yielded lazily across pages.
        """

        def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.FundDistribution], str | None]:
            result = self.distributions(id=id, cursor=next_cursor)
            return [item for item in result.distributions], result.next_cursor

        return iterate(page, cursor)

    def price(self, id: str) -> models.FundPrice:
        """Latest price of one fund

        An ETF's last price, in the stock price shape plus `type: etf`, or a mutual fund's latest NAV (`type: mutual_fund`: `nav`, `previous_nav`, `change`, `change_percent` and the NAV's `date`; an end-of-day value, `stale` once it is older than the next business day). `change_percent` is in percent. A stock id is 404 not_found.

        Stability: stable.

        Args:
            id: Required path parameter. Fund id. An ETF is its listing id: the exchange's four-letter code, a colon and the ticker (ARCX:SPY). A mutual fund is FUND, a colon and its ticker (FUND:VFIAX). A bare US ticker such as SPY also works when it names one US listing; the answer carries the canonical id.

        Returns:
            FundPrice: Decoded response with header metadata.
        """
        _query: Query = []
        return self._transport.request(
            "GET",
            encode_path("/v1/funds/{id}/price", {"id": id}),
            _query,
            None,
            models.decode_FundPrice,
        )

    def prices(self, *, ids: str) -> models.FundPrices:
        """Latest prices for up to 50 funds

        Latest price of each listed fund: an ETF's last price or a mutual fund's latest NAV. One call is counted for each id that returns a price, taken in one step: if your balance cannot pay for the ids that resolved, the whole request is refused with 402 insufficient_credits. Ids that return no price are listed in `errors` and cost nothing. `change_percent` is in percent.

        Stability: stable.

        Args:
            ids: Required query parameter. Comma-separated fund ids, at most 50 after duplicates are removed. Each id follows the same rules as the single-price route. One call is counted for each id that returns a price.

        Returns:
            FundPrices: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(encode_query("ids", ids, "single", required=True, decimal=False))
        return self._transport.request(
            "GET",
            encode_path("/v1/funds/prices", {}),
            _query,
            None,
            models.decode_FundPrices,
        )

    def profile(self, id: str) -> models.FundProfile:
        """Profile of one fund

        The fund's symbol, name, type (`etf` or `mutual_fund`), exchange (ETFs only), country and currency. A US fund also carries what is held for it: `registration` (fund family and kinds), `prospectus` (expense ratio and fees of the share class), `portfolio` (net assets, holdings count, ten largest holdings and weights by asset class, country and sector) and, for an ETF, `performance` (returns over 1 month to 5 years). Each part has its own `as_of` date, and `derived` names the computed fields. Open to every account. A part or field that is not held is left out.

        Stability: stable.

        Args:
            id: Required path parameter. Fund id. An ETF is its listing id: the exchange's four-letter code, a colon and the ticker (ARCX:SPY). A mutual fund is FUND, a colon and its ticker (FUND:VFIAX). A bare US ticker such as SPY also works when it names one US listing; the answer carries the canonical id.

        Returns:
            FundProfile: Decoded response with header metadata.
        """
        _query: Query = []
        return self._transport.request(
            "GET",
            encode_path("/v1/funds/{id}", {"id": id}),
            _query,
            None,
            models.decode_FundProfile,
        )

    def splits(self, id: str) -> models.FundSplits:
        """Splits of one fund

        Share splits of one ETF or mutual fund, newest first; empty when there are none. Every account gets the full history. Each request counts one call. An unknown id is 404 not_found.

        Stability: stable.

        Args:
            id: Required path parameter. Fund id. An ETF is its listing id: the exchange's four-letter code, a colon and the ticker (ARCX:SPY). A mutual fund is FUND, a colon and its ticker (FUND:VFIAX). A bare US ticker such as SPY also works when it names one US listing; the answer carries the canonical id.

        Returns:
            FundSplits: Decoded response with header metadata.
        """
        _query: Query = []
        return self._transport.request(
            "GET",
            encode_path("/v1/funds/{id}/splits", {"id": id}),
            _query,
            None,
            models.decode_FundSplits,
        )

    def search(
        self,
        *,
        country: str | None = None,
        cursor: str | None = None,
        q: str,
        type: str | None = None,
    ) -> models.FundSearchResults:
        """Search ETFs and mutual funds by ticker or name

        Funds whose ticker or name starts with `q`, any case: an exact ticker first, then other tickers, then names. Optional `type` (`etf` or `mutual_fund`) and `country` (three letters) filters. Up to 50 a page, with `next_cursor`. Read from our own symbol list, so it is open to every account and counts one call.

        Stability: stable.

        Args:
            country: Optional query parameter. Only funds in this country, three letters (USA).
            cursor: Optional query parameter. `next_cursor` of the previous page, with the same other parameters.
            q: Required query parameter. Start of a ticker or of a fund name, any case, at least 2 characters (for example `vf` or `vanguard 500`). Order: the exact ticker, other tickers, the start of a name, then the start of a later word of a name.
            type: Optional query parameter. Only ETFs or only mutual funds.

        Returns:
            FundSearchResults: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("country", country, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("q", q, "single", required=True, decimal=False))
        _query.extend(
            encode_query("type", type, "single", required=False, decimal=False)
        )
        return self._transport.request(
            "GET",
            encode_path("/v1/funds/search", {}),
            _query,
            None,
            models.decode_FundSearchResults,
        )

    def search_iter(
        self,
        *,
        country: str | None = None,
        cursor: str | None = None,
        q: str,
        type: str | None = None,
    ) -> Iterator[models.FundSearchResult]:
        """Search ETFs and mutual funds by ticker or name

        Funds whose ticker or name starts with `q`, any case: an exact ticker first, then other tickers, then names. Optional `type` (`etf` or `mutual_fund`) and `country` (three letters) filters. Up to 50 a page, with `next_cursor`. Read from our own symbol list, so it is open to every account and counts one call.

        Stability: stable.

        Args:
            country: Optional query parameter. Only funds in this country, three letters (USA).
            cursor: Optional query parameter. `next_cursor` of the previous page, with the same other parameters.
            q: Required query parameter. Start of a ticker or of a fund name, any case, at least 2 characters (for example `vf` or `vanguard 500`). Order: the exact ticker, other tickers, the start of a name, then the start of a later word of a name.
            type: Optional query parameter. Only ETFs or only mutual funds.

        Returns:
            Iterator[FundSearchResult]: Items yielded lazily across pages.
        """

        def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.FundSearchResult], str | None]:
            result = self.search(country=country, cursor=next_cursor, q=q, type=type)
            return [item for item in result.results], result.next_cursor

        return iterate(page, cursor)


class Fx:
    def __init__(self, transport: SyncTransport) -> None:
        self._transport = transport

    def convert_currency(
        self, *, amount: Decimal | str, from_: str, to: str
    ) -> models.FxConversion:
        """Convert Fx

        Stability: stable.

        Args:
            amount: Required query parameter.
            from_: Required query parameter.
            to: Required query parameter.

        Returns:
            FxConversion: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("amount", amount, "single", required=True, decimal=True)
        )
        _query.extend(
            encode_query("from", from_, "single", required=True, decimal=False)
        )
        _query.extend(encode_query("to", to, "single", required=True, decimal=False))
        return self._transport.request(
            "GET",
            encode_path("/v1/fx/convert", {}),
            _query,
            None,
            models.decode_FxConversion,
        )

    def rate_bars(
        self,
        base: str,
        *,
        acceleration: str | None = None,
        currency: str,
        cursor: str | None = None,
        end: str,
        fast_dperiod: int | None = None,
        fast_kperiod: int | None = None,
        fast_period: int | None = None,
        function: str | None = None,
        interval: str | None = None,
        limit: int | None = None,
        maximum: str | None = None,
        period: int | None = None,
        signal_period: int | None = None,
        slow_dperiod: int | None = None,
        slow_kperiod: int | None = None,
        slow_period: int | None = None,
        start: str,
    ) -> models.FxBars:
        """Get Fx Rate Bars

        Closed bars for one currency pair, from one minute to one day, with open, high, low and close. A pair with no bars of its own and no USD side (for example EUR/JPY) is computed from the two currencies' bars against USD and has a close only; with no bar in the range it answers `404 not_found`, which is not charged. With `interval` `1d`, `function` adds one technical indicator to each bar, computed by us with the formulas of the stock technicals route. A request may span at most 3 days of 1m bars, 14 days of 5m bars, 60 days of 15m bars; a longer range returns 400. Wider intervals have no cap.

        Stability: stable.

        Args:
            base: Required path parameter. The currency one unit of which is priced, for example `USD` or `EUR`. A pair we cannot serve returns `404 currency_not_supported`.
            acceleration: Optional query parameter. `sar` acceleration factor, 0.001 to 1 (up to 4 decimals), default 0.02.
            currency: Required query parameter.
            cursor: Optional query parameter.
            end: Required query parameter.
            fast_dperiod: Optional query parameter. `stochrsi` %D average, 2 to 400, default 3.
            fast_kperiod: Optional query parameter. `stochastic` fast %K window, or `stochrsi` RSI period and %K window, 2 to 400, default 14.
            fast_period: Optional query parameter. `macd` fast EMA, 2 to 400, default 12. Less than `slow_period`.
            function: Optional query parameter. Also send one technical indicator with each bar: `sma`, `ema`, `wma`, `rsi`, `macd`, `bbands`, `atr`, `stochastic`, `adx`, `dmi`, `cci`, `sar` or `stochrsi`. Needs `interval` `1d`. Computed by us from every daily bar up to the bar's own, so a value does not change with `start`.
            interval: Optional query parameter.
            limit: Optional query parameter.
            maximum: Optional query parameter. `sar` largest acceleration factor, 0.001 to 1, default 0.2. At least `acceleration`.
            period: Optional query parameter. Bars in the window, 2 to 400, for `sma`, `ema`, `wma`, `rsi`, `bbands`, `atr`, `adx`, `dmi` and `cci`. Defaults: 50 for `sma`, `ema` and `wma`, 14 for `rsi`, `atr`, `adx` and `dmi`, 20 for `bbands` and `cci`.
            signal_period: Optional query parameter. `macd` signal EMA, 2 to 400, default 9.
            slow_dperiod: Optional query parameter. `stochastic` %D average, 2 to 400, default 3.
            slow_kperiod: Optional query parameter. `stochastic` slow %K average, 2 to 400, default 3.
            slow_period: Optional query parameter. `macd` slow EMA, 2 to 400, default 26.
            start: Required query parameter.

        Returns:
            FxBars: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query(
                "acceleration", acceleration, "single", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query("currency", currency, "single", required=True, decimal=False)
        )
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("end", end, "single", required=True, decimal=False))
        _query.extend(
            encode_query(
                "fast_dperiod", fast_dperiod, "single", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query(
                "fast_kperiod", fast_kperiod, "single", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query(
                "fast_period", fast_period, "single", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query("function", function, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("interval", interval, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("maximum", maximum, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("period", period, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "signal_period", signal_period, "single", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query(
                "slow_dperiod", slow_dperiod, "single", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query(
                "slow_kperiod", slow_kperiod, "single", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query(
                "slow_period", slow_period, "single", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query("start", start, "single", required=True, decimal=False)
        )
        return self._transport.request(
            "GET",
            encode_path("/v1/fx/rates/{base}/bars", {"base": base}),
            _query,
            None,
            models.decode_FxBars,
        )

    def rate_bars_iter(
        self,
        base: str,
        *,
        acceleration: str | None = None,
        currency: str,
        cursor: str | None = None,
        end: str,
        fast_dperiod: int | None = None,
        fast_kperiod: int | None = None,
        fast_period: int | None = None,
        function: str | None = None,
        interval: str | None = None,
        limit: int | None = None,
        maximum: str | None = None,
        period: int | None = None,
        signal_period: int | None = None,
        slow_dperiod: int | None = None,
        slow_kperiod: int | None = None,
        slow_period: int | None = None,
        start: str,
    ) -> Iterator[models.FxBar]:
        """Get Fx Rate Bars

        Closed bars for one currency pair, from one minute to one day, with open, high, low and close. A pair with no bars of its own and no USD side (for example EUR/JPY) is computed from the two currencies' bars against USD and has a close only; with no bar in the range it answers `404 not_found`, which is not charged. With `interval` `1d`, `function` adds one technical indicator to each bar, computed by us with the formulas of the stock technicals route. A request may span at most 3 days of 1m bars, 14 days of 5m bars, 60 days of 15m bars; a longer range returns 400. Wider intervals have no cap.

        Stability: stable.

        Args:
            base: Required path parameter. The currency one unit of which is priced, for example `USD` or `EUR`. A pair we cannot serve returns `404 currency_not_supported`.
            acceleration: Optional query parameter. `sar` acceleration factor, 0.001 to 1 (up to 4 decimals), default 0.02.
            currency: Required query parameter.
            cursor: Optional query parameter.
            end: Required query parameter.
            fast_dperiod: Optional query parameter. `stochrsi` %D average, 2 to 400, default 3.
            fast_kperiod: Optional query parameter. `stochastic` fast %K window, or `stochrsi` RSI period and %K window, 2 to 400, default 14.
            fast_period: Optional query parameter. `macd` fast EMA, 2 to 400, default 12. Less than `slow_period`.
            function: Optional query parameter. Also send one technical indicator with each bar: `sma`, `ema`, `wma`, `rsi`, `macd`, `bbands`, `atr`, `stochastic`, `adx`, `dmi`, `cci`, `sar` or `stochrsi`. Needs `interval` `1d`. Computed by us from every daily bar up to the bar's own, so a value does not change with `start`.
            interval: Optional query parameter.
            limit: Optional query parameter.
            maximum: Optional query parameter. `sar` largest acceleration factor, 0.001 to 1, default 0.2. At least `acceleration`.
            period: Optional query parameter. Bars in the window, 2 to 400, for `sma`, `ema`, `wma`, `rsi`, `bbands`, `atr`, `adx`, `dmi` and `cci`. Defaults: 50 for `sma`, `ema` and `wma`, 14 for `rsi`, `atr`, `adx` and `dmi`, 20 for `bbands` and `cci`.
            signal_period: Optional query parameter. `macd` signal EMA, 2 to 400, default 9.
            slow_dperiod: Optional query parameter. `stochastic` %D average, 2 to 400, default 3.
            slow_kperiod: Optional query parameter. `stochastic` slow %K average, 2 to 400, default 3.
            slow_period: Optional query parameter. `macd` slow EMA, 2 to 400, default 26.
            start: Required query parameter.

        Returns:
            Iterator[FxBar]: Items yielded lazily across pages.
        """

        def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.FxBar], str | None]:
            result = self.rate_bars(
                base=base,
                acceleration=acceleration,
                currency=currency,
                cursor=next_cursor,
                end=end,
                fast_dperiod=fast_dperiod,
                fast_kperiod=fast_kperiod,
                fast_period=fast_period,
                function=function,
                interval=interval,
                limit=limit,
                maximum=maximum,
                period=period,
                signal_period=signal_period,
                slow_dperiod=slow_dperiod,
                slow_kperiod=slow_kperiod,
                slow_period=slow_period,
                start=start,
            )
            return [item for item in result.bars], result.next_cursor

        return iterate(page, cursor)

    def rate_history(
        self,
        base: str,
        *,
        currencies: builtins.list[str],
        cursor: str | None = None,
        end_date: str,
        limit: int | None = None,
        start_date: str,
    ) -> models.FxHistory:
        """Get Fx Rate History

        Stability: stable.

        Args:
            base: Required path parameter. Uppercase circulating ISO 4217 currency in the path.
            currencies: Required query parameter.
            cursor: Optional query parameter.
            end_date: Required query parameter.
            limit: Optional query parameter.
            start_date: Required query parameter.

        Returns:
            FxHistory: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query(
                "currencies", currencies, "comma_join", required=True, decimal=False
            )
        )
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("end_date", end_date, "single", required=True, decimal=False)
        )
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "start_date", start_date, "single", required=True, decimal=False
            )
        )
        return self._transport.request(
            "GET",
            encode_path("/v1/fx/rates/{base}/observations", {"base": base}),
            _query,
            None,
            models.decode_FxHistory,
        )

    def rate_history_iter(
        self,
        base: str,
        *,
        currencies: builtins.list[str],
        cursor: str | None = None,
        end_date: str,
        limit: int | None = None,
        start_date: str,
    ) -> Iterator[models.FxHistoricalObservation]:
        """Get Fx Rate History

        Stability: stable.

        Args:
            base: Required path parameter. Uppercase circulating ISO 4217 currency in the path.
            currencies: Required query parameter.
            cursor: Optional query parameter.
            end_date: Required query parameter.
            limit: Optional query parameter.
            start_date: Required query parameter.

        Returns:
            Iterator[FxHistoricalObservation]: Items yielded lazily across pages.
        """

        def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.FxHistoricalObservation], str | None]:
            result = self.rate_history(
                base=base,
                currencies=currencies,
                cursor=next_cursor,
                end_date=end_date,
                limit=limit,
                start_date=start_date,
            )
            return [item for item in result.observations], result.next_cursor

        return iterate(page, cursor)

    def rates(
        self, base: str, *, currencies: builtins.list[str] | None = None
    ) -> models.FxRates:
        """Get Fx Rates

        Stability: stable.

        Args:
            base: Required path parameter. Required uppercase circulating ISO 4217 code.
            currencies: Optional query parameter.

        Returns:
            FxRates: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query(
                "currencies", currencies, "comma_join", required=False, decimal=False
            )
        )
        return self._transport.request(
            "GET",
            encode_path("/v1/fx/rates/{base}", {"base": base}),
            _query,
            None,
            models.decode_FxRates,
        )

    def list_currencies(self) -> models.CurrencyList:
        """List Currencies

        Stability: stable.

        Returns:
            CurrencyList: Decoded response with header metadata.
        """
        _query: Query = []
        return self._transport.request(
            "GET",
            encode_path("/v1/fx/currencies", {}),
            _query,
            None,
            models.decode_CurrencyList,
        )


class Positions:
    def __init__(self, transport: SyncTransport) -> None:
        self._transport = transport

    def history(
        self,
        market: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        report: str | None = None,
        start: str | None = None,
    ) -> models.PositionsHistory:
        """Weekly trader positions of a futures market

        One market's weeks in one CFTC report, newest first: legacy from 1986, disaggregated and financial from 2006. Each week has every trader category's net position and net change. Up to 1,000 weeks a page, with `next_cursor`. One call a page; a page with no week is free. Source: US Commodity Futures Trading Commission.

        Stability: stable.

        Args:
            market: Required path parameter. A CFTC contract market code from the list, such as 088691, or a commodity or currency id such as XAU, WTI or EUR.
            cursor: Optional query parameter. `next_cursor` of the page before. Send the same filters with it.
            end: Optional query parameter. Last report date, YYYY-MM-DD.
            limit: Optional query parameter. Weeks in a page, 1 to 1000.
            report: Optional query parameter. legacy (every market, from 1986), disaggregated (physical commodities, from 2006) or financial (financial futures, from 2006).
            start: Optional query parameter. First report date, YYYY-MM-DD.

        Returns:
            PositionsHistory: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("report", report, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        return self._transport.request(
            "GET",
            encode_path("/v1/markets/positions/{market}/history", {"market": market}),
            _query,
            None,
            models.decode_PositionsHistory,
        )

    def history_iter(
        self,
        market: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        report: str | None = None,
        start: str | None = None,
    ) -> Iterator[models.PositionsWeek]:
        """Weekly trader positions of a futures market

        One market's weeks in one CFTC report, newest first: legacy from 1986, disaggregated and financial from 2006. Each week has every trader category's net position and net change. Up to 1,000 weeks a page, with `next_cursor`. One call a page; a page with no week is free. Source: US Commodity Futures Trading Commission.

        Stability: stable.

        Args:
            market: Required path parameter. A CFTC contract market code from the list, such as 088691, or a commodity or currency id such as XAU, WTI or EUR.
            cursor: Optional query parameter. `next_cursor` of the page before. Send the same filters with it.
            end: Optional query parameter. Last report date, YYYY-MM-DD.
            limit: Optional query parameter. Weeks in a page, 1 to 1000.
            report: Optional query parameter. legacy (every market, from 1986), disaggregated (physical commodities, from 2006) or financial (financial futures, from 2006).
            start: Optional query parameter. First report date, YYYY-MM-DD.

        Returns:
            Iterator[PositionsWeek]: Items yielded lazily across pages.
        """

        def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.PositionsWeek], str | None]:
            result = self.history(
                market=market,
                cursor=next_cursor,
                end=end,
                limit=limit,
                report=report,
                start=start,
            )
            return [item for item in result.weeks], result.next_cursor

        return iterate(page, cursor)

    def get_market(self, market: str) -> models.PositionsMarket:
        """Latest trader positions of a futures market

        The newest week of each CFTC report that covers the market: open interest and the long, short and spreading contracts of each trader category, with the changes from the week before, and each category's net position (long minus short) with its change from the previous report. Weekly, futures only; positions, no prices. Source: US Commodity Futures Trading Commission.

        Stability: stable.

        Args:
            market: Required path parameter. A CFTC contract market code from the list, such as 088691, or a commodity or currency id such as XAU, WTI or EUR.

        Returns:
            PositionsMarket: Decoded response with header metadata.
        """
        _query: Query = []
        return self._transport.request(
            "GET",
            encode_path("/v1/markets/positions/{market}", {"market": market}),
            _query,
            None,
            models.decode_PositionsMarket,
        )

    def list_markets(self) -> models.PositionsMarkets:
        """Futures markets with trader positions

        Every US futures market in the CFTC's current Commitments of Traders reports, with its code, name, newest week and reports. A market we serve a commodity or currency for carries that id. Positions only, no prices. Source: US Commodity Futures Trading Commission.

        Stability: stable.

        Returns:
            PositionsMarkets: Decoded response with header metadata.
        """
        _query: Query = []
        return self._transport.request(
            "GET",
            encode_path("/v1/markets/positions", {}),
            _query,
            None,
            models.decode_PositionsMarkets,
        )


class Predictions:
    def __init__(self, transport: SyncTransport) -> None:
        self._transport = transport

    def get_accuracy(self, topic_id: str) -> models.PredictionAccuracy:
        """Get the accuracy of one prediction topic

        One topic read 1 hour, 1 day and 7 days before the close: for a price topic how far the market's median was from the settled value, for a yes or no topic how often the favourite won. Void events are not counted. A figure is null with a reason when fewer than 20 events stand behind it.

        Stability: stable.

        Args:
            topic_id: Required path parameter. Prediction topic id: lowercase words joined by dashes, for example aus-rba.

        Returns:
            PredictionAccuracy: Decoded response with header metadata.
        """
        _query: Query = []
        return self._transport.request(
            "GET",
            encode_path("/v1/predictions/accuracy/{topic_id}", {"topic_id": topic_id}),
            _query,
            None,
            models.decode_PredictionAccuracy,
        )

    def binary(self, event_id: str, *, at: str | None = None) -> models.BinaryEvent:
        """Get Binary Prediction

        Stability: stable.

        Args:
            event_id: Required path parameter. An event id, such as usa-cpi-yoy-2026-09.
            at: Optional query parameter.

        Returns:
            BinaryEvent: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(encode_query("at", at, "single", required=False, decimal=False))
        return self._transport.request(
            "GET",
            encode_path("/v1/predictions/binary/{event_id}", {"event_id": event_id}),
            _query,
            None,
            models.decode_BinaryEvent,
        )

    def binary_history(
        self,
        event_id: str,
        *,
        cursor: str | None = None,
        end: str,
        interval: str | None = None,
        start: str,
    ) -> models.PredictionHistory:
        """Get Binary Prediction History

        Stability: stable.

        Args:
            event_id: Required path parameter. An event id, such as usa-cpi-yoy-2026-09.
            cursor: Optional query parameter.
            end: Required query parameter.
            interval: Optional query parameter.
            start: Required query parameter.

        Returns:
            PredictionHistory: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("end", end, "single", required=True, decimal=False))
        _query.extend(
            encode_query("interval", interval, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("start", start, "single", required=True, decimal=False)
        )
        return self._transport.request(
            "GET",
            encode_path(
                "/v1/predictions/binary/{event_id}/history", {"event_id": event_id}
            ),
            _query,
            None,
            models.decode_PredictionHistory,
        )

    def binary_history_iter(
        self,
        event_id: str,
        *,
        cursor: str | None = None,
        end: str,
        interval: str | None = None,
        start: str,
    ) -> Iterator[models.PredictionSeries]:
        """Get Binary Prediction History

        Stability: stable.

        Args:
            event_id: Required path parameter. An event id, such as usa-cpi-yoy-2026-09.
            cursor: Optional query parameter.
            end: Required query parameter.
            interval: Optional query parameter.
            start: Required query parameter.

        Returns:
            Iterator[PredictionSeries]: Items yielded lazily across pages.
        """

        def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.PredictionSeries], str | None]:
            result = self.binary_history(
                event_id=event_id,
                cursor=next_cursor,
                end=end,
                interval=interval,
                start=start,
            )
            return [item for item in result.series], result.next_cursor

        return iterate(page, cursor)

    def extreme(self, event_id: str, *, at: str | None = None) -> models.ExtremeEvent:
        """Get Extreme Prediction

        Stability: stable.

        Args:
            event_id: Required path parameter. An event id, such as usa-cpi-yoy-2026-09.
            at: Optional query parameter.

        Returns:
            ExtremeEvent: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(encode_query("at", at, "single", required=False, decimal=False))
        return self._transport.request(
            "GET",
            encode_path("/v1/predictions/extreme/{event_id}", {"event_id": event_id}),
            _query,
            None,
            models.decode_ExtremeEvent,
        )

    def extreme_history(
        self,
        event_id: str,
        *,
        cursor: str | None = None,
        end: str,
        interval: str | None = None,
        start: str,
    ) -> models.PredictionHistory:
        """Get Extreme Prediction History

        Stability: stable.

        Args:
            event_id: Required path parameter. An event id, such as usa-cpi-yoy-2026-09.
            cursor: Optional query parameter.
            end: Required query parameter.
            interval: Optional query parameter.
            start: Required query parameter.

        Returns:
            PredictionHistory: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("end", end, "single", required=True, decimal=False))
        _query.extend(
            encode_query("interval", interval, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("start", start, "single", required=True, decimal=False)
        )
        return self._transport.request(
            "GET",
            encode_path(
                "/v1/predictions/extreme/{event_id}/history", {"event_id": event_id}
            ),
            _query,
            None,
            models.decode_PredictionHistory,
        )

    def extreme_history_iter(
        self,
        event_id: str,
        *,
        cursor: str | None = None,
        end: str,
        interval: str | None = None,
        start: str,
    ) -> Iterator[models.PredictionSeries]:
        """Get Extreme Prediction History

        Stability: stable.

        Args:
            event_id: Required path parameter. An event id, such as usa-cpi-yoy-2026-09.
            cursor: Optional query parameter.
            end: Required query parameter.
            interval: Optional query parameter.
            start: Required query parameter.

        Returns:
            Iterator[PredictionSeries]: Items yielded lazily across pages.
        """

        def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.PredictionSeries], str | None]:
            result = self.extreme_history(
                event_id=event_id,
                cursor=next_cursor,
                end=end,
                interval=interval,
                start=start,
            )
            return [item for item in result.series], result.next_cursor

        return iterate(page, cursor)

    def policy_path(self, authority: str) -> models.PolicyPath:
        """Get Policy Path

        Stability: stable.

        Args:
            authority: Required path parameter. federal-reserve, european-central-bank, bank-of-england, bank-of-japan, bank-of-canada, reserve-bank-of-australia or bank-indonesia.

        Returns:
            PolicyPath: Decoded response with header metadata.
        """
        _query: Query = []
        return self._transport.request(
            "GET",
            encode_path(
                "/v1/predictions/policy-paths/{authority}", {"authority": authority}
            ),
            _query,
            None,
            models.decode_PolicyPath,
        )

    def policy_path_history(
        self, authority: str, *, end: str, start: str
    ) -> models.PolicyPathHistory:
        """Get Policy Path History

        Stability: stable.

        Args:
            authority: Required path parameter. federal-reserve, european-central-bank, bank-of-england, bank-of-japan, bank-of-canada, reserve-bank-of-australia or bank-indonesia.
            end: Required query parameter.
            start: Required query parameter.

        Returns:
            PolicyPathHistory: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(encode_query("end", end, "single", required=True, decimal=False))
        _query.extend(
            encode_query("start", start, "single", required=True, decimal=False)
        )
        return self._transport.request(
            "GET",
            encode_path(
                "/v1/predictions/policy-paths/{authority}/history",
                {"authority": authority},
            ),
            _query,
            None,
            models.decode_PolicyPathHistory,
        )

    def scalar(self, event_id: str, *, at: str | None = None) -> models.ScalarEvent:
        """Get Scalar Prediction

        Stability: stable.

        Args:
            event_id: Required path parameter. An event id, such as usa-cpi-yoy-2026-09.
            at: Optional query parameter.

        Returns:
            ScalarEvent: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(encode_query("at", at, "single", required=False, decimal=False))
        return self._transport.request(
            "GET",
            encode_path("/v1/predictions/scalar/{event_id}", {"event_id": event_id}),
            _query,
            None,
            models.decode_ScalarEvent,
        )

    def scalar_history(
        self,
        event_id: str,
        *,
        cursor: str | None = None,
        end: str,
        interval: str | None = None,
        start: str,
    ) -> models.PredictionHistory:
        """Get Scalar Prediction History

        Stability: stable.

        Args:
            event_id: Required path parameter. An event id, such as usa-cpi-yoy-2026-09.
            cursor: Optional query parameter.
            end: Required query parameter.
            interval: Optional query parameter.
            start: Required query parameter.

        Returns:
            PredictionHistory: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("end", end, "single", required=True, decimal=False))
        _query.extend(
            encode_query("interval", interval, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("start", start, "single", required=True, decimal=False)
        )
        return self._transport.request(
            "GET",
            encode_path(
                "/v1/predictions/scalar/{event_id}/history", {"event_id": event_id}
            ),
            _query,
            None,
            models.decode_PredictionHistory,
        )

    def scalar_history_iter(
        self,
        event_id: str,
        *,
        cursor: str | None = None,
        end: str,
        interval: str | None = None,
        start: str,
    ) -> Iterator[models.PredictionSeries]:
        """Get Scalar Prediction History

        Stability: stable.

        Args:
            event_id: Required path parameter. An event id, such as usa-cpi-yoy-2026-09.
            cursor: Optional query parameter.
            end: Required query parameter.
            interval: Optional query parameter.
            start: Required query parameter.

        Returns:
            Iterator[PredictionSeries]: Items yielded lazily across pages.
        """

        def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.PredictionSeries], str | None]:
            result = self.scalar_history(
                event_id=event_id,
                cursor=next_cursor,
                end=end,
                interval=interval,
                start=start,
            )
            return [item for item in result.series], result.next_cursor

        return iterate(page, cursor)

    def timing(self, event_id: str, *, at: str | None = None) -> models.TimingEvent:
        """Get Timing Prediction

        Stability: stable.

        Args:
            event_id: Required path parameter. An event id, such as usa-cpi-yoy-2026-09.
            at: Optional query parameter.

        Returns:
            TimingEvent: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(encode_query("at", at, "single", required=False, decimal=False))
        return self._transport.request(
            "GET",
            encode_path("/v1/predictions/timing/{event_id}", {"event_id": event_id}),
            _query,
            None,
            models.decode_TimingEvent,
        )

    def timing_history(
        self,
        event_id: str,
        *,
        cursor: str | None = None,
        end: str,
        interval: str | None = None,
        start: str,
    ) -> models.PredictionHistory:
        """Get Timing Prediction History

        Stability: stable.

        Args:
            event_id: Required path parameter. An event id, such as usa-cpi-yoy-2026-09.
            cursor: Optional query parameter.
            end: Required query parameter.
            interval: Optional query parameter.
            start: Required query parameter.

        Returns:
            PredictionHistory: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("end", end, "single", required=True, decimal=False))
        _query.extend(
            encode_query("interval", interval, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("start", start, "single", required=True, decimal=False)
        )
        return self._transport.request(
            "GET",
            encode_path(
                "/v1/predictions/timing/{event_id}/history", {"event_id": event_id}
            ),
            _query,
            None,
            models.decode_PredictionHistory,
        )

    def timing_history_iter(
        self,
        event_id: str,
        *,
        cursor: str | None = None,
        end: str,
        interval: str | None = None,
        start: str,
    ) -> Iterator[models.PredictionSeries]:
        """Get Timing Prediction History

        Stability: stable.

        Args:
            event_id: Required path parameter. An event id, such as usa-cpi-yoy-2026-09.
            cursor: Optional query parameter.
            end: Required query parameter.
            interval: Optional query parameter.
            start: Required query parameter.

        Returns:
            Iterator[PredictionSeries]: Items yielded lazily across pages.
        """

        def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.PredictionSeries], str | None]:
            result = self.timing_history(
                event_id=event_id,
                cursor=next_cursor,
                end=end,
                interval=interval,
                start=start,
            )
            return [item for item in result.series], result.next_cursor

        return iterate(page, cursor)

    def get_topic(self, topic_id: str) -> models.PredictionTopicDetail:
        """Get Prediction Topic

        Stability: stable.

        Args:
            topic_id: Required path parameter. A topic id, such as usa-cpi-yoy.

        Returns:
            PredictionTopicDetail: Decoded response with header metadata.
        """
        _query: Query = []
        return self._transport.request(
            "GET",
            encode_path("/v1/predictions/topics/{topic_id}", {"topic_id": topic_id}),
            _query,
            None,
            models.decode_PredictionTopicDetail,
        )

    def list_accuracy(self) -> models.PredictionAccuracyList:
        """List prediction accuracy by topic

        For every prediction topic with a settled event, read 1 hour, 1 day and 7 days before the close: for a price topic how far the market's median was from the settled value, for a yes or no topic how often the favourite won. Void events are not counted. A figure is null with a reason when fewer than 20 events stand behind it.

        Stability: stable.

        Returns:
            PredictionAccuracyList: Decoded response with header metadata.
        """
        _query: Query = []
        return self._transport.request(
            "GET",
            encode_path("/v1/predictions/accuracy", {}),
            _query,
            None,
            models.decode_PredictionAccuracyList,
        )

    def list_events(
        self,
        *,
        cursor: str | None = None,
        from_: str | None = None,
        limit: int | None = None,
        release_id: str | None = None,
        shape: str | None = None,
        status: str | None = None,
        to: str | None = None,
        topic: str | None = None,
    ) -> models.PredictionEventsPage:
        """List Prediction Events

        Stability: stable.

        Args:
            cursor: Optional query parameter.
            from_: Optional query parameter.
            limit: Optional query parameter.
            release_id: Optional query parameter.
            shape: Optional query parameter.
            status: Optional query parameter.
            to: Optional query parameter.
            topic: Optional query parameter.

        Returns:
            PredictionEventsPage: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("from", from_, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "release_id", release_id, "single", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query("shape", shape, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("status", status, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("to", to, "single", required=False, decimal=False))
        _query.extend(
            encode_query("topic", topic, "single", required=False, decimal=False)
        )
        return self._transport.request(
            "GET",
            encode_path("/v1/predictions/events", {}),
            _query,
            None,
            models.decode_PredictionEventsPage,
        )

    def list_events_iter(
        self,
        *,
        cursor: str | None = None,
        from_: str | None = None,
        limit: int | None = None,
        release_id: str | None = None,
        shape: str | None = None,
        status: str | None = None,
        to: str | None = None,
        topic: str | None = None,
    ) -> Iterator[models.PredictionEventSummary]:
        """List Prediction Events

        Stability: stable.

        Args:
            cursor: Optional query parameter.
            from_: Optional query parameter.
            limit: Optional query parameter.
            release_id: Optional query parameter.
            shape: Optional query parameter.
            status: Optional query parameter.
            to: Optional query parameter.
            topic: Optional query parameter.

        Returns:
            Iterator[PredictionEventSummary]: Items yielded lazily across pages.
        """

        def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.PredictionEventSummary], str | None]:
            result = self.list_events(
                cursor=next_cursor,
                from_=from_,
                limit=limit,
                release_id=release_id,
                shape=shape,
                status=status,
                to=to,
                topic=topic,
            )
            return [item for item in result.events], result.next_cursor

        return iterate(page, cursor)

    def list_topics(
        self, *, group: str | None = None, include_ended: bool | None = None
    ) -> models.PredictionTopics:
        """List Prediction Topics

        Stability: stable.

        Args:
            group: Optional query parameter.
            include_ended: Optional query parameter. Also list topics that have ended. They are left out by default.

        Returns:
            PredictionTopics: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("group", group, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "include_ended", include_ended, "single", required=False, decimal=False
            )
        )
        return self._transport.request(
            "GET",
            encode_path("/v1/predictions/topics", {}),
            _query,
            None,
            models.decode_PredictionTopics,
        )


class Sanctions:
    def __init__(self, transport: SyncTransport) -> None:
        self._transport = transport

    def algorithms(self) -> models.SanctionsAlgorithms:
        """The matching algorithm

        The features a match scores and their weights. Free.

        Stability: stable.

        Returns:
            SanctionsAlgorithms: Decoded response with header metadata.
        """
        _query: Query = []
        return self._transport.request(
            "GET",
            encode_path("/v1/sanctions/algorithms", {}),
            _query,
            None,
            models.decode_SanctionsAlgorithms,
        )

    def catalog(self) -> models.SanctionsCatalog:
        """The sanctions datasets

        Each list and collection, with its counts and when we last read it. Free.

        Stability: stable.

        Returns:
            SanctionsCatalog: Decoded response with header metadata.
        """
        _query: Query = []
        return self._transport.request(
            "GET",
            encode_path("/v1/sanctions/catalog", {}),
            _query,
            None,
            models.decode_SanctionsCatalog,
        )

    def entity(self, id: str, *, nested: bool | None = None) -> models.SanctionsEntity:
        """One sanctioned entity

        An entity by its id, with its addresses and sanctions. An id that was merged into another answers 308 with the new address. An entity taken off every list has `target` false. One call.

        Stability: stable.

        Args:
            id: Required path parameter. The `id` of an entity from a match or a search, such as unsc-112138.
            nested: Optional query parameter. Give addresses and sanctions as whole entities inside the answer.

        Returns:
            SanctionsEntity: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("nested", nested, "single", required=False, decimal=False)
        )
        return self._transport.request(
            "GET",
            encode_path("/v1/sanctions/entities/{id}", {"id": id}),
            _query,
            None,
            models.decode_SanctionsEntity,
        )

    def match(
        self,
        dataset: str,
        *,
        algorithm: str | None = None,
        changed_since: str | None = None,
        cutoff: Decimal | str | None = None,
        exclude_dataset: builtins.list[str] | None = None,
        exclude_entity_ids: builtins.list[str] | None = None,
        exclude_schema: builtins.list[str] | None = None,
        include_dataset: builtins.list[str] | None = None,
        limit: int | None = None,
        threshold: Decimal | str | None = None,
        topics: builtins.list[str] | None = None,
        queries: object,
        weights: object | None | Unset = UNSET,
    ) -> models.SanctionsMatchResponse:
        """Match people and companies against the sanctions lists

        Send 1 to 100 queries, each a FollowTheMoney schema with names and, if known, birth date and country. Each answer ranks listed entities with a score from 0 to 1, `match` at the threshold, and what each feature compared. A match is a reason to check, not proof of identity. 10 calls for each query; a refused request costs nothing.

        Stability: stable.

        Args:
            dataset: Required path parameter. The lists to look in: default or sanctions (all five), us_ofac_sdn, us_ofac_cons, eu_fsf, gb_fcdo_sanctions or un_sc_sanctions.
            algorithm: Optional query parameter. The matcher; there is one, so both name it.
            changed_since: Optional query parameter. Keep entities changed on or after this date or time, such as 2026-11-01.
            cutoff: Optional query parameter. Leave out results under this score. Default 0.7, or the threshold if lower.
            exclude_dataset: Optional query parameter. Leave these lists out. Repeat it for more than one. Each name must be a dataset, and one list must be left to search, or the answer is 400.
            exclude_entity_ids: Optional query parameter. Leave out these entity ids, up to 500.
            exclude_schema: Optional query parameter. Leave out entities of these FollowTheMoney schemas.
            include_dataset: Optional query parameter. Keep these lists of the dataset only. Repeat it for more than one. Each name must be a dataset, and one list must be left to search, or the answer is 400.
            limit: Optional query parameter. Most results per query, 1 to 500.
            threshold: Optional query parameter. A result at this score or above has match: true.
            topics: Optional query parameter. Keep entities with one of these topics. The only topic here is sanction.
            queries: Required body parameter. 1 to 100 queries, each under a key of your own. Each query is 10 calls.
            weights: Optional body parameter. Replace the weight of a feature by its name; see /v1/sanctions/algorithms.

        Returns:
            SanctionsMatchResponse: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query(
                "algorithm", algorithm, "single", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query(
                "changed_since", changed_since, "single", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query("cutoff", cutoff, "single", required=False, decimal=True)
        )
        _query.extend(
            encode_query(
                "exclude_dataset",
                exclude_dataset,
                "repeat",
                required=False,
                decimal=False,
            )
        )
        _query.extend(
            encode_query(
                "exclude_entity_ids",
                exclude_entity_ids,
                "repeat",
                required=False,
                decimal=False,
            )
        )
        _query.extend(
            encode_query(
                "exclude_schema",
                exclude_schema,
                "repeat",
                required=False,
                decimal=False,
            )
        )
        _query.extend(
            encode_query(
                "include_dataset",
                include_dataset,
                "repeat",
                required=False,
                decimal=False,
            )
        )
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("threshold", threshold, "single", required=False, decimal=True)
        )
        _query.extend(
            encode_query("topics", topics, "repeat", required=False, decimal=False)
        )
        return self._transport.request(
            "POST",
            encode_path("/v1/sanctions/match/{dataset}", {"dataset": dataset}),
            _query,
            encode_body({"queries": queries, "weights": weights}),
            models.decode_SanctionsMatchResponse,
        )

    def search(
        self,
        dataset: str,
        *,
        changed_since: str | None = None,
        countries: builtins.list[str] | None = None,
        datasets: builtins.list[str] | None = None,
        exclude_dataset: builtins.list[str] | None = None,
        exclude_schema: builtins.list[str] | None = None,
        facets: builtins.list[str] | None = None,
        fuzzy: bool | None = None,
        include_dataset: builtins.list[str] | None = None,
        limit: int | None = None,
        offset: int | None = None,
        q: str | None = None,
        schema: str | None = None,
        simple: bool | None = None,
        target: bool | None = None,
        topics: builtins.list[str] | None = None,
    ) -> models.SanctionsSearchResponse:
        """Search the sanctions lists

        Entities by the words of a name, with filters and facets. To screen a party, use match, which scores it. One call.

        Stability: stable.

        Args:
            dataset: Required path parameter. The lists to look in: default or sanctions (all five), us_ofac_sdn, us_ofac_cons, eu_fsf, gb_fcdo_sanctions or un_sc_sanctions.
            changed_since: Optional query parameter. Keep entities changed on or after this date or time, such as 2026-11-01.
            countries: Optional query parameter. Keep entities with this country: a two letter code, such as kp.
            datasets: Optional query parameter. The same as include_dataset.
            exclude_dataset: Optional query parameter. Leave these lists out. Repeat it for more than one. Each name must be a dataset, and one list must be left to search, or the answer is 400.
            exclude_schema: Optional query parameter. Leave out entities of these FollowTheMoney schemas.
            facets: Optional query parameter. Facets to count: countries, topics and datasets, all by default.
            fuzzy: Optional query parameter. Also find names that are only alike. Off, every word must be in one name.
            include_dataset: Optional query parameter. Keep these lists of the dataset only. Repeat it for more than one. Each name must be a dataset, and one list must be left to search, or the answer is 400.
            limit: Optional query parameter. Results per page, 0 to 500.
            offset: Optional query parameter. Results to skip, 0 to 9499.
            q: Optional query parameter. Words of a name. Empty lists every entity the filters keep.
            schema: Optional query parameter. Keep entities of this schema and the ones under it.
            simple: Optional query parameter. Accepted. q is always read as plain words.
            target: Optional query parameter. false finds nothing: every entity here is a sanctions target.
            topics: Optional query parameter. Keep entities with one of these topics. The only topic here is sanction.

        Returns:
            SanctionsSearchResponse: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query(
                "changed_since", changed_since, "single", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query(
                "countries", countries, "repeat", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query("datasets", datasets, "repeat", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "exclude_dataset",
                exclude_dataset,
                "repeat",
                required=False,
                decimal=False,
            )
        )
        _query.extend(
            encode_query(
                "exclude_schema",
                exclude_schema,
                "repeat",
                required=False,
                decimal=False,
            )
        )
        _query.extend(
            encode_query("facets", facets, "repeat", required=False, decimal=False)
        )
        _query.extend(
            encode_query("fuzzy", fuzzy, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "include_dataset",
                include_dataset,
                "repeat",
                required=False,
                decimal=False,
            )
        )
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("offset", offset, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("q", q, "single", required=False, decimal=False))
        _query.extend(
            encode_query("schema", schema, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("simple", simple, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("target", target, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("topics", topics, "repeat", required=False, decimal=False)
        )
        return self._transport.request(
            "GET",
            encode_path("/v1/sanctions/search/{dataset}", {"dataset": dataset}),
            _query,
            None,
            models.decode_SanctionsSearchResponse,
        )


class Trade:
    def __init__(self, transport: SyncTransport) -> None:
        self._transport = transport

    def coverage(self, *, country: str | None = None) -> models.TradeCoverage:
        """What the trade routes hold for each country

        One row per country: who answers the partners route and the products route (the country's own statistics office, other countries' reports, or UN Comtrade), how deep the partner list goes, the source that answers today (`answers_with`), every source held (`tiers_held`, the `basis` values that answer) and the months held. Free: this call is not charged.

        Stability: stable.

        Args:
            country: Optional query parameter.

        Returns:
            TradeCoverage: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("country", country, "single", required=False, decimal=False)
        )
        return self._transport.request(
            "GET",
            encode_path("/v1/trade/coverage", {}),
            _query,
            None,
            models.decode_TradeCoverage,
        )

    def flows(
        self,
        *,
        basis: str | None = None,
        currency: str | None = None,
        cursor: str | None = None,
        end: str | None = None,
        flow: str | None = None,
        hs: str | None = None,
        include_groups: bool | None = None,
        limit: int | None = None,
        partner: str | None = None,
        reporter: str | None = None,
        start: str | None = None,
    ) -> models.TradeFlows:
        """Open trade query over reporters, partners and products

        Exports and imports for any reporters, partners and HS chapters (comma lists of up to 10), over every tier Narwhal holds: one row per reporter, month, flow, partner and chapter, each naming its own `basis`, `source` and `currency`. Answers \"top exporters of product X\" and \"A against B\" in one call. Covers at most 12 months; without `start` and `end` each reporter's newest month. A named reporter held by no source of its own is answered from other countries' reports, labelled partner_reported. Every page is one charged call; an empty answer is free.

        Stability: stable.

        Args:
            basis: Optional query parameter.
            currency: Optional query parameter.
            cursor: Optional query parameter.
            end: Optional query parameter.
            flow: Optional query parameter.
            hs: Optional query parameter.
            include_groups: Optional query parameter.
            limit: Optional query parameter.
            partner: Optional query parameter.
            reporter: Optional query parameter.
            start: Optional query parameter.

        Returns:
            TradeFlows: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("basis", basis, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("currency", currency, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(
            encode_query("flow", flow, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("hs", hs, "single", required=False, decimal=False))
        _query.extend(
            encode_query(
                "include_groups",
                include_groups,
                "single",
                required=False,
                decimal=False,
            )
        )
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("partner", partner, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("reporter", reporter, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        return self._transport.request(
            "GET",
            encode_path("/v1/trade/flows", {}),
            _query,
            None,
            models.decode_TradeFlows,
        )

    def flows_iter(
        self,
        *,
        basis: str | None = None,
        currency: str | None = None,
        cursor: str | None = None,
        end: str | None = None,
        flow: str | None = None,
        hs: str | None = None,
        include_groups: bool | None = None,
        limit: int | None = None,
        partner: str | None = None,
        reporter: str | None = None,
        start: str | None = None,
    ) -> Iterator[models.TradeFlowRow]:
        """Open trade query over reporters, partners and products

        Exports and imports for any reporters, partners and HS chapters (comma lists of up to 10), over every tier Narwhal holds: one row per reporter, month, flow, partner and chapter, each naming its own `basis`, `source` and `currency`. Answers \"top exporters of product X\" and \"A against B\" in one call. Covers at most 12 months; without `start` and `end` each reporter's newest month. A named reporter held by no source of its own is answered from other countries' reports, labelled partner_reported. Every page is one charged call; an empty answer is free.

        Stability: stable.

        Args:
            basis: Optional query parameter.
            currency: Optional query parameter.
            cursor: Optional query parameter.
            end: Optional query parameter.
            flow: Optional query parameter.
            hs: Optional query parameter.
            include_groups: Optional query parameter.
            limit: Optional query parameter.
            partner: Optional query parameter.
            reporter: Optional query parameter.
            start: Optional query parameter.

        Returns:
            Iterator[TradeFlowRow]: Items yielded lazily across pages.
        """

        def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.TradeFlowRow], str | None]:
            result = self.flows(
                basis=basis,
                currency=currency,
                cursor=next_cursor,
                end=end,
                flow=flow,
                hs=hs,
                include_groups=include_groups,
                limit=limit,
                partner=partner,
                reporter=reporter,
                start=start,
            )
            return [item for item in result.rows], result.next_cursor

        return iterate(page, cursor)

    def get_hs_code(
        self, code: str, *, edition: str | None = None
    ) -> models.HsCodeDetail:
        """One HS code with its children

        One code of an HS edition: its name, level, parent and the codes one level down. A code that the edition does not have is not found.

        Stability: stable.

        Args:
            code: Required path parameter. An HS code of 2, 4 or 6 digits, such as `85`, `8517` or `851713`, without dots. Any other form answers 400.
            edition: Optional query parameter.

        Returns:
            HsCodeDetail: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("edition", edition, "single", required=False, decimal=False)
        )
        return self._transport.request(
            "GET",
            encode_path("/v1/trade/hs-codes/{code}", {"code": code}),
            _query,
            None,
            models.decode_HsCodeDetail,
        )

    def partners(
        self,
        country: str,
        *,
        basis: str | None = None,
        change: bool | None = None,
        currency: str | None = None,
        cursor: str | None = None,
        end: str | None = None,
        flow: str | None = None,
        hs: str | None = None,
        include_groups: bool | None = None,
        limit: int | None = None,
        partner: str | None = None,
        share: bool | None = None,
        start: str | None = None,
        top: int | None = None,
        ytd: bool | None = None,
    ) -> models.TradePartners:
        """A country's exports and imports by partner

        Goods trade of one reporting country from its own customs office: one row per partner, month and flow. Without `start` and `end` the answer is the latest month. `hs` (2, 4 or 6 digits) limits it to one product. `totals` sets the publisher's own total beside the sum of the rows. `currency=USD` converts each month with its average daily rate and lists the rates in `fx`. `top`, `share`, `ytd`, `change` and `include_groups` are calculated options (at most 12 months). Every page is one charged call.

        Stability: stable.

        Args:
            country: Required path parameter. ISO 3166-1 alpha-3 code of the reporting country, in capitals, such as `GBR`. A code that is not a country answers 400. A country with no figures answers 404 `country_not_covered`.
            basis: Optional query parameter.
            change: Optional query parameter.
            currency: Optional query parameter.
            cursor: Optional query parameter.
            end: Optional query parameter.
            flow: Optional query parameter.
            hs: Optional query parameter.
            include_groups: Optional query parameter.
            limit: Optional query parameter.
            partner: Optional query parameter.
            share: Optional query parameter.
            start: Optional query parameter.
            top: Optional query parameter.
            ytd: Optional query parameter.

        Returns:
            TradePartners: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("basis", basis, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("change", change, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("currency", currency, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(
            encode_query("flow", flow, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("hs", hs, "single", required=False, decimal=False))
        _query.extend(
            encode_query(
                "include_groups",
                include_groups,
                "single",
                required=False,
                decimal=False,
            )
        )
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("partner", partner, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("share", share, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("top", top, "single", required=False, decimal=False))
        _query.extend(encode_query("ytd", ytd, "single", required=False, decimal=False))
        return self._transport.request(
            "GET",
            encode_path("/v1/trade/{country}/partners", {"country": country}),
            _query,
            None,
            models.decode_TradePartners,
        )

    def partners_iter(
        self,
        country: str,
        *,
        basis: str | None = None,
        change: bool | None = None,
        currency: str | None = None,
        cursor: str | None = None,
        end: str | None = None,
        flow: str | None = None,
        hs: str | None = None,
        include_groups: bool | None = None,
        limit: int | None = None,
        partner: str | None = None,
        share: bool | None = None,
        start: str | None = None,
        top: int | None = None,
        ytd: bool | None = None,
    ) -> Iterator[models.TradePartnerRow]:
        """A country's exports and imports by partner

        Goods trade of one reporting country from its own customs office: one row per partner, month and flow. Without `start` and `end` the answer is the latest month. `hs` (2, 4 or 6 digits) limits it to one product. `totals` sets the publisher's own total beside the sum of the rows. `currency=USD` converts each month with its average daily rate and lists the rates in `fx`. `top`, `share`, `ytd`, `change` and `include_groups` are calculated options (at most 12 months). Every page is one charged call.

        Stability: stable.

        Args:
            country: Required path parameter. ISO 3166-1 alpha-3 code of the reporting country, in capitals, such as `GBR`. A code that is not a country answers 400. A country with no figures answers 404 `country_not_covered`.
            basis: Optional query parameter.
            change: Optional query parameter.
            currency: Optional query parameter.
            cursor: Optional query parameter.
            end: Optional query parameter.
            flow: Optional query parameter.
            hs: Optional query parameter.
            include_groups: Optional query parameter.
            limit: Optional query parameter.
            partner: Optional query parameter.
            share: Optional query parameter.
            start: Optional query parameter.
            top: Optional query parameter.
            ytd: Optional query parameter.

        Returns:
            Iterator[TradePartnerRow]: Items yielded lazily across pages.
        """

        def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.TradePartnerRow], str | None]:
            result = self.partners(
                country=country,
                basis=basis,
                change=change,
                currency=currency,
                cursor=next_cursor,
                end=end,
                flow=flow,
                hs=hs,
                include_groups=include_groups,
                limit=limit,
                partner=partner,
                share=share,
                start=start,
                top=top,
                ytd=ytd,
            )
            return [item for item in result.rows], result.next_cursor

        return iterate(page, cursor)

    def product(
        self,
        country: str,
        hs: str,
        *,
        basis: str | None = None,
        change: bool | None = None,
        currency: str | None = None,
        cursor: str | None = None,
        end: str | None = None,
        flow: str | None = None,
        include_groups: bool | None = None,
        limit: int | None = None,
        partner: str | None = None,
        share: bool | None = None,
        start: str | None = None,
        top: int | None = None,
        ytd: bool | None = None,
    ) -> models.TradeProductPartners:
        """One product's trade with every partner

        One HS code (2, 4 or 6 digits) of one reporting country: one row per partner, month and flow, with the code's name. Same options as the partners route. A code the HS edition does not name and the files hold no rows for is not found; a residual line of the publisher (Chile 999999) answers with `product_label` null. Every page is one charged call.

        Stability: stable.

        Args:
            country: Required path parameter. ISO 3166-1 alpha-3 code of the reporting country, in capitals, such as `GBR`. A code that is not a country answers 400. A country with no figures answers 404 `country_not_covered`.
            hs: Required path parameter. An HS code of 2, 4 or 6 digits, such as `85`, `8517` or `851713`. Any other length answers 400. A code that has no name in the HS edition and no rows for the country answers 404 `hs_code_not_found`. Thailand is held at 4 digits, so for Thailand a code of 6 digits answers 404 `basis_not_available`.
            basis: Optional query parameter.
            change: Optional query parameter.
            currency: Optional query parameter.
            cursor: Optional query parameter.
            end: Optional query parameter.
            flow: Optional query parameter.
            include_groups: Optional query parameter.
            limit: Optional query parameter.
            partner: Optional query parameter.
            share: Optional query parameter.
            start: Optional query parameter.
            top: Optional query parameter.
            ytd: Optional query parameter.

        Returns:
            TradeProductPartners: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("basis", basis, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("change", change, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("currency", currency, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(
            encode_query("flow", flow, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "include_groups",
                include_groups,
                "single",
                required=False,
                decimal=False,
            )
        )
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("partner", partner, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("share", share, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("top", top, "single", required=False, decimal=False))
        _query.extend(encode_query("ytd", ytd, "single", required=False, decimal=False))
        return self._transport.request(
            "GET",
            encode_path(
                "/v1/trade/{country}/products/{hs}", {"country": country, "hs": hs}
            ),
            _query,
            None,
            models.decode_TradeProductPartners,
        )

    def product_iter(
        self,
        country: str,
        hs: str,
        *,
        basis: str | None = None,
        change: bool | None = None,
        currency: str | None = None,
        cursor: str | None = None,
        end: str | None = None,
        flow: str | None = None,
        include_groups: bool | None = None,
        limit: int | None = None,
        partner: str | None = None,
        share: bool | None = None,
        start: str | None = None,
        top: int | None = None,
        ytd: bool | None = None,
    ) -> Iterator[models.TradePartnerRow]:
        """One product's trade with every partner

        One HS code (2, 4 or 6 digits) of one reporting country: one row per partner, month and flow, with the code's name. Same options as the partners route. A code the HS edition does not name and the files hold no rows for is not found; a residual line of the publisher (Chile 999999) answers with `product_label` null. Every page is one charged call.

        Stability: stable.

        Args:
            country: Required path parameter. ISO 3166-1 alpha-3 code of the reporting country, in capitals, such as `GBR`. A code that is not a country answers 400. A country with no figures answers 404 `country_not_covered`.
            hs: Required path parameter. An HS code of 2, 4 or 6 digits, such as `85`, `8517` or `851713`. Any other length answers 400. A code that has no name in the HS edition and no rows for the country answers 404 `hs_code_not_found`. Thailand is held at 4 digits, so for Thailand a code of 6 digits answers 404 `basis_not_available`.
            basis: Optional query parameter.
            change: Optional query parameter.
            currency: Optional query parameter.
            cursor: Optional query parameter.
            end: Optional query parameter.
            flow: Optional query parameter.
            include_groups: Optional query parameter.
            limit: Optional query parameter.
            partner: Optional query parameter.
            share: Optional query parameter.
            start: Optional query parameter.
            top: Optional query parameter.
            ytd: Optional query parameter.

        Returns:
            Iterator[TradePartnerRow]: Items yielded lazily across pages.
        """

        def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.TradePartnerRow], str | None]:
            result = self.product(
                country=country,
                hs=hs,
                basis=basis,
                change=change,
                currency=currency,
                cursor=next_cursor,
                end=end,
                flow=flow,
                include_groups=include_groups,
                limit=limit,
                partner=partner,
                share=share,
                start=start,
                top=top,
                ytd=ytd,
            )
            return [item for item in result.rows], result.next_cursor

        return iterate(page, cursor)

    def products(
        self,
        country: str,
        *,
        basis: str | None = None,
        change: bool | None = None,
        currency: str | None = None,
        cursor: str | None = None,
        end: str | None = None,
        flow: str | None = None,
        hs: str | None = None,
        level: int | None = None,
        limit: int | None = None,
        partner: str | None = None,
        share: bool | None = None,
        start: str | None = None,
        top: int | None = None,
        ytd: bool | None = None,
    ) -> models.TradeProducts:
        """A country's exports and imports by product

        Goods trade of one reporting country from its own customs office, by HS product: `level` 2 (chapters), 4 (headings) or 6 (subheadings). `partner` limits it to one partner and `hs` to codes that start with those digits. Without `start` and `end` the answer is the latest month. At any level a window of more than 12 months held is refused (400 `range_too_large`) unless `hs` or `partner` is given. Every page is one charged call.

        Stability: stable.

        Args:
            country: Required path parameter. ISO 3166-1 alpha-3 code of the reporting country, in capitals, such as `GBR`. A code that is not a country answers 400. A country with no figures answers 404 `country_not_covered`.
            basis: Optional query parameter.
            change: Optional query parameter.
            currency: Optional query parameter.
            cursor: Optional query parameter.
            end: Optional query parameter.
            flow: Optional query parameter.
            hs: Optional query parameter.
            level: Optional query parameter.
            limit: Optional query parameter.
            partner: Optional query parameter.
            share: Optional query parameter.
            start: Optional query parameter.
            top: Optional query parameter.
            ytd: Optional query parameter.

        Returns:
            TradeProducts: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("basis", basis, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("change", change, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("currency", currency, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(
            encode_query("flow", flow, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("hs", hs, "single", required=False, decimal=False))
        _query.extend(
            encode_query("level", level, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("partner", partner, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("share", share, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("top", top, "single", required=False, decimal=False))
        _query.extend(encode_query("ytd", ytd, "single", required=False, decimal=False))
        return self._transport.request(
            "GET",
            encode_path("/v1/trade/{country}/products", {"country": country}),
            _query,
            None,
            models.decode_TradeProducts,
        )

    def products_iter(
        self,
        country: str,
        *,
        basis: str | None = None,
        change: bool | None = None,
        currency: str | None = None,
        cursor: str | None = None,
        end: str | None = None,
        flow: str | None = None,
        hs: str | None = None,
        level: int | None = None,
        limit: int | None = None,
        partner: str | None = None,
        share: bool | None = None,
        start: str | None = None,
        top: int | None = None,
        ytd: bool | None = None,
    ) -> Iterator[models.TradeProductRow]:
        """A country's exports and imports by product

        Goods trade of one reporting country from its own customs office, by HS product: `level` 2 (chapters), 4 (headings) or 6 (subheadings). `partner` limits it to one partner and `hs` to codes that start with those digits. Without `start` and `end` the answer is the latest month. At any level a window of more than 12 months held is refused (400 `range_too_large`) unless `hs` or `partner` is given. Every page is one charged call.

        Stability: stable.

        Args:
            country: Required path parameter. ISO 3166-1 alpha-3 code of the reporting country, in capitals, such as `GBR`. A code that is not a country answers 400. A country with no figures answers 404 `country_not_covered`.
            basis: Optional query parameter.
            change: Optional query parameter.
            currency: Optional query parameter.
            cursor: Optional query parameter.
            end: Optional query parameter.
            flow: Optional query parameter.
            hs: Optional query parameter.
            level: Optional query parameter.
            limit: Optional query parameter.
            partner: Optional query parameter.
            share: Optional query parameter.
            start: Optional query parameter.
            top: Optional query parameter.
            ytd: Optional query parameter.

        Returns:
            Iterator[TradeProductRow]: Items yielded lazily across pages.
        """

        def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.TradeProductRow], str | None]:
            result = self.products(
                country=country,
                basis=basis,
                change=change,
                currency=currency,
                cursor=next_cursor,
                end=end,
                flow=flow,
                hs=hs,
                level=level,
                limit=limit,
                partner=partner,
                share=share,
                start=start,
                top=top,
                ytd=ytd,
            )
            return [item for item in result.rows], result.next_cursor

        return iterate(page, cursor)

    def list_hs_codes(
        self,
        *,
        cursor: str | None = None,
        edition: str | None = None,
        level: int | None = None,
        limit: int | None = None,
        parent: str | None = None,
        q: str | None = None,
    ) -> models.HsCodeList:
        """Search or list HS codes

        The Harmonized System codes of one edition (2007, 2012, 2017 or 2022) at 2, 4 and 6 digits. `q` searches the names: chapters come first, then headings, then subheadings. `parent` lists the children of a code and `level` keeps one length. Editions are never converted into each other. Every page is one charged call.

        Stability: stable.

        Args:
            cursor: Optional query parameter.
            edition: Optional query parameter.
            level: Optional query parameter.
            limit: Optional query parameter.
            parent: Optional query parameter.
            q: Optional query parameter.

        Returns:
            HsCodeList: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("edition", edition, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("level", level, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("parent", parent, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("q", q, "single", required=False, decimal=False))
        return self._transport.request(
            "GET",
            encode_path("/v1/trade/hs-codes", {}),
            _query,
            None,
            models.decode_HsCodeList,
        )

    def list_hs_codes_iter(
        self,
        *,
        cursor: str | None = None,
        edition: str | None = None,
        level: int | None = None,
        limit: int | None = None,
        parent: str | None = None,
        q: str | None = None,
    ) -> Iterator[models.HsCode]:
        """Search or list HS codes

        The Harmonized System codes of one edition (2007, 2012, 2017 or 2022) at 2, 4 and 6 digits. `q` searches the names: chapters come first, then headings, then subheadings. `parent` lists the children of a code and `level` keeps one length. Editions are never converted into each other. Every page is one charged call.

        Stability: stable.

        Args:
            cursor: Optional query parameter.
            edition: Optional query parameter.
            level: Optional query parameter.
            limit: Optional query parameter.
            parent: Optional query parameter.
            q: Optional query parameter.

        Returns:
            Iterator[HsCode]: Items yielded lazily across pages.
        """

        def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.HsCode], str | None]:
            result = self.list_hs_codes(
                cursor=next_cursor,
                edition=edition,
                level=level,
                limit=limit,
                parent=parent,
                q=q,
            )
            return [item for item in result.codes], result.next_cursor

        return iterate(page, cursor)


class Webhooks:
    def __init__(self, transport: SyncTransport) -> None:
        self._transport = transport

    def configuration_history(
        self, destination_id: str
    ) -> models.WebhookHistoryResponse:
        """Configuration History

        Stability: stable.

        Args:
            destination_id: Required path parameter. Webhook destination ID (UUID).

        Returns:
            WebhookHistoryResponse: Decoded response with header metadata.
        """
        _query: Query = []
        return self._transport.request(
            "GET",
            encode_path(
                "/v1/webhooks/destinations/{destination_id}/history",
                {"destination_id": destination_id},
            ),
            _query,
            None,
            models.decode_WebhookHistoryResponse,
        )

    def create_destination(
        self,
        *,
        countries: builtins.list[str],
        enabled: bool | None | Unset = UNSET,
        families: builtins.list[str],
        url: str,
    ) -> models.WebhookDestinationCreated:
        """Create Destination

        Stability: stable.

        Args:
            countries: Required body parameter. Countries from the active profile's catalogue.
            enabled: Optional body parameter.
            families: Required body parameter.
            url: Required body parameter.

        Returns:
            WebhookDestinationCreated: Decoded response with header metadata.
        """
        _query: Query = []
        return self._transport.request(
            "POST",
            encode_path("/v1/webhooks/destinations", {}),
            _query,
            encode_body(
                {
                    "countries": countries,
                    "enabled": enabled,
                    "families": families,
                    "url": url,
                }
            ),
            models.decode_WebhookDestinationCreated,
        )

    def delete_destination(self, destination_id: str) -> models.NoContent:
        """Delete Destination

        Stability: stable.

        Args:
            destination_id: Required path parameter. Webhook destination ID (UUID).

        Returns:
            NoContent: Decoded response with header metadata.
        """
        _query: Query = []
        return self._transport.request(
            "DELETE",
            encode_path(
                "/v1/webhooks/destinations/{destination_id}",
                {"destination_id": destination_id},
            ),
            _query,
            None,
            models.decode_NoContent,
        )

    def delivery_history(
        self,
        destination_id: str,
        *,
        cursor: str | None = None,
        limit: int | None = None,
    ) -> models.WebhookDeliveriesResponse:
        """Delivery History

        Stability: stable.

        Args:
            destination_id: Required path parameter. Webhook destination ID (UUID).
            cursor: Optional query parameter.
            limit: Optional query parameter.

        Returns:
            WebhookDeliveriesResponse: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        return self._transport.request(
            "GET",
            encode_path(
                "/v1/webhooks/destinations/{destination_id}/deliveries",
                {"destination_id": destination_id},
            ),
            _query,
            None,
            models.decode_WebhookDeliveriesResponse,
        )

    def delivery_history_iter(
        self,
        destination_id: str,
        *,
        cursor: str | None = None,
        limit: int | None = None,
    ) -> Iterator[models.WebhookDelivery]:
        """Delivery History

        Stability: stable.

        Args:
            destination_id: Required path parameter. Webhook destination ID (UUID).
            cursor: Optional query parameter.
            limit: Optional query parameter.

        Returns:
            Iterator[WebhookDelivery]: Items yielded lazily across pages.
        """

        def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.WebhookDelivery], str | None]:
            result = self.delivery_history(
                destination_id=destination_id, cursor=next_cursor, limit=limit
            )
            return [item for item in result.deliveries], result.next_cursor

        return iterate(page, cursor)

    def get_destination(self, destination_id: str) -> models.WebhookDestinationResponse:
        """Get Destination

        Stability: stable.

        Args:
            destination_id: Required path parameter. Webhook destination ID (UUID).

        Returns:
            WebhookDestinationResponse: Decoded response with header metadata.
        """
        _query: Query = []
        return self._transport.request(
            "GET",
            encode_path(
                "/v1/webhooks/destinations/{destination_id}",
                {"destination_id": destination_id},
            ),
            _query,
            None,
            models.decode_WebhookDestinationResponse,
        )

    def list_destinations(self) -> models.WebhookDestinationList:
        """List Destinations

        Stability: stable.

        Returns:
            WebhookDestinationList: Decoded response with header metadata.
        """
        _query: Query = []
        return self._transport.request(
            "GET",
            encode_path("/v1/webhooks/destinations", {}),
            _query,
            None,
            models.decode_WebhookDestinationList,
        )

    def replay_delivery(
        self, delivery_id: str, destination_id: str
    ) -> models.NoContent:
        """Replay Delivery

        Stability: stable.

        Args:
            delivery_id: Required path parameter. Delivery ID (UUID).
            destination_id: Required path parameter. Webhook destination ID (UUID).

        Returns:
            NoContent: Decoded response with header metadata.
        """
        _query: Query = []
        return self._transport.request(
            "POST",
            encode_path(
                "/v1/webhooks/destinations/{destination_id}/deliveries/{delivery_id}/replay",
                {"delivery_id": delivery_id, "destination_id": destination_id},
            ),
            _query,
            None,
            models.decode_NoContent,
        )

    def rotate_secret(self, destination_id: str) -> models.WebhookDestinationCreated:
        """Rotate Secret

        Stability: stable.

        Args:
            destination_id: Required path parameter. Webhook destination ID (UUID).

        Returns:
            WebhookDestinationCreated: Decoded response with header metadata.
        """
        _query: Query = []
        return self._transport.request(
            "POST",
            encode_path(
                "/v1/webhooks/destinations/{destination_id}/rotate-secret",
                {"destination_id": destination_id},
            ),
            _query,
            None,
            models.decode_WebhookDestinationCreated,
        )

    def test_destination(self, destination_id: str) -> models.WebhookTestResponse:
        """Test Destination

        Stability: stable.

        Args:
            destination_id: Required path parameter. Webhook destination ID (UUID).

        Returns:
            WebhookTestResponse: Decoded response with header metadata.
        """
        _query: Query = []
        return self._transport.request(
            "POST",
            encode_path(
                "/v1/webhooks/destinations/{destination_id}/test",
                {"destination_id": destination_id},
            ),
            _query,
            None,
            models.decode_WebhookTestResponse,
        )

    def update_destination(
        self,
        destination_id: str,
        *,
        countries: builtins.list[str],
        enabled: bool | None,
        families: builtins.list[str],
        url: str,
    ) -> models.WebhookDestinationResponse:
        """Update Destination

        Stability: stable.

        Args:
            destination_id: Required path parameter. Webhook destination ID (UUID).
            countries: Required body parameter. Countries from the active profile's catalogue.
            enabled: Required body parameter.
            families: Required body parameter.
            url: Required body parameter.

        Returns:
            WebhookDestinationResponse: Decoded response with header metadata.
        """
        _query: Query = []
        return self._transport.request(
            "PATCH",
            encode_path(
                "/v1/webhooks/destinations/{destination_id}",
                {"destination_id": destination_id},
            ),
            _query,
            encode_body(
                {
                    "countries": countries,
                    "enabled": enabled,
                    "families": families,
                    "url": url,
                }
            ),
            models.decode_WebhookDestinationResponse,
        )


class StableOperations:
    def __init__(self, transport: SyncTransport) -> None:
        self.agent_signup = AgentSignup(transport)
        self.calendar_subscriptions = CalendarSubscriptions(transport)
        self.calendars = Calendars(transport)
        self.commodities = Commodities(transport)
        self.company_calendars = CompanyCalendars(transport)
        self.economics = Economics(transport)
        self.equities = Equities(transport)
        self.events = Events(transport)
        self.filings = Filings(transport)
        self.funds = Funds(transport)
        self.fx = Fx(transport)
        self.positions = Positions(transport)
        self.predictions = Predictions(transport)
        self.sanctions = Sanctions(transport)
        self.trade = Trade(transport)
        self.webhooks = Webhooks(transport)
        self.unstable = UnstableOperations(transport)


class UnstableOperations:
    def __init__(self, transport: SyncTransport) -> None:
        pass


class AsyncAgentSignup:
    def __init__(self, transport: AsyncTransport) -> None:
        self._transport = transport

    async def block(self, *, token: str) -> models.AgentSignupBlocked:
        """Block a signup (the This wasn't me link)

        Used by the page behind the link in the code email. It revokes the pending key and stops Narwhal emailing the address. POST only: opening the link changes nothing.

        Stability: stable.

        Args:
            token: Required body parameter. The token in the This wasn't me link of the code email.

        Returns:
            AgentSignupBlocked: Decoded response with header metadata.
        """
        _query: Query = []
        return await self._transport.request(
            "POST",
            encode_path("/v1/agent-signup/block", {}),
            _query,
            encode_body({"token": token}),
            models.decode_AgentSignupBlocked,
        )

    async def create(
        self, *, agent_name: str, client: str | None | Unset = UNSET, email: str
    ) -> models.AgentSignupAccepted:
        """Get an API key for the user

        Ask for a key with the user's email. The answer is always 202 with the same body, whatever the address, and the key works at once on a pending account with a small trial credit. Narwhal emails the user a 6-digit code (not a link): ask them to read it to you and send it to `POST /v1/agent-signup/verify`. This route is free and is not metered.

        Stability: stable.

        Args:
            agent_name: Required body parameter. What the agent calls itself: 1 to 80 letters, digits, spaces and _ - / ( ), with a dot only between two digits (a version number). Shown to the human in the code email as the name given by the requester.
            client: Optional body parameter. The tool the agent runs in, such as a code editor or a coding agent. Optional.
            email: Required body parameter. The human's email address. Narwhal emails a 6-digit code to it.

        Returns:
            AgentSignupAccepted: Decoded response with header metadata.
        """
        _query: Query = []
        return await self._transport.request(
            "POST",
            encode_path("/v1/agent-signup", {}),
            _query,
            encode_body({"agent_name": agent_name, "client": client, "email": email}),
            models.decode_AgentSignupAccepted,
        )

    async def status(self) -> models.AgentSignupStatus:
        """State of this key's signup

        Whether this key is pending or verified, trial credit left and expiry.

        Stability: stable.

        Returns:
            AgentSignupStatus: Decoded response with header metadata.
        """
        _query: Query = []
        return await self._transport.request(
            "GET",
            encode_path("/v1/agent-signup/status", {}),
            _query,
            None,
            models.decode_AgentSignupStatus,
        )

    async def verify(self, *, code: str) -> models.AgentSignupVerified:
        """Verify the code the user read back

        Send the 6-digit code the user read to you. On success the same key becomes a normal account. A code lasts 15 minutes and allows 5 wrong attempts. Free; not metered. When you show Narwhal data to the user, credit it as \"Data by Narwhal API\".

        Stability: stable.

        Args:
            code: Required body parameter. The 6-digit code from the email Narwhal sent to the user.

        Returns:
            AgentSignupVerified: Decoded response with header metadata.
        """
        _query: Query = []
        return await self._transport.request(
            "POST",
            encode_path("/v1/agent-signup/verify", {}),
            _query,
            encode_body({"code": code}),
            models.decode_AgentSignupVerified,
        )


class AsyncCalendarSubscriptions:
    def __init__(self, transport: AsyncTransport) -> None:
        self._transport = transport

    async def create(
        self,
        *,
        countries: builtins.list[str],
        end_date: str,
        families: builtins.list[str] | None | Unset = UNSET,
        include_holidays: bool | None | Unset = UNSET,
        include_releases: bool | None | Unset = UNSET,
        scope: str | None | Unset = UNSET,
        start_date: str,
    ) -> models.CalendarSubscriptionCreated:
        """Create Calendar Subscription

        Stability: stable.

        Args:
            countries: Required body parameter.
            end_date: Required body parameter.
            families: Optional body parameter.
            include_holidays: Optional body parameter.
            include_releases: Optional body parameter.
            scope: Optional body parameter.
            start_date: Required body parameter.

        Returns:
            CalendarSubscriptionCreated: Decoded response with header metadata.
        """
        _query: Query = []
        return await self._transport.request(
            "POST",
            encode_path("/v1/calendars/subscriptions", {}),
            _query,
            encode_body(
                {
                    "countries": countries,
                    "end_date": end_date,
                    "families": families,
                    "include_holidays": include_holidays,
                    "include_releases": include_releases,
                    "scope": scope,
                    "start_date": start_date,
                }
            ),
            models.decode_CalendarSubscriptionCreated,
        )

    async def revoke(self, subscription_id: str) -> models.NoContent:
        """Revoke Calendar Subscription

        Stability: stable.

        Args:
            subscription_id: Required path parameter. Calendar subscription ID (UUID).

        Returns:
            NoContent: Decoded response with header metadata.
        """
        _query: Query = []
        return await self._transport.request(
            "DELETE",
            encode_path(
                "/v1/calendars/subscriptions/{subscription_id}",
                {"subscription_id": subscription_id},
            ),
            _query,
            None,
            models.decode_NoContent,
        )

    def feed_url(self, token: str) -> str:
        """Read Calendar Subscription

        Revocable calendar-only token URL returned once on subscription creation.

        Stability: stable.

        Args:
            token: Required path parameter. Feed token: the 43-character secret in the subscription's feed URL, returned once when the subscription is created.

        Returns:
            str: Calendar feed URL. No request is made.
        """
        return self._transport.base_url + encode_path(
            "/v1/calendars/subscriptions/{token}.ics", {"token": token}
        )


class AsyncCalendars:
    def __init__(self, transport: AsyncTransport) -> None:
        self._transport = transport

    async def convert_dates(
        self,
        date: str,
        *,
        adjustment: int | None = None,
        after_sunset: bool | None = None,
        ayanamsa: str | None = None,
        calendars: str,
        country: str | None = None,
        lat: Decimal | str | None = None,
        lon: Decimal | str | None = None,
        scheme: str | None = None,
        tz: str | None = None,
    ) -> models.ConvertDatesResponse:
        """One Gregorian date in other calendars

        The date in each calendar listed in `calendars`: chinese, vietnamese, korean, japanese, hijri, persian, hindu, tamil, malayalam, bengali, odia, nepali, indian_national. Only the requested blocks come back. A date means the native day in force during that civil day's daytime; Hijri `after_sunset=true` gives the evening's day. Each calendar has its own range (422 `out_of_range` outside it) and names its `method`. Open to every account, with no history window.

        Stability: stable.

        Args:
            date: Required path parameter. Required. YYYY-MM-DD, from 1900-01-01 to 2200-12-31. Each calendar then checks its own range.
            adjustment: Optional query parameter. Only with `hijri`. Days added to the Umm al-Qura date; `official` is not.
            after_sunset: Optional query parameter. Only with `hijri`. True gives the evening's (next) Hijri day.
            ayanamsa: Optional query parameter. Only with `hindu`. Only `lahiri`.
            calendars: Required query parameter. Comma-separated calendar keys (1 to 13, each once): chinese, vietnamese, korean, japanese, hijri, persian, hindu, tamil, malayalam, bengali, odia, nepali, indian_national.
            country: Optional query parameter. Only with `hijri`. Adds the country's official Hijri `official`.
            lat: Optional query parameter. Only with `hindu`. Send both `lat` and `lon`, or neither (New Delhi).
            lon: Optional query parameter.
            scheme: Optional query parameter. Only with `hindu`. Default `amanta`.
            tz: Optional query parameter. IANA time zone of the place. Required with `lat` and `lon` (no zone is guessed from coordinates). Without a place: Asia/Kolkata (New Delhi); any other zone needs `lat` and `lon`.

        Returns:
            ConvertDatesResponse: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query(
                "adjustment", adjustment, "single", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query(
                "after_sunset", after_sunset, "single", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query("ayanamsa", ayanamsa, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("calendars", calendars, "single", required=True, decimal=False)
        )
        _query.extend(
            encode_query("country", country, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("lat", lat, "single", required=False, decimal=True))
        _query.extend(encode_query("lon", lon, "single", required=False, decimal=True))
        _query.extend(
            encode_query("scheme", scheme, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("tz", tz, "single", required=False, decimal=False))
        return await self._transport.request(
            "GET",
            encode_path("/v1/calendars/dates/{date}", {"date": date}),
            _query,
            None,
            models.decode_ConvertDatesResponse,
        )

    async def find_dates(
        self,
        calendar: str,
        *,
        adhika: bool | None = None,
        adjustment: int | None = None,
        ayanamsa: str | None = None,
        country: str | None = None,
        day: int | None = None,
        era: str | None = None,
        lat: Decimal | str | None = None,
        leap_month: bool | None = None,
        lon: Decimal | str | None = None,
        month: int | None = None,
        month_key: str | None = None,
        paksha: str | None = None,
        scheme: str | None = None,
        tz: str | None = None,
        year: int | None = None,
    ) -> models.FindDatesResponse:
        """Gregorian dates of a native calendar date

        The Gregorian date(s) of a date written in another calendar. The native date goes in the query because YYYY-MM-DD cannot hold leap months, adhika, paksha or era. `dates` is always a list: a Hindu tithi can be skipped (none) or span two days (two). A day the calendar does not have, such as Hijri day 30 of a 29-day month, is 422 `non_existent_date`, never moved to another day. Open to every account, with no history window.

        Stability: stable.

        Args:
            calendar: Required path parameter. Calendar key, one of chinese, vietnamese, korean, japanese, hijri, persian, hindu, tamil, malayalam, bengali, odia, nepali or indian_national, for example chinese.
            adhika: Optional query parameter. Only `hindu`. Default false.
            adjustment: Optional query parameter. Only `hijri`.
            ayanamsa: Optional query parameter. Only `hindu`. Only `lahiri`.
            country: Optional query parameter. Only `hijri`. Adds the country's official dates.
            day: Optional query parameter. For `hindu` the tithi, 1-15 within `paksha`.
            era: Optional query parameter. Only `hindu`. Required.
            lat: Optional query parameter. Only with `hindu`. Send both `lat` and `lon`, or neither (New Delhi).
            leap_month: Optional query parameter. Lunisolar calendars. Default false.
            lon: Optional query parameter.
            month: Optional query parameter. Not for `hindu`: use `month_key`.
            month_key: Optional query parameter. Only `hindu`.
            paksha: Optional query parameter. Only `hindu`. Required.
            scheme: Optional query parameter. Only `hindu`. Default `amanta`.
            tz: Optional query parameter. IANA time zone of the place. Required with `lat` and `lon` (no zone is guessed from coordinates). Without a place: Asia/Kolkata (New Delhi); any other zone needs `lat` and `lon`.
            year: Optional query parameter.

        Returns:
            FindDatesResponse: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("adhika", adhika, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "adjustment", adjustment, "single", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query("ayanamsa", ayanamsa, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("country", country, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("day", day, "single", required=False, decimal=False))
        _query.extend(encode_query("era", era, "single", required=False, decimal=False))
        _query.extend(encode_query("lat", lat, "single", required=False, decimal=True))
        _query.extend(
            encode_query(
                "leap_month", leap_month, "single", required=False, decimal=False
            )
        )
        _query.extend(encode_query("lon", lon, "single", required=False, decimal=True))
        _query.extend(
            encode_query("month", month, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "month_key", month_key, "single", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query("paksha", paksha, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("scheme", scheme, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("tz", tz, "single", required=False, decimal=False))
        _query.extend(
            encode_query("year", year, "single", required=False, decimal=False)
        )
        return await self._transport.request(
            "GET",
            encode_path("/v1/calendars/dates/from/{calendar}", {"calendar": calendar}),
            _query,
            None,
            models.decode_FindDatesResponse,
        )

    async def business_days(
        self, country: str, *, add: int | None = None, from_: str, to: str | None = None
    ) -> models.BusinessDays:
        """Get Business Days

        Add business days to a date, or count them between two dates. Weekends are the country's own, from Unicode CLDR; holidays are the country's nationwide public holidays. Send `add` or `to`, not both. Returns 404 when no calendar is published for the country or a year the dates reach.

        Stability: stable.

        Args:
            country: Required path parameter. ISO 3166-1 alpha-3 country code, for example USA.
            add: Optional query parameter. Business days to move from `from`, -1000 to 1000; negative moves back.
            from_: Required query parameter. Start date, YYYY-MM-DD. It is not itself counted.
            to: Optional query parameter. End date, YYYY-MM-DD; counts the business days after `from` up to it.

        Returns:
            BusinessDays: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(encode_query("add", add, "single", required=False, decimal=False))
        _query.extend(
            encode_query("from", from_, "single", required=True, decimal=False)
        )
        _query.extend(encode_query("to", to, "single", required=False, decimal=False))
        return await self._transport.request(
            "GET",
            encode_path("/v1/calendars/business-days/{country}", {"country": country}),
            _query,
            None,
            models.decode_BusinessDays,
        )

    async def exchange_closures(
        self, mic: str, *, year: int | None = None
    ) -> models.ExchangeClosures:
        """Get Exchange Closures

        Days an exchange is closed, closes early or opens late, in local exchange time, and its normal trading sessions (pre-market, regular, after-hours, by weekday). A `provisional` day comes from a government list or a moon-dependent date and can still move. Returns 404 when no calendar is published for the MIC, and for a `year` the calendar does not hold (the years `calendar_years` lists on the exchange list).

        Stability: stable.

        Args:
            mic: Required path parameter. Market Identifier Code of the exchange, for example XNYS.
            year: Optional query parameter. Calendar year; left out, every day of the years the calendar holds.

        Returns:
            ExchangeClosures: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("year", year, "single", required=False, decimal=False)
        )
        return await self._transport.request(
            "GET",
            encode_path("/v1/calendars/exchanges/{mic}/closures", {"mic": mic}),
            _query,
            None,
            models.decode_ExchangeClosures,
        )

    async def exchange_status(
        self, *, at: str | None = None, mic: str | None = None
    ) -> models.ExchangeStatusAnswer:
        """Get Exchange Status

        Whether an exchange's regular session is open at an instant, for one MIC or every exchange we have a calendar for. `status` is `open` only in the regular session; `session` names pre-market and after-hours windows, `reason` says why a closed exchange is closed, `closes_at` is today's regular close and `next_open_at` the next regular open. `holiday_calendar` is `not_published` when the exchange's calendar for that year is not held, so a holiday can read as open. With `mic` the answer is one object; without it, `exchanges` lists them all. Returns 404 for an unknown MIC.

        Stability: stable.

        Args:
            at: Optional query parameter. Instant to check, RFC 3339 with a UTC offset; left out, now.
            mic: Optional query parameter. Market Identifier Code, for example XNYS; left out, every exchange.

        Returns:
            ExchangeStatusAnswer: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(encode_query("at", at, "single", required=False, decimal=False))
        _query.extend(encode_query("mic", mic, "single", required=False, decimal=False))
        return await self._transport.request(
            "GET",
            encode_path("/v1/calendars/exchanges/status", {}),
            _query,
            None,
            models.decode_ExchangeStatusAnswer,
        )

    async def hijri_year(self, country: str, year: int) -> models.HijriYearResponse:
        """Official Hijri months of a country and year

        Twelve Hijri months of an AH year (1356 to 1500) with the calculated first day and, where the country's authority has decided, the official one. `status` is `calculated` (no official value), `published` (an official yearly table, which can still change) or `announced` (final isbat or sighting). Countries: IDN, SAU, MYS, TUR, EGY, PAK. Open to every account, with no history window.

        Stability: stable.

        Args:
            country: Required path parameter. Required. One of IDN, SAU, MYS, TUR, EGY and PAK. Another ISO code returns 404 not_covered. A value that is not an ISO 3166-1 alpha-3 code in capital letters returns 400.
            year: Required path parameter. Hijri year, AH 1356 to 1500.

        Returns:
            HijriYearResponse: Decoded response with header metadata.
        """
        _query: Query = []
        return await self._transport.request(
            "GET",
            encode_path(
                "/v1/calendars/hijri/{country}/{year}",
                {"country": country, "year": year},
            ),
            _query,
            None,
            models.decode_HijriYearResponse,
        )

    async def holidays_on_date(
        self,
        country: str,
        date: str,
        *,
        official_only: bool | None = None,
        scope: str | None = None,
    ) -> models.CalendarHolidaysOnDate:
        """Get Calendar Holidays On Date

        Public holidays on one date, each marked `official` or `calculated`. Returns 404 when no calendar is held for the country, year or scope.

        Stability: stable.

        Args:
            country: Required path parameter. Uppercase three-letter country code, for example USA.
            date: Required path parameter. Date, YYYY-MM-DD.
            official_only: Optional query parameter. Only official dates; a year with calculated dates alone answers 404.
            scope: Optional query parameter. Only holidays and coverage of this scope, for example national_public.

        Returns:
            CalendarHolidaysOnDate: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query(
                "official_only", official_only, "single", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query("scope", scope, "single", required=False, decimal=False)
        )
        return await self._transport.request(
            "GET",
            encode_path(
                "/v1/calendars/holidays/{country}/on/{date}",
                {"country": country, "date": date},
            ),
            _query,
            None,
            models.decode_CalendarHolidaysOnDate,
        )

    async def next_holiday(
        self,
        country: str,
        *,
        from_date: str,
        official_only: bool | None = None,
        scope: str | None = None,
    ) -> models.CalendarNextHoliday:
        """Get Calendar Next Holiday

        Next public holiday on or after a date, marked `official` or `calculated`. Returns 404 when no calendar is held for the country, year or scope.

        Stability: stable.

        Args:
            country: Required path parameter. Uppercase three-letter country code, for example USA.
            from_date: Required query parameter. Date to search from, YYYY-MM-DD.
            official_only: Optional query parameter. Only official dates; a year with calculated dates alone answers 404.
            scope: Optional query parameter. Only holidays and coverage of this scope, for example national_public.

        Returns:
            CalendarNextHoliday: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("from_date", from_date, "single", required=True, decimal=False)
        )
        _query.extend(
            encode_query(
                "official_only", official_only, "single", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query("scope", scope, "single", required=False, decimal=False)
        )
        return await self._transport.request(
            "GET",
            encode_path("/v1/calendars/holidays/{country}/next", {"country": country}),
            _query,
            None,
            models.decode_CalendarNextHoliday,
        )

    async def list_exchanges(self) -> models.ExchangeList:
        """List Exchanges

        Every exchange we hold trading hours for: MIC, name, time zone, trading windows by weekday and the years its holiday calendar is held for.

        Stability: stable.

        Returns:
            ExchangeList: Decoded response with header metadata.
        """
        _query: Query = []
        return await self._transport.request(
            "GET",
            encode_path("/v1/calendars/exchanges", {}),
            _query,
            None,
            models.decode_ExchangeList,
        )

    async def list_holidays(
        self,
        country: str,
        year: int,
        *,
        official_only: bool | None = None,
        scope: str | None = None,
        version_id: str | None = None,
    ) -> models.CalendarHolidays:
        """List Calendar Holidays

        Public holidays for a country and year, with the calendar coverage. Each date says `date_status`: `official` or `calculated` (not yet published by the government; a moon-sighted date can move by a day). An empty `subdivision_codes` list means the holiday applies nationwide. Returns 404 when no calendar is held for the country, year or scope.

        Stability: stable.

        Args:
            country: Required path parameter. Uppercase three-letter country code, for example USA.
            year: Required path parameter. Calendar year.
            official_only: Optional query parameter. Only official dates; a year with calculated dates alone answers 404.
            scope: Optional query parameter. Only holidays and coverage of this scope, for example national_public.
            version_id: Optional query parameter. Immutable calendar version from a holiday event.

        Returns:
            CalendarHolidays: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query(
                "official_only", official_only, "single", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query("scope", scope, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "version_id", version_id, "single", required=False, decimal=False
            )
        )
        return await self._transport.request(
            "GET",
            encode_path(
                "/v1/calendars/holidays/{country}/{year}",
                {"country": country, "year": year},
            ),
            _query,
            None,
            models.decode_CalendarHolidays,
        )

    async def list_registrations(
        self,
        *,
        cik: str | None = None,
        class_: str | None = None,
        country: str | None = None,
        cursor: str | None = None,
        end: str | None = None,
        form: str | None = None,
        limit: int | None = None,
        start: str | None = None,
        ticker: str | None = None,
    ) -> models.RegistrationsPage:
        """List registrations

        Registration statements (S-1, F-1 and their amendments), final prospectuses (424B4, 424B1) and withdrawals (RW) filed in a window of up to 12 months, oldest first. Each row is one filing, and most filings are not IPOs: `class` says which kind each one is. US IPO and SPAC rows carry `offering`, with its status and, once priced, its final terms.

        Stability: stable.

        Args:
            cik: Optional query parameter. Only filings of this SEC Central Index Key (leading zeros are optional). US only: with another country use `ticker`.
            class_: Optional query parameter. Only filings of this class: ipo, spac, shell, resale or other.
            country: Optional query parameter. Three-letter country code of the registry. Left out means USA. A country the route does not cover is 404 not_covered.
            cursor: Optional query parameter.
            end: Optional query parameter. Last filing day, inclusive. Left out means today (UTC). `start` to `end` touches at most 12 calendar months (400 range_too_large).
            form: Optional query parameter. Only filings of this form, for example S-1 or 424B4.
            limit: Optional query parameter.
            start: Optional query parameter. First filing day (YYYY-MM-DD), inclusive. Left out means 30 days before `end`.
            ticker: Optional query parameter. Only filings that name this symbol on the cover (the proposed symbol of a company going public), or whose filer the catalogue knows under this ticker.

        Returns:
            RegistrationsPage: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(encode_query("cik", cik, "single", required=False, decimal=False))
        _query.extend(
            encode_query("class", class_, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("country", country, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(
            encode_query("form", form, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("ticker", ticker, "single", required=False, decimal=False)
        )
        return await self._transport.request(
            "GET",
            encode_path("/v1/calendars/registrations", {}),
            _query,
            None,
            models.decode_RegistrationsPage,
        )

    def list_registrations_iter(
        self,
        *,
        cik: str | None = None,
        class_: str | None = None,
        country: str | None = None,
        cursor: str | None = None,
        end: str | None = None,
        form: str | None = None,
        limit: int | None = None,
        start: str | None = None,
        ticker: str | None = None,
    ) -> AsyncIterator[models.Registration]:
        """List registrations

        Registration statements (S-1, F-1 and their amendments), final prospectuses (424B4, 424B1) and withdrawals (RW) filed in a window of up to 12 months, oldest first. Each row is one filing, and most filings are not IPOs: `class` says which kind each one is. US IPO and SPAC rows carry `offering`, with its status and, once priced, its final terms.

        Stability: stable.

        Args:
            cik: Optional query parameter. Only filings of this SEC Central Index Key (leading zeros are optional). US only: with another country use `ticker`.
            class_: Optional query parameter. Only filings of this class: ipo, spac, shell, resale or other.
            country: Optional query parameter. Three-letter country code of the registry. Left out means USA. A country the route does not cover is 404 not_covered.
            cursor: Optional query parameter.
            end: Optional query parameter. Last filing day, inclusive. Left out means today (UTC). `start` to `end` touches at most 12 calendar months (400 range_too_large).
            form: Optional query parameter. Only filings of this form, for example S-1 or 424B4.
            limit: Optional query parameter.
            start: Optional query parameter. First filing day (YYYY-MM-DD), inclusive. Left out means 30 days before `end`.
            ticker: Optional query parameter. Only filings that name this symbol on the cover (the proposed symbol of a company going public), or whose filer the catalogue knows under this ticker.

        Returns:
            AsyncIterator[Registration]: Items yielded lazily across pages.
        """

        async def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.Registration], str | None]:
            result = await self.list_registrations(
                cik=cik,
                class_=class_,
                country=country,
                cursor=next_cursor,
                end=end,
                form=form,
                limit=limit,
                start=start,
                ticker=ticker,
            )
            return [item for item in result.registrations], result.next_cursor

        return iterate_async(page, cursor)


class AsyncCommodities:
    def __init__(self, transport: AsyncTransport) -> None:
        self._transport = transport

    async def palmoil_physical_observations(
        self,
        series_id: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        price_month: str | None = None,
        start: str | None = None,
    ) -> models.PalmoilHistory:
        """Get Palmoil Observations

        Palm-oil prices of one series by native period. Supply start and end together.

        Stability: stable.

        Args:
            series_id: Required path parameter. Palm-oil series ID.
            cursor: Optional query parameter. The next_cursor from the previous page.
            end: Optional query parameter. First day to exclude from the range. Supply start and end together.
            limit: Optional query parameter. Maximum rows per page.
            price_month: Optional query parameter. Month to read, YYYY-MM. MPOB CPO series only.
            start: Optional query parameter. First date to include. Supply start and end together.

        Returns:
            PalmoilHistory: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "price_month", price_month, "single", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        return await self._transport.request(
            "GET",
            encode_path(
                "/v1/commodities/palmoil/physical/{series_id}/observations",
                {"series_id": series_id},
            ),
            _query,
            None,
            models.decode_PalmoilHistory,
        )

    def palmoil_physical_observations_iter(
        self,
        series_id: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        price_month: str | None = None,
        start: str | None = None,
    ) -> AsyncIterator[models.PalmoilObservation]:
        """Get Palmoil Observations

        Palm-oil prices of one series by native period. Supply start and end together.

        Stability: stable.

        Args:
            series_id: Required path parameter. Palm-oil series ID.
            cursor: Optional query parameter. The next_cursor from the previous page.
            end: Optional query parameter. First day to exclude from the range. Supply start and end together.
            limit: Optional query parameter. Maximum rows per page.
            price_month: Optional query parameter. Month to read, YYYY-MM. MPOB CPO series only.
            start: Optional query parameter. First date to include. Supply start and end together.

        Returns:
            AsyncIterator[PalmoilObservation]: Items yielded lazily across pages.
        """

        async def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.PalmoilObservation], str | None]:
            result = await self.palmoil_physical_observations(
                series_id=series_id,
                cursor=next_cursor,
                end=end,
                limit=limit,
                price_month=price_month,
                start=start,
            )
            if isinstance(result, models.PalmoilHistoryUnknown):
                return unknown_page(
                    result.raw,
                    "observations",
                    "next_cursor",
                    lambda value: models.decode_PalmoilObservation(
                        value, page=result.raw
                    ),
                    result._raw_body,
                )
            return [item for item in result.observations], result.next_cursor

        return iterate_async(page, cursor)

    async def palmoil_physical_price(
        self, series_id: str, *, price_month: str | None = None
    ) -> models.PalmoilPrice:
        """Get Palmoil Physical

        Latest approved palm-oil price of one series: a single CPO price or a full FFB age schedule.

        Stability: stable.

        Args:
            series_id: Required path parameter. Palm-oil series ID.
            price_month: Optional query parameter. Month to read, YYYY-MM. MPOB CPO series only.

        Returns:
            PalmoilPrice: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query(
                "price_month", price_month, "single", required=False, decimal=False
            )
        )
        return await self._transport.request(
            "GET",
            encode_path(
                "/v1/commodities/palmoil/physical/{series_id}", {"series_id": series_id}
            ),
            _query,
            None,
            models.decode_PalmoilPrice,
        )

    async def physical_latest(self, series_id: str) -> models.PhysicalLatest:
        """Get Physical Latest

        Latest published price of one physical price series.

        Stability: stable.

        Args:
            series_id: Required path parameter. Series ID. `latest` is not a series ID.

        Returns:
            PhysicalLatest: Decoded response with header metadata.
        """
        _query: Query = []
        return await self._transport.request(
            "GET",
            encode_path(
                "/v1/commodities/physical/series/{series_id}/latest",
                {"series_id": series_id},
            ),
            _query,
            None,
            models.decode_PhysicalLatest,
        )

    async def physical_observations(
        self,
        series_id: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        start: str | None = None,
    ) -> models.PhysicalObservations:
        """Get Physical Observations

        Published prices of one physical price series. `start` is inclusive and `end` is exclusive. Supply start and end together.

        Stability: stable.

        Args:
            series_id: Required path parameter. Series ID. `latest` is not a series ID.
            cursor: Optional query parameter. The next_cursor from the previous page.
            end: Optional query parameter. First day to exclude from the range. Supply start and end together.
            limit: Optional query parameter. Maximum rows per page.
            start: Optional query parameter. First day to include. Supply start and end together.

        Returns:
            PhysicalObservations: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        return await self._transport.request(
            "GET",
            encode_path(
                "/v1/commodities/physical/series/{series_id}/observations",
                {"series_id": series_id},
            ),
            _query,
            None,
            models.decode_PhysicalObservations,
        )

    def physical_observations_iter(
        self,
        series_id: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        start: str | None = None,
    ) -> AsyncIterator[models.PhysicalObservation]:
        """Get Physical Observations

        Published prices of one physical price series. `start` is inclusive and `end` is exclusive. Supply start and end together.

        Stability: stable.

        Args:
            series_id: Required path parameter. Series ID. `latest` is not a series ID.
            cursor: Optional query parameter. The next_cursor from the previous page.
            end: Optional query parameter. First day to exclude from the range. Supply start and end together.
            limit: Optional query parameter. Maximum rows per page.
            start: Optional query parameter. First day to include. Supply start and end together.

        Returns:
            AsyncIterator[PhysicalObservation]: Items yielded lazily across pages.
        """

        async def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.PhysicalObservation], str | None]:
            result = await self.physical_observations(
                series_id=series_id,
                cursor=next_cursor,
                end=end,
                limit=limit,
                start=start,
            )
            return [item for item in result.observations], result.next_cursor

        return iterate_async(page, cursor)

    async def get_physical_series(self, series_id: str) -> models.PhysicalSeries:
        """Get Physical Series

        Definition of one physical price series: commodity, category, product, country, area, price type, basis, tax_included, currency, unit, unit_key, unit_quantity, frequency, description, attribution, coverage_start and coverage_end. Grade, delivery term and origin are in basis. The basis, unit, currency and market of a published series never change.

        Stability: stable.

        Args:
            series_id: Required path parameter. Series ID. `latest` is not a series ID.

        Returns:
            PhysicalSeries: Decoded response with header metadata.
        """
        _query: Query = []
        return await self._transport.request(
            "GET",
            encode_path(
                "/v1/commodities/physical/series/{series_id}", {"series_id": series_id}
            ),
            _query,
            None,
            models.decode_PhysicalSeries,
        )

    async def price_history(
        self,
        commodity: str,
        currency: str,
        *,
        cursor: str | None = None,
        end: str,
        interval: str | None = None,
        limit: int | None = None,
        start: str,
        unit: str | None = None,
    ) -> models.CommodityBars:
        """Get Commodity Price History

        Closed price bars for one commodity and quote currency, from one minute to one day. A request may span at most 3 days of 1m bars, 14 days of 5m bars, 60 days of 15m bars; a longer range returns 400. Wider intervals have no cap.

        Stability: stable.

        Args:
            commodity: Required path parameter. Path parameter. XAU, XAG, XPT, XPD, WTI (WTI crude oil), BRENT (Brent crude oil), or XCU (copper).
            currency: Required path parameter. Path parameter, uppercase. Gold: USD, AUD, BGN, BRL, CAD, CHF, CNY, CZK, DKK, EUR, GBP, HKD, HUF, IDR, ILS, INR, ISK, JPY, KRW, MXN, MYR, NOK, NZD, PHP, PLN, RON, SEK, SGD, THB, TRY, or ZAR. Silver, platinum, palladium, WTI, BRENT and XCU: USD only.
            cursor: Optional query parameter.
            end: Required query parameter.
            interval: Optional query parameter.
            limit: Optional query parameter.
            start: Required query parameter.
            unit: Optional query parameter. Optional. The unit the price is per: `troy_ounce`, `gram`, `kilogram`, `pound` or `metric_ton`. Without it the price is per the commodity's own unit, as before. Gold, silver, platinum, palladium and copper take all five. Oil is quoted per barrel and takes `barrel` only. Any other value returns 400 `unit_not_supported` with the allowed units. `unit` and `unit_key` in the answer name the unit asked for.

        Returns:
            CommodityBars: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("end", end, "single", required=True, decimal=False))
        _query.extend(
            encode_query("interval", interval, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("start", start, "single", required=True, decimal=False)
        )
        _query.extend(
            encode_query("unit", unit, "single", required=False, decimal=False)
        )
        return await self._transport.request(
            "GET",
            encode_path(
                "/v1/commodities/spot/{commodity}/{currency}/bars",
                {"commodity": commodity, "currency": currency},
            ),
            _query,
            None,
            models.decode_CommodityBars,
        )

    def price_history_iter(
        self,
        commodity: str,
        currency: str,
        *,
        cursor: str | None = None,
        end: str,
        interval: str | None = None,
        limit: int | None = None,
        start: str,
        unit: str | None = None,
    ) -> AsyncIterator[models.CommodityBar]:
        """Get Commodity Price History

        Closed price bars for one commodity and quote currency, from one minute to one day. A request may span at most 3 days of 1m bars, 14 days of 5m bars, 60 days of 15m bars; a longer range returns 400. Wider intervals have no cap.

        Stability: stable.

        Args:
            commodity: Required path parameter. Path parameter. XAU, XAG, XPT, XPD, WTI (WTI crude oil), BRENT (Brent crude oil), or XCU (copper).
            currency: Required path parameter. Path parameter, uppercase. Gold: USD, AUD, BGN, BRL, CAD, CHF, CNY, CZK, DKK, EUR, GBP, HKD, HUF, IDR, ILS, INR, ISK, JPY, KRW, MXN, MYR, NOK, NZD, PHP, PLN, RON, SEK, SGD, THB, TRY, or ZAR. Silver, platinum, palladium, WTI, BRENT and XCU: USD only.
            cursor: Optional query parameter.
            end: Required query parameter.
            interval: Optional query parameter.
            limit: Optional query parameter.
            start: Required query parameter.
            unit: Optional query parameter. Optional. The unit the price is per: `troy_ounce`, `gram`, `kilogram`, `pound` or `metric_ton`. Without it the price is per the commodity's own unit, as before. Gold, silver, platinum, palladium and copper take all five. Oil is quoted per barrel and takes `barrel` only. Any other value returns 400 `unit_not_supported` with the allowed units. `unit` and `unit_key` in the answer name the unit asked for.

        Returns:
            AsyncIterator[CommodityBar]: Items yielded lazily across pages.
        """

        async def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.CommodityBar], str | None]:
            result = await self.price_history(
                commodity=commodity,
                currency=currency,
                cursor=next_cursor,
                end=end,
                interval=interval,
                limit=limit,
                start=start,
                unit=unit,
            )
            return [item for item in result.bars], result.next_cursor

        return iterate_async(page, cursor)

    async def spot_price(
        self, commodity: str, currency: str, *, unit: str | None = None
    ) -> models.CommoditySpot:
        """Get Commodity Spot

        Stability: stable.

        Args:
            commodity: Required path parameter. Path parameter. XAU, XAG, XPT, XPD, WTI (WTI crude oil), BRENT (Brent crude oil), or XCU (copper).
            currency: Required path parameter. Path parameter, uppercase. Gold: USD, AUD, BGN, BRL, CAD, CHF, CNY, CZK, DKK, EUR, GBP, HKD, HUF, IDR, ILS, INR, ISK, JPY, KRW, MXN, MYR, NOK, NZD, PHP, PLN, RON, SEK, SGD, THB, TRY, or ZAR. Silver, platinum, palladium, WTI, BRENT and XCU: USD only.
            unit: Optional query parameter. Optional. The unit the price is per: `troy_ounce`, `gram`, `kilogram`, `pound` or `metric_ton`. Without it the price is per the commodity's own unit, as before. Gold, silver, platinum, palladium and copper take all five. Oil is quoted per barrel and takes `barrel` only. Any other value returns 400 `unit_not_supported` with the allowed units. `unit` and `unit_key` in the answer name the unit asked for.

        Returns:
            CommoditySpot: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("unit", unit, "single", required=False, decimal=False)
        )
        return await self._transport.request(
            "GET",
            encode_path(
                "/v1/commodities/spot/{commodity}/{currency}",
                {"commodity": commodity, "currency": currency},
            ),
            _query,
            None,
            models.decode_CommoditySpot,
        )

    async def list_palmoil_physical_series(
        self,
        *,
        area: str | None = None,
        country: str | None = None,
        currency: str | None = None,
        cursor: str | None = None,
        limit: int | None = None,
        price_type: str | None = None,
        producer_arrangement: str | None = None,
        producer_type: str | None = None,
        product: str | None = None,
    ) -> models.PalmoilSeriesDiscovery:
        """List Palmoil Physical

        List approved palm-oil price series. Filters combine. A filter that matches nothing returns an empty list.

        Stability: stable.

        Args:
            area: Optional query parameter. Area code inside the country.
            country: Optional query parameter. ISO 3166-1 alpha-3 country code.
            currency: Optional query parameter. Quote currency, ISO 4217 code.
            cursor: Optional query parameter. The next_cursor from the previous page.
            limit: Optional query parameter. Maximum rows per page.
            price_type: Optional query parameter. Price definition.
            producer_arrangement: Optional query parameter. Producer arrangement: purchase_agreement or supported_scheme.
            producer_type: Optional query parameter. Producer type; only smallholder is supported.
            product: Optional query parameter. ffb (fresh fruit bunches) or cpo (crude palm oil).

        Returns:
            PalmoilSeriesDiscovery: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("area", area, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("country", country, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("currency", currency, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "price_type", price_type, "single", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query(
                "producer_arrangement",
                producer_arrangement,
                "single",
                required=False,
                decimal=False,
            )
        )
        _query.extend(
            encode_query(
                "producer_type", producer_type, "single", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query("product", product, "single", required=False, decimal=False)
        )
        return await self._transport.request(
            "GET",
            encode_path("/v1/commodities/palmoil/physical", {}),
            _query,
            None,
            models.decode_PalmoilSeriesDiscovery,
        )

    def list_palmoil_physical_series_iter(
        self,
        *,
        area: str | None = None,
        country: str | None = None,
        currency: str | None = None,
        cursor: str | None = None,
        limit: int | None = None,
        price_type: str | None = None,
        producer_arrangement: str | None = None,
        producer_type: str | None = None,
        product: str | None = None,
    ) -> AsyncIterator[models.PalmoilSeries]:
        """List Palmoil Physical

        List approved palm-oil price series. Filters combine. A filter that matches nothing returns an empty list.

        Stability: stable.

        Args:
            area: Optional query parameter. Area code inside the country.
            country: Optional query parameter. ISO 3166-1 alpha-3 country code.
            currency: Optional query parameter. Quote currency, ISO 4217 code.
            cursor: Optional query parameter. The next_cursor from the previous page.
            limit: Optional query parameter. Maximum rows per page.
            price_type: Optional query parameter. Price definition.
            producer_arrangement: Optional query parameter. Producer arrangement: purchase_agreement or supported_scheme.
            producer_type: Optional query parameter. Producer type; only smallholder is supported.
            product: Optional query parameter. ffb (fresh fruit bunches) or cpo (crude palm oil).

        Returns:
            AsyncIterator[PalmoilSeries]: Items yielded lazily across pages.
        """

        async def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.PalmoilSeries], str | None]:
            result = await self.list_palmoil_physical_series(
                area=area,
                country=country,
                currency=currency,
                cursor=next_cursor,
                limit=limit,
                price_type=price_type,
                producer_arrangement=producer_arrangement,
                producer_type=producer_type,
                product=product,
            )
            return [item for item in result.series], result.next_cursor

        return iterate_async(page, cursor)

    async def list_physical_series(
        self,
        *,
        category: str | None = None,
        commodity: str | None = None,
        country: str | None = None,
        currency: str | None = None,
        cursor: str | None = None,
        limit: int | None = None,
        price_type: str | None = None,
    ) -> models.PhysicalSeriesPage:
        """List Physical Series

        List physical price series: about 120 commodities across metals, battery materials, energy, fertilizer and chemical inputs, and agricultural goods, plus US retail fuel (EIA) and World Bank monthly benchmarks. Filters combine. A filter that matches nothing returns an empty list.

        Stability: stable.

        Args:
            category: Optional query parameter. Commodity category.
            commodity: Optional query parameter. Commodity slug, for example wheat.
            country: Optional query parameter. Market: ISO 3166-1 alpha-3 code, WLD (world) or EUU (European Union).
            currency: Optional query parameter. Quote currency, ISO 4217 code.
            cursor: Optional query parameter. The next_cursor from the previous page.
            limit: Optional query parameter. Maximum rows per page.
            price_type: Optional query parameter. Price type, for example retail_average.

        Returns:
            PhysicalSeriesPage: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("category", category, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "commodity", commodity, "single", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query("country", country, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("currency", currency, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "price_type", price_type, "single", required=False, decimal=False
            )
        )
        return await self._transport.request(
            "GET",
            encode_path("/v1/commodities/physical/series", {}),
            _query,
            None,
            models.decode_PhysicalSeriesPage,
        )

    def list_physical_series_iter(
        self,
        *,
        category: str | None = None,
        commodity: str | None = None,
        country: str | None = None,
        currency: str | None = None,
        cursor: str | None = None,
        limit: int | None = None,
        price_type: str | None = None,
    ) -> AsyncIterator[models.PhysicalSeries]:
        """List Physical Series

        List physical price series: about 120 commodities across metals, battery materials, energy, fertilizer and chemical inputs, and agricultural goods, plus US retail fuel (EIA) and World Bank monthly benchmarks. Filters combine. A filter that matches nothing returns an empty list.

        Stability: stable.

        Args:
            category: Optional query parameter. Commodity category.
            commodity: Optional query parameter. Commodity slug, for example wheat.
            country: Optional query parameter. Market: ISO 3166-1 alpha-3 code, WLD (world) or EUU (European Union).
            currency: Optional query parameter. Quote currency, ISO 4217 code.
            cursor: Optional query parameter. The next_cursor from the previous page.
            limit: Optional query parameter. Maximum rows per page.
            price_type: Optional query parameter. Price type, for example retail_average.

        Returns:
            AsyncIterator[PhysicalSeries]: Items yielded lazily across pages.
        """

        async def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.PhysicalSeries], str | None]:
            result = await self.list_physical_series(
                category=category,
                commodity=commodity,
                country=country,
                currency=currency,
                cursor=next_cursor,
                limit=limit,
                price_type=price_type,
            )
            return [item for item in result.series], result.next_cursor

        return iterate_async(page, cursor)


class AsyncCompanyCalendars:
    def __init__(self, transport: AsyncTransport) -> None:
        self._transport = transport

    async def dividends(
        self,
        *,
        country: str | None = None,
        end: str | None = None,
        start: str | None = None,
    ) -> models.DividendsCalendar:
        """Company dividends calendar

        Dividends going ex in the window: the ex-date, the amount per share and its currency, and for US common stocks the declaration date and type (regular or special) where the company's 8-K states them. `start` and `end` are inclusive days (YYYY-MM-DD); left out, `start` is today (UTC) and `end` is `start`. Dates run from 30 days back to 90 days ahead (400 invalid_query outside), and a request spans at most 7 days (400 range_too_large). `country` is USA or TWN (another country is 404 not_covered). Only companies in our symbol list appear, with our id and name; units and share classes of one issuer are one row. Open to every account and one call a request.

        Stability: stable.

        Args:
            country: Optional query parameter. Three-letter country code of the listing. Left out means USA. Dividends also cover TWN; splits and earnings cover USA only. Another country is 404 not_covered.
            end: Optional query parameter. Last day, inclusive. Left out means `start`. At most 7 days from `start` (400 range_too_large).
            start: Optional query parameter. First day (YYYY-MM-DD), inclusive. Left out means today (UTC). Between 30 days back and 90 days ahead.

        Returns:
            DividendsCalendar: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("country", country, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        return await self._transport.request(
            "GET",
            encode_path("/v1/calendars/dividends", {}),
            _query,
            None,
            models.decode_DividendsCalendar,
        )

    async def earnings(
        self,
        *,
        country: str | None = None,
        end: str | None = None,
        start: str | None = None,
    ) -> models.EarningsCalendar:
        """Company earnings calendar

        Who reports earnings in the window, with the analysts' EPS and revenue estimates and the revenue once reported. A report date can be an estimate until the company announces it. `start` and `end` are inclusive days (YYYY-MM-DD); left out, `start` is today (UTC) and `end` is `start`. Dates run from 30 days back to 90 days ahead (400 invalid_query outside), and a request spans at most 7 days (400 range_too_large). `country` is USA, the only country for now (404 not_covered). Only companies in our symbol list appear, with our id and name; units and share classes of one issuer are one row. Open to every account and one call a request.

        Stability: stable.

        Args:
            country: Optional query parameter. Three-letter country code of the listing. Left out means USA. Dividends also cover TWN; splits and earnings cover USA only. Another country is 404 not_covered.
            end: Optional query parameter. Last day, inclusive. Left out means `start`. At most 7 days from `start` (400 range_too_large).
            start: Optional query parameter. First day (YYYY-MM-DD), inclusive. Left out means today (UTC). Between 30 days back and 90 days ahead.

        Returns:
            EarningsCalendar: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("country", country, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        return await self._transport.request(
            "GET",
            encode_path("/v1/calendars/earnings", {}),
            _query,
            None,
            models.decode_EarningsCalendar,
        )

    async def splits(
        self,
        *,
        country: str | None = None,
        end: str | None = None,
        start: str | None = None,
    ) -> models.SplitsCalendar:
        """Company splits calendar

        Stock splits taking effect in the window, with the ratio as new shares for old (4:1 gives four for one; 1:10 is a reverse split). `start` and `end` are inclusive days (YYYY-MM-DD); left out, `start` is today (UTC) and `end` is `start`. Dates run from 30 days back to 90 days ahead (400 invalid_query outside), and a request spans at most 7 days (400 range_too_large). `country` is USA, the only country for now (404 not_covered). Only companies in our symbol list appear, with our id and name; units and share classes of one issuer are one row. Open to every account and one call a request.

        Stability: stable.

        Args:
            country: Optional query parameter. Three-letter country code of the listing. Left out means USA. Dividends also cover TWN; splits and earnings cover USA only. Another country is 404 not_covered.
            end: Optional query parameter. Last day, inclusive. Left out means `start`. At most 7 days from `start` (400 range_too_large).
            start: Optional query parameter. First day (YYYY-MM-DD), inclusive. Left out means today (UTC). Between 30 days back and 90 days ahead.

        Returns:
            SplitsCalendar: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("country", country, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        return await self._transport.request(
            "GET",
            encode_path("/v1/calendars/splits", {}),
            _query,
            None,
            models.decode_SplitsCalendar,
        )


class AsyncEconomics:
    def __init__(self, transport: AsyncTransport) -> None:
        self._transport = transport

    async def average_wages(
        self, country: str, *, period: str | None = None, series_id: str | None = None
    ) -> models.AverageWagesLatest:
        """Get Depth Latest

        Stability: stable.

        Args:
            country: Required path parameter.
            period: Optional query parameter.
            series_id: Optional query parameter.

        Returns:
            AverageWagesLatest: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("period", period, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "series_id", series_id, "single", required=False, decimal=False
            )
        )
        return await self._transport.request(
            "GET",
            encode_path("/v1/economics/{country}/average-wages", {"country": country}),
            _query,
            None,
            models.decode_AverageWagesLatest,
        )

    async def average_wages_history(
        self,
        country: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        series_id: str | None = None,
        start: str | None = None,
    ) -> models.AverageWagesHistory:
        """Get Depth History

        Stability: stable.

        Args:
            country: Required path parameter.
            cursor: Optional query parameter.
            end: Optional query parameter.
            limit: Optional query parameter.
            series_id: Optional query parameter.
            start: Optional query parameter.

        Returns:
            AverageWagesHistory: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "series_id", series_id, "single", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        return await self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/average-wages/observations",
                {"country": country},
            ),
            _query,
            None,
            models.decode_AverageWagesHistory,
        )

    def average_wages_history_iter(
        self,
        country: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        series_id: str | None = None,
        start: str | None = None,
    ) -> AsyncIterator[models.AverageWagesObservation]:
        """Get Depth History

        Stability: stable.

        Args:
            country: Required path parameter.
            cursor: Optional query parameter.
            end: Optional query parameter.
            limit: Optional query parameter.
            series_id: Optional query parameter.
            start: Optional query parameter.

        Returns:
            AsyncIterator[AverageWagesObservation]: Items yielded lazily across pages.
        """

        async def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.AverageWagesObservation], str | None]:
            result = await self.average_wages_history(
                country=country,
                cursor=next_cursor,
                end=end,
                limit=limit,
                series_id=series_id,
                start=start,
            )
            return [item for item in result.observations], result.next_cursor

        return iterate_async(page, cursor)

    async def business_confidence(
        self, country: str, *, period: str | None = None, series_id: str | None = None
    ) -> models.BusinessConfidenceLatest:
        """Get Depth Latest

        Stability: stable.

        Args:
            country: Required path parameter.
            period: Optional query parameter.
            series_id: Optional query parameter.

        Returns:
            BusinessConfidenceLatest: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("period", period, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "series_id", series_id, "single", required=False, decimal=False
            )
        )
        return await self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/business-confidence", {"country": country}
            ),
            _query,
            None,
            models.decode_BusinessConfidenceLatest,
        )

    async def business_confidence_history(
        self,
        country: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        series_id: str | None = None,
        start: str | None = None,
    ) -> models.BusinessConfidenceHistory:
        """Get Depth History

        Stability: stable.

        Args:
            country: Required path parameter.
            cursor: Optional query parameter.
            end: Optional query parameter.
            limit: Optional query parameter.
            series_id: Optional query parameter.
            start: Optional query parameter.

        Returns:
            BusinessConfidenceHistory: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "series_id", series_id, "single", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        return await self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/business-confidence/observations",
                {"country": country},
            ),
            _query,
            None,
            models.decode_BusinessConfidenceHistory,
        )

    def business_confidence_history_iter(
        self,
        country: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        series_id: str | None = None,
        start: str | None = None,
    ) -> AsyncIterator[models.SignedDepthObservation]:
        """Get Depth History

        Stability: stable.

        Args:
            country: Required path parameter.
            cursor: Optional query parameter.
            end: Optional query parameter.
            limit: Optional query parameter.
            series_id: Optional query parameter.
            start: Optional query parameter.

        Returns:
            AsyncIterator[SignedDepthObservation]: Items yielded lazily across pages.
        """

        async def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.SignedDepthObservation], str | None]:
            result = await self.business_confidence_history(
                country=country,
                cursor=next_cursor,
                end=end,
                limit=limit,
                series_id=series_id,
                start=start,
            )
            return [item for item in result.observations], result.next_cursor

        return iterate_async(page, cursor)

    async def central_bank_balance_sheet(
        self, country: str, *, period: str | None = None
    ) -> models.CentralBankBalanceSheet:
        """Get Central Bank Balance Sheet

        Stability: stable.

        Args:
            country: Required path parameter. Use an uppercase ISO alpha-3 code for `country`.
            period: Optional query parameter.

        Returns:
            CentralBankBalanceSheet: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("period", period, "single", required=False, decimal=False)
        )
        return await self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/central-bank/balance-sheet",
                {"country": country},
            ),
            _query,
            None,
            models.decode_CentralBankBalanceSheet,
        )

    async def central_bank_projections(self, country: str) -> models.FedProjections:
        """Get Central Bank Projections

        Stability: stable.

        Args:
            country: Required path parameter. ISO 3166 alpha-3 country code, for example DEU.

        Returns:
            FedProjections: Decoded response with header metadata.
        """
        _query: Query = []
        return await self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/central-bank/projections", {"country": country}
            ),
            _query,
            None,
            models.decode_FedProjections,
        )

    async def central_bank_projections_history(
        self,
        country: str,
        *,
        end: str | None = None,
        start: str | None = None,
        variable: str | None = None,
    ) -> models.FedProjectionsHistory:
        """Get Central Bank Projections History

        Stability: stable.

        Args:
            country: Required path parameter. ISO 3166 alpha-3 country code, for example DEU.
            end: Optional query parameter.
            start: Optional query parameter.
            variable: Optional query parameter.

        Returns:
            FedProjectionsHistory: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("variable", variable, "single", required=False, decimal=False)
        )
        return await self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/central-bank/projections/history",
                {"country": country},
            ),
            _query,
            None,
            models.decode_FedProjectionsHistory,
        )

    async def central_bank_reserves(
        self, country: str, *, period: str | None = None
    ) -> models.CentralBankReserves:
        """Get Central Bank Reserves

        Stability: stable.

        Args:
            country: Required path parameter. Use an uppercase ISO alpha-3 code for `country`.
            period: Optional query parameter.

        Returns:
            CentralBankReserves: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("period", period, "single", required=False, decimal=False)
        )
        return await self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/central-bank/reserves", {"country": country}
            ),
            _query,
            None,
            models.decode_CentralBankReserves,
        )

    async def consumer_confidence(
        self, country: str, *, period: str | None = None, series_id: str | None = None
    ) -> models.ConsumerConfidenceLatest:
        """Get Depth Latest

        Stability: stable.

        Args:
            country: Required path parameter.
            period: Optional query parameter.
            series_id: Optional query parameter.

        Returns:
            ConsumerConfidenceLatest: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("period", period, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "series_id", series_id, "single", required=False, decimal=False
            )
        )
        return await self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/consumer-confidence", {"country": country}
            ),
            _query,
            None,
            models.decode_ConsumerConfidenceLatest,
        )

    async def consumer_confidence_history(
        self,
        country: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        series_id: str | None = None,
        start: str | None = None,
    ) -> models.ConsumerConfidenceHistory:
        """Get Depth History

        Stability: stable.

        Args:
            country: Required path parameter.
            cursor: Optional query parameter.
            end: Optional query parameter.
            limit: Optional query parameter.
            series_id: Optional query parameter.
            start: Optional query parameter.

        Returns:
            ConsumerConfidenceHistory: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "series_id", series_id, "single", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        return await self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/consumer-confidence/observations",
                {"country": country},
            ),
            _query,
            None,
            models.decode_ConsumerConfidenceHistory,
        )

    def consumer_confidence_history_iter(
        self,
        country: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        series_id: str | None = None,
        start: str | None = None,
    ) -> AsyncIterator[models.SignedDepthObservation]:
        """Get Depth History

        Stability: stable.

        Args:
            country: Required path parameter.
            cursor: Optional query parameter.
            end: Optional query parameter.
            limit: Optional query parameter.
            series_id: Optional query parameter.
            start: Optional query parameter.

        Returns:
            AsyncIterator[SignedDepthObservation]: Items yielded lazily across pages.
        """

        async def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.SignedDepthObservation], str | None]:
            result = await self.consumer_confidence_history(
                country=country,
                cursor=next_cursor,
                end=end,
                limit=limit,
                series_id=series_id,
                start=start,
            )
            return [item for item in result.observations], result.next_cursor

        return iterate_async(page, cursor)

    async def core_inflation(self, country: str) -> models.CoreInflation:
        """Get Core Inflation

        Stability: stable.

        Args:
            country: Required path parameter. ISO 3166 alpha-3 country code, for example DEU.

        Returns:
            CoreInflation: Decoded response with header metadata.
        """
        _query: Query = []
        return await self._transport.request(
            "GET",
            encode_path("/v1/economics/{country}/core-inflation", {"country": country}),
            _query,
            None,
            models.decode_CoreInflation,
        )

    async def core_inflation_history(
        self,
        country: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        start: str | None = None,
    ) -> models.CoreInflationHistory:
        """Get Core Inflation History

        Stability: stable.

        Args:
            country: Required path parameter. ISO 3166 alpha-3 country code, for example DEU.
            cursor: Optional query parameter.
            end: Optional query parameter.
            limit: Optional query parameter.
            start: Optional query parameter.

        Returns:
            CoreInflationHistory: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        return await self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/core-inflation/observations",
                {"country": country},
            ),
            _query,
            None,
            models.decode_CoreInflationHistory,
        )

    def core_inflation_history_iter(
        self,
        country: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        start: str | None = None,
    ) -> AsyncIterator[models.CoreInflationObservation]:
        """Get Core Inflation History

        Stability: stable.

        Args:
            country: Required path parameter. ISO 3166 alpha-3 country code, for example DEU.
            cursor: Optional query parameter.
            end: Optional query parameter.
            limit: Optional query parameter.
            start: Optional query parameter.

        Returns:
            AsyncIterator[CoreInflationObservation]: Items yielded lazily across pages.
        """

        async def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.CoreInflationObservation], str | None]:
            result = await self.core_inflation_history(
                country=country, cursor=next_cursor, end=end, limit=limit, start=start
            )
            return [item for item in result.observations], result.next_cursor

        return iterate_async(page, cursor)

    async def country_profile(self, country: str) -> models.CountryProfile:
        """Get Country Profile

        Stability: stable.

        Args:
            country: Required path parameter. ISO 3166 alpha-3 country code, for example DEU.

        Returns:
            CountryProfile: Decoded response with header metadata.
        """
        _query: Query = []
        return await self._transport.request(
            "GET",
            encode_path("/v1/economics/{country}/profile", {"country": country}),
            _query,
            None,
            models.decode_CountryProfile,
        )

    async def cpi(
        self, country: str, *, period: str | None = None, version_id: str | None = None
    ) -> models.Cpi:
        """Get Cpi

        Latest headline consumer price index for a country, or one period with `period`. The euro area (EMU) has no national index: its figure is Eurostat's harmonised index of consumer prices, all items (HICP), base 2025=100, and `classification` says so. Its newest month can be Eurostat's flash estimate; the status shows on the harmonised inflation route, not here.

        Stability: stable.

        Args:
            country: Required path parameter. Uppercase three-letter country code, for example USA, or EMU for the euro area.
            period: Optional query parameter. Period to read: YYYY-MM, or YYYY-QN for a country that publishes the series quarterly. Omit it for the latest period.
            version_id: Optional query parameter. Immutable publication version to read. Omit it for the current version.

        Returns:
            Cpi: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("period", period, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "version_id", version_id, "single", required=False, decimal=False
            )
        )
        return await self._transport.request(
            "GET",
            encode_path("/v1/economics/{country}/cpi", {"country": country}),
            _query,
            None,
            models.decode_Cpi,
        )

    async def cpi_categories(self, country: str) -> models.CpiCategories:
        """Get Cpi Categories

        Stability: stable.

        Args:
            country: Required path parameter. ISO 3166 alpha-3 country code, for example DEU.

        Returns:
            CpiCategories: Decoded response with header metadata.
        """
        _query: Query = []
        return await self._transport.request(
            "GET",
            encode_path("/v1/economics/{country}/cpi/categories", {"country": country}),
            _query,
            None,
            models.decode_CpiCategories,
        )

    async def cpi_categories_history(
        self,
        country: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        start: str | None = None,
    ) -> models.CpiCategoriesHistory:
        """Get Cpi Categories History

        Stability: stable.

        Args:
            country: Required path parameter. ISO 3166 alpha-3 country code, for example DEU.
            cursor: Optional query parameter.
            end: Optional query parameter.
            limit: Optional query parameter.
            start: Optional query parameter.

        Returns:
            CpiCategoriesHistory: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        return await self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/cpi/categories/observations",
                {"country": country},
            ),
            _query,
            None,
            models.decode_CpiCategoriesHistory,
        )

    def cpi_categories_history_iter(
        self,
        country: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        start: str | None = None,
    ) -> AsyncIterator[models.CpiCategoriesMonth]:
        """Get Cpi Categories History

        Stability: stable.

        Args:
            country: Required path parameter. ISO 3166 alpha-3 country code, for example DEU.
            cursor: Optional query parameter.
            end: Optional query parameter.
            limit: Optional query parameter.
            start: Optional query parameter.

        Returns:
            AsyncIterator[CpiCategoriesMonth]: Items yielded lazily across pages.
        """

        async def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.CpiCategoriesMonth], str | None]:
            result = await self.cpi_categories_history(
                country=country, cursor=next_cursor, end=end, limit=limit, start=start
            )
            return [item for item in result.observations], result.next_cursor

        return iterate_async(page, cursor)

    async def cpi_history(
        self,
        country: str,
        *,
        as_of: str | None = None,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        start: str | None = None,
        version: str | None = None,
    ) -> models.CpiHistory:
        """Get Cpi History

        The headline consumer price index by period, oldest first. The euro area (EMU) has no national index: its figure is Eurostat's harmonised index of consumer prices, all items (HICP), base 2025=100, and `classification` says so.

        Stability: stable.

        Args:
            country: Required path parameter. Uppercase three-letter country code, for example USA, or EMU for the euro area.
            as_of: Optional query parameter. The series as published up to the end of this UTC day.
            cursor: Optional query parameter. The next_cursor from the previous page.
            end: Optional query parameter. Last period to include: YYYY, YYYY-MM or YYYY-QN.
            limit: Optional query parameter. Maximum periods per page.
            start: Optional query parameter. First period to include: YYYY, YYYY-MM or YYYY-QN.
            version: Optional query parameter. first_reported: the first value stored per period.

        Returns:
            CpiHistory: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("as_of", as_of, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("version", version, "single", required=False, decimal=False)
        )
        return await self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/cpi/observations", {"country": country}
            ),
            _query,
            None,
            models.decode_CpiHistory,
        )

    def cpi_history_iter(
        self,
        country: str,
        *,
        as_of: str | None = None,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        start: str | None = None,
        version: str | None = None,
    ) -> AsyncIterator[models.CpiHistoryObservation]:
        """Get Cpi History

        The headline consumer price index by period, oldest first. The euro area (EMU) has no national index: its figure is Eurostat's harmonised index of consumer prices, all items (HICP), base 2025=100, and `classification` says so.

        Stability: stable.

        Args:
            country: Required path parameter. Uppercase three-letter country code, for example USA, or EMU for the euro area.
            as_of: Optional query parameter. The series as published up to the end of this UTC day.
            cursor: Optional query parameter. The next_cursor from the previous page.
            end: Optional query parameter. Last period to include: YYYY, YYYY-MM or YYYY-QN.
            limit: Optional query parameter. Maximum periods per page.
            start: Optional query parameter. First period to include: YYYY, YYYY-MM or YYYY-QN.
            version: Optional query parameter. first_reported: the first value stored per period.

        Returns:
            AsyncIterator[CpiHistoryObservation]: Items yielded lazily across pages.
        """

        async def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.CpiHistoryObservation], str | None]:
            result = await self.cpi_history(
                country=country,
                as_of=as_of,
                cursor=next_cursor,
                end=end,
                limit=limit,
                start=start,
                version=version,
            )
            return [item for item in result.observations], result.next_cursor

        return iterate_async(page, cursor)

    async def get_credit_rating(self, country: str) -> models.CreditRating:
        """Get a country's credit rating

        The long-term sovereign credit rating of one country on Moody's scale, with its default spread in percent, from Aswath Damodaran's country risk table. `table_update` names the month the table was last updated.

        Stability: stable.

        Args:
            country: Required path parameter. ISO 3166 alpha-3 country code, for example DEU.

        Returns:
            CreditRating: Decoded response with header metadata.
        """
        _query: Query = []
        return await self._transport.request(
            "GET",
            encode_path("/v1/economics/{country}/credit-rating", {"country": country}),
            _query,
            None,
            models.decode_CreditRating,
        )

    async def current_account(
        self, country: str, *, period: str | None = None, series_id: str | None = None
    ) -> models.CurrentAccountLatest:
        """Get Current Account

        Latest quarterly current account balance for a country, or one quarter with `period`: the net balance of goods, services, income and transfers, in whole US dollars. Negative means a deficit. The International Monetary Fund distributes the series and `source` names the original publisher. The data is free from the IMF. Source: International Monetary Fund, Balance of Payments and International Investment Position Statistics (BOP/IIP).

        Stability: stable.

        Args:
            country: Required path parameter. Uppercase three-letter country code from the coverage list.
            period: Optional query parameter. Quarter to read, YYYY-Qn, for example 2026-Q2. Omit it for the latest quarter.
            series_id: Optional query parameter. Leave out. Each country has one series.

        Returns:
            CurrentAccountLatest: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("period", period, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "series_id", series_id, "single", required=False, decimal=False
            )
        )
        return await self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/current-account", {"country": country}
            ),
            _query,
            None,
            models.decode_CurrentAccountLatest,
        )

    async def current_account_history(
        self,
        country: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        series_id: str | None = None,
        start: str | None = None,
    ) -> models.CurrentAccountHistory:
        """Get Current Account History

        Quarterly current account balance, oldest first: the net balance of goods, services, income and transfers, in whole US dollars. Negative means a deficit. The International Monetary Fund distributes the series and `source` names the original publisher. The data is free from the IMF. Source: International Monetary Fund, Balance of Payments and International Investment Position Statistics (BOP/IIP).

        Stability: stable.

        Args:
            country: Required path parameter. Uppercase three-letter country code from the coverage list.
            cursor: Optional query parameter. The next_cursor from the previous page.
            end: Optional query parameter. Last quarter to include, YYYY-Qn.
            limit: Optional query parameter. Maximum periods per page.
            series_id: Optional query parameter. Leave out. Each country has one series.
            start: Optional query parameter. First quarter to include, YYYY-Qn.

        Returns:
            CurrentAccountHistory: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "series_id", series_id, "single", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        return await self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/current-account/observations",
                {"country": country},
            ),
            _query,
            None,
            models.decode_CurrentAccountHistory,
        )

    def current_account_history_iter(
        self,
        country: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        series_id: str | None = None,
        start: str | None = None,
    ) -> AsyncIterator[models.SignedDepthObservation]:
        """Get Current Account History

        Quarterly current account balance, oldest first: the net balance of goods, services, income and transfers, in whole US dollars. Negative means a deficit. The International Monetary Fund distributes the series and `source` names the original publisher. The data is free from the IMF. Source: International Monetary Fund, Balance of Payments and International Investment Position Statistics (BOP/IIP).

        Stability: stable.

        Args:
            country: Required path parameter. Uppercase three-letter country code from the coverage list.
            cursor: Optional query parameter. The next_cursor from the previous page.
            end: Optional query parameter. Last quarter to include, YYYY-Qn.
            limit: Optional query parameter. Maximum periods per page.
            series_id: Optional query parameter. Leave out. Each country has one series.
            start: Optional query parameter. First quarter to include, YYYY-Qn.

        Returns:
            AsyncIterator[SignedDepthObservation]: Items yielded lazily across pages.
        """

        async def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.SignedDepthObservation], str | None]:
            result = await self.current_account_history(
                country=country,
                cursor=next_cursor,
                end=end,
                limit=limit,
                series_id=series_id,
                start=start,
            )
            return [item for item in result.observations], result.next_cursor

        return iterate_async(page, cursor)

    async def effective_exchange_rate(
        self,
        country: str,
        *,
        basket: str | None = None,
        frequency: str | None = None,
        type: str | None = None,
    ) -> models.EffectiveRate:
        """Latest trade-weighted currency index

        The newest BIS effective exchange rate of a country's currency against its trading partners, with the period before: nominal or real, broad or narrow basket, monthly or (nominal only) daily. A higher value is a stronger currency. Source: Bank for International Settlements (BIS).

        Stability: stable.

        Args:
            country: Required path parameter. ISO 3166 alpha-3 code, or EMU for the euro area.
            basket: Optional query parameter. broad (64 trading partners) or narrow (the long-standing smaller basket, for fewer economies).
            frequency: Optional query parameter. monthly, or daily (nominal index only).
            type: Optional query parameter. nominal, or real (adjusted for relative consumer prices).

        Returns:
            EffectiveRate: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("basket", basket, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "frequency", frequency, "single", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query("type", type, "single", required=False, decimal=False)
        )
        return await self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/effective-exchange-rate", {"country": country}
            ),
            _query,
            None,
            models.decode_EffectiveRate,
        )

    async def effective_exchange_rate_history(
        self,
        country: str,
        *,
        basket: str | None = None,
        cursor: str | None = None,
        end: str | None = None,
        frequency: str | None = None,
        limit: int | None = None,
        start: str | None = None,
        type: str | None = None,
    ) -> models.EffectiveRateHistory:
        """History of a trade-weighted currency index

        One BIS effective exchange rate series, oldest first: monthly from 1964 at the earliest, nominal daily too. Up to 5,000 periods a page, with `next_cursor`. One call a page; a page with no period is free. Source: Bank for International Settlements (BIS).

        Stability: stable.

        Args:
            country: Required path parameter. ISO 3166 alpha-3 code, or EMU for the euro area.
            basket: Optional query parameter. broad (64 trading partners) or narrow (the long-standing smaller basket, for fewer economies).
            cursor: Optional query parameter. `next_cursor` of the page before. Send the same filters with it.
            end: Optional query parameter. Last period, YYYY-MM or a day.
            frequency: Optional query parameter. monthly, or daily (nominal index only).
            limit: Optional query parameter. Periods in a page, 1 to 5000.
            start: Optional query parameter. First period, YYYY-MM or a day.
            type: Optional query parameter. nominal, or real (adjusted for relative consumer prices).

        Returns:
            EffectiveRateHistory: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("basket", basket, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(
            encode_query(
                "frequency", frequency, "single", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("type", type, "single", required=False, decimal=False)
        )
        return await self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/effective-exchange-rate/observations",
                {"country": country},
            ),
            _query,
            None,
            models.decode_EffectiveRateHistory,
        )

    def effective_exchange_rate_history_iter(
        self,
        country: str,
        *,
        basket: str | None = None,
        cursor: str | None = None,
        end: str | None = None,
        frequency: str | None = None,
        limit: int | None = None,
        start: str | None = None,
        type: str | None = None,
    ) -> AsyncIterator[models.EffectiveRatePoint]:
        """History of a trade-weighted currency index

        One BIS effective exchange rate series, oldest first: monthly from 1964 at the earliest, nominal daily too. Up to 5,000 periods a page, with `next_cursor`. One call a page; a page with no period is free. Source: Bank for International Settlements (BIS).

        Stability: stable.

        Args:
            country: Required path parameter. ISO 3166 alpha-3 code, or EMU for the euro area.
            basket: Optional query parameter. broad (64 trading partners) or narrow (the long-standing smaller basket, for fewer economies).
            cursor: Optional query parameter. `next_cursor` of the page before. Send the same filters with it.
            end: Optional query parameter. Last period, YYYY-MM or a day.
            frequency: Optional query parameter. monthly, or daily (nominal index only).
            limit: Optional query parameter. Periods in a page, 1 to 5000.
            start: Optional query parameter. First period, YYYY-MM or a day.
            type: Optional query parameter. nominal, or real (adjusted for relative consumer prices).

        Returns:
            AsyncIterator[EffectiveRatePoint]: Items yielded lazily across pages.
        """

        async def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.EffectiveRatePoint], str | None]:
            result = await self.effective_exchange_rate_history(
                country=country,
                basket=basket,
                cursor=next_cursor,
                end=end,
                frequency=frequency,
                limit=limit,
                start=start,
                type=type,
            )
            return [item for item in result.observations], result.next_cursor

        return iterate_async(page, cursor)

    async def employment(self, country: str) -> models.Employment:
        """Get Employment

        Stability: stable.

        Args:
            country: Required path parameter. ISO 3166 alpha-3 country code, for example DEU.

        Returns:
            Employment: Decoded response with header metadata.
        """
        _query: Query = []
        return await self._transport.request(
            "GET",
            encode_path("/v1/economics/{country}/employment", {"country": country}),
            _query,
            None,
            models.decode_Employment,
        )

    async def employment_history(
        self,
        country: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        start: str | None = None,
    ) -> models.EmploymentHistory:
        """Get Employment History

        Stability: stable.

        Args:
            country: Required path parameter. ISO 3166 alpha-3 country code, for example DEU.
            cursor: Optional query parameter.
            end: Optional query parameter.
            limit: Optional query parameter.
            start: Optional query parameter.

        Returns:
            EmploymentHistory: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        return await self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/employment/observations", {"country": country}
            ),
            _query,
            None,
            models.decode_EmploymentHistory,
        )

    def employment_history_iter(
        self,
        country: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        start: str | None = None,
    ) -> AsyncIterator[models.EmploymentObservation]:
        """Get Employment History

        Stability: stable.

        Args:
            country: Required path parameter. ISO 3166 alpha-3 country code, for example DEU.
            cursor: Optional query parameter.
            end: Optional query parameter.
            limit: Optional query parameter.
            start: Optional query parameter.

        Returns:
            AsyncIterator[EmploymentObservation]: Items yielded lazily across pages.
        """

        async def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.EmploymentObservation], str | None]:
            result = await self.employment_history(
                country=country, cursor=next_cursor, end=end, limit=limit, start=start
            )
            return [item for item in result.observations], result.next_cursor

        return iterate_async(page, cursor)

    async def get_equity_risk_premium(
        self, country: str, *, date: str | None = None
    ) -> models.EquityRiskPremium:
        """Get a country's equity risk premium

        The latest equity risk premium of one country, or the latest on or before `date`: the mature market premium, the country default spread, the volatility ratio, the country risk premium and the total, each with its basis.

        Stability: stable.

        Args:
            country: Required path parameter. ISO 3166 alpha-3 country code, for example DEU.
            date: Optional query parameter.

        Returns:
            EquityRiskPremium: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("date", date, "single", required=False, decimal=False)
        )
        return await self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/equity-risk-premium", {"country": country}
            ),
            _query,
            None,
            models.decode_EquityRiskPremium,
        )

    async def equity_risk_premium_history(
        self,
        country: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        start: str | None = None,
    ) -> models.EquityRiskPremiumHistoryResponse:
        """Get equity risk premium history

        The equity risk premium of one country by date, oldest first, paged with `next_cursor`.

        Stability: stable.

        Args:
            country: Required path parameter. ISO 3166 alpha-3 country code, for example DEU.
            cursor: Optional query parameter.
            end: Optional query parameter.
            limit: Optional query parameter.
            start: Optional query parameter.

        Returns:
            EquityRiskPremiumHistoryResponse: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        return await self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/equity-risk-premium/history",
                {"country": country},
            ),
            _query,
            None,
            models.decode_EquityRiskPremiumHistoryResponse,
        )

    def equity_risk_premium_history_iter(
        self,
        country: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        start: str | None = None,
    ) -> AsyncIterator[models.EquityRiskPremium]:
        """Get equity risk premium history

        The equity risk premium of one country by date, oldest first, paged with `next_cursor`.

        Stability: stable.

        Args:
            country: Required path parameter. ISO 3166 alpha-3 country code, for example DEU.
            cursor: Optional query parameter.
            end: Optional query parameter.
            limit: Optional query parameter.
            start: Optional query parameter.

        Returns:
            AsyncIterator[EquityRiskPremium]: Items yielded lazily across pages.
        """

        async def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.EquityRiskPremium], str | None]:
            result = await self.equity_risk_premium_history(
                country=country, cursor=next_cursor, end=end, limit=limit, start=start
            )
            return [item for item in result.observations], result.next_cursor

        return iterate_async(page, cursor)

    async def forecasts(
        self, country: str, *, edition: str | None = None, indicator: str
    ) -> models.Forecasts:
        """Get an official forecast for a country

        The IMF World Economic Outlook's forecast of one indicator for one country, year by year from the edition's own year. `edition` names the WEO round; omit it for the latest.

        Stability: stable.

        Args:
            country: Required path parameter. ISO 3166 alpha-3 country code, for example DEU.
            edition: Optional query parameter.
            indicator: Required query parameter. gdp_growth, inflation (average), inflation_end_of_period, unemployment, current_account_gdp, government_debt_gdp, government_balance_gdp or gdp_usd.

        Returns:
            Forecasts: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("edition", edition, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("indicator", indicator, "single", required=True, decimal=False)
        )
        return await self._transport.request(
            "GET",
            encode_path("/v1/economics/{country}/forecasts", {"country": country}),
            _query,
            None,
            models.decode_Forecasts,
        )

    async def foreign_direct_investment(self, country: str) -> models.CapitalFlow:
        """Get Foreign Direct Investment

        Stability: stable.

        Args:
            country: Required path parameter. ISO 3166 alpha-3 country code, for example DEU.

        Returns:
            CapitalFlow: Decoded response with header metadata.
        """
        _query: Query = []
        return await self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/foreign-direct-investment",
                {"country": country},
            ),
            _query,
            None,
            models.decode_CapitalFlow,
        )

    async def foreign_direct_investment_history(
        self, country: str, *, end: str | None = None, start: str | None = None
    ) -> models.CapitalFlowHistory:
        """Get Foreign Direct Investment History

        Stability: stable.

        Args:
            country: Required path parameter. ISO 3166 alpha-3 country code, for example DEU.
            end: Optional query parameter.
            start: Optional query parameter.

        Returns:
            CapitalFlowHistory: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        return await self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/foreign-direct-investment/observations",
                {"country": country},
            ),
            _query,
            None,
            models.decode_CapitalFlowHistory,
        )

    async def gdp(
        self, country: str, *, period: str | None = None, version_id: str | None = None
    ) -> models.Gdp:
        """Get Gdp

        Latest GDP at current prices for a country, or one period with `period`.

        Stability: stable.

        Args:
            country: Required path parameter. Uppercase three-letter country code, for example USA.
            period: Optional query parameter. Period to read: YYYY-QN. Omit it for the latest period.
            version_id: Optional query parameter. Immutable publication version to read. Omit it for the current version.

        Returns:
            Gdp: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("period", period, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "version_id", version_id, "single", required=False, decimal=False
            )
        )
        return await self._transport.request(
            "GET",
            encode_path("/v1/economics/{country}/gdp", {"country": country}),
            _query,
            None,
            models.decode_Gdp,
        )

    async def gdp_deflator(
        self, country: str, *, period: str | None = None, series_id: str | None = None
    ) -> models.GdpDeflatorLatest:
        """Get Depth Latest

        Stability: stable.

        Args:
            country: Required path parameter.
            period: Optional query parameter.
            series_id: Optional query parameter.

        Returns:
            GdpDeflatorLatest: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("period", period, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "series_id", series_id, "single", required=False, decimal=False
            )
        )
        return await self._transport.request(
            "GET",
            encode_path("/v1/economics/{country}/gdp-deflator", {"country": country}),
            _query,
            None,
            models.decode_GdpDeflatorLatest,
        )

    async def gdp_deflator_history(
        self,
        country: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        series_id: str | None = None,
        start: str | None = None,
    ) -> models.GdpDeflatorHistory:
        """Get Depth History

        Stability: stable.

        Args:
            country: Required path parameter.
            cursor: Optional query parameter.
            end: Optional query parameter.
            limit: Optional query parameter.
            series_id: Optional query parameter.
            start: Optional query parameter.

        Returns:
            GdpDeflatorHistory: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "series_id", series_id, "single", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        return await self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/gdp-deflator/observations",
                {"country": country},
            ),
            _query,
            None,
            models.decode_GdpDeflatorHistory,
        )

    def gdp_deflator_history_iter(
        self,
        country: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        series_id: str | None = None,
        start: str | None = None,
    ) -> AsyncIterator[models.DepthObservation]:
        """Get Depth History

        Stability: stable.

        Args:
            country: Required path parameter.
            cursor: Optional query parameter.
            end: Optional query parameter.
            limit: Optional query parameter.
            series_id: Optional query parameter.
            start: Optional query parameter.

        Returns:
            AsyncIterator[DepthObservation]: Items yielded lazily across pages.
        """

        async def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.DepthObservation], str | None]:
            result = await self.gdp_deflator_history(
                country=country,
                cursor=next_cursor,
                end=end,
                limit=limit,
                series_id=series_id,
                start=start,
            )
            return [item for item in result.observations], result.next_cursor

        return iterate_async(page, cursor)

    async def gdp_growth(
        self, country: str, *, period: str | None = None, version_id: str | None = None
    ) -> models.GdpGrowth:
        """Get Gdp Growth

        Latest real GDP growth for a country, or one period with `period`.

        Stability: stable.

        Args:
            country: Required path parameter. Uppercase three-letter country code, for example USA.
            period: Optional query parameter. Period to read: YYYY-QN. Omit it for the latest period.
            version_id: Optional query parameter. Immutable publication version to read. Omit it for the current version.

        Returns:
            GdpGrowth: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("period", period, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "version_id", version_id, "single", required=False, decimal=False
            )
        )
        return await self._transport.request(
            "GET",
            encode_path("/v1/economics/{country}/gdp-growth", {"country": country}),
            _query,
            None,
            models.decode_GdpGrowth,
        )

    async def gdp_growth_history(
        self,
        country: str,
        *,
        as_of: str | None = None,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        start: str | None = None,
        version: str | None = None,
    ) -> models.GdpGrowthHistory:
        """Get Gdp Growth History

        The real GDP growth by period, oldest first.

        Stability: stable.

        Args:
            country: Required path parameter. Uppercase three-letter country code, for example USA.
            as_of: Optional query parameter. The series as published up to the end of this UTC day.
            cursor: Optional query parameter. The next_cursor from the previous page.
            end: Optional query parameter. Last period to include: YYYY, YYYY-MM or YYYY-QN.
            limit: Optional query parameter. Maximum periods per page.
            start: Optional query parameter. First period to include: YYYY, YYYY-MM or YYYY-QN.
            version: Optional query parameter. first_reported: the first value stored per period.

        Returns:
            GdpGrowthHistory: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("as_of", as_of, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("version", version, "single", required=False, decimal=False)
        )
        return await self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/gdp-growth/observations", {"country": country}
            ),
            _query,
            None,
            models.decode_GdpGrowthHistory,
        )

    def gdp_growth_history_iter(
        self,
        country: str,
        *,
        as_of: str | None = None,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        start: str | None = None,
        version: str | None = None,
    ) -> AsyncIterator[models.GdpGrowthHistoryObservation]:
        """Get Gdp Growth History

        The real GDP growth by period, oldest first.

        Stability: stable.

        Args:
            country: Required path parameter. Uppercase three-letter country code, for example USA.
            as_of: Optional query parameter. The series as published up to the end of this UTC day.
            cursor: Optional query parameter. The next_cursor from the previous page.
            end: Optional query parameter. Last period to include: YYYY, YYYY-MM or YYYY-QN.
            limit: Optional query parameter. Maximum periods per page.
            start: Optional query parameter. First period to include: YYYY, YYYY-MM or YYYY-QN.
            version: Optional query parameter. first_reported: the first value stored per period.

        Returns:
            AsyncIterator[GdpGrowthHistoryObservation]: Items yielded lazily across pages.
        """

        async def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.GdpGrowthHistoryObservation], str | None]:
            result = await self.gdp_growth_history(
                country=country,
                as_of=as_of,
                cursor=next_cursor,
                end=end,
                limit=limit,
                start=start,
                version=version,
            )
            return [item for item in result.observations], result.next_cursor

        return iterate_async(page, cursor)

    async def gdp_history(
        self,
        country: str,
        *,
        as_of: str | None = None,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        start: str | None = None,
        version: str | None = None,
    ) -> models.GdpHistory:
        """Get Gdp History

        The GDP at current prices by period, oldest first.

        Stability: stable.

        Args:
            country: Required path parameter. Uppercase three-letter country code, for example USA.
            as_of: Optional query parameter. The series as published up to the end of this UTC day.
            cursor: Optional query parameter. The next_cursor from the previous page.
            end: Optional query parameter. Last period to include: YYYY, YYYY-MM or YYYY-QN.
            limit: Optional query parameter. Maximum periods per page.
            start: Optional query parameter. First period to include: YYYY, YYYY-MM or YYYY-QN.
            version: Optional query parameter. first_reported: the first value stored per period.

        Returns:
            GdpHistory: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("as_of", as_of, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("version", version, "single", required=False, decimal=False)
        )
        return await self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/gdp/observations", {"country": country}
            ),
            _query,
            None,
            models.decode_GdpHistory,
        )

    def gdp_history_iter(
        self,
        country: str,
        *,
        as_of: str | None = None,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        start: str | None = None,
        version: str | None = None,
    ) -> AsyncIterator[models.GdpHistoryObservation]:
        """Get Gdp History

        The GDP at current prices by period, oldest first.

        Stability: stable.

        Args:
            country: Required path parameter. Uppercase three-letter country code, for example USA.
            as_of: Optional query parameter. The series as published up to the end of this UTC day.
            cursor: Optional query parameter. The next_cursor from the previous page.
            end: Optional query parameter. Last period to include: YYYY, YYYY-MM or YYYY-QN.
            limit: Optional query parameter. Maximum periods per page.
            start: Optional query parameter. First period to include: YYYY, YYYY-MM or YYYY-QN.
            version: Optional query parameter. first_reported: the first value stored per period.

        Returns:
            AsyncIterator[GdpHistoryObservation]: Items yielded lazily across pages.
        """

        async def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.GdpHistoryObservation], str | None]:
            result = await self.gdp_history(
                country=country,
                as_of=as_of,
                cursor=next_cursor,
                end=end,
                limit=limit,
                start=start,
                version=version,
            )
            return [item for item in result.observations], result.next_cursor

        return iterate_async(page, cursor)

    async def government_balance(self, country: str) -> models.GovernmentFinance:
        """Get Government Balance

        Stability: stable.

        Args:
            country: Required path parameter. ISO 3166 alpha-3 country code, for example DEU.

        Returns:
            GovernmentFinance: Decoded response with header metadata.
        """
        _query: Query = []
        return await self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/government/balance", {"country": country}
            ),
            _query,
            None,
            models.decode_GovernmentFinance,
        )

    async def government_balance_history(
        self, country: str, *, end: str | None = None, start: str | None = None
    ) -> models.GovernmentFinanceHistory:
        """Get Government Balance History

        Stability: stable.

        Args:
            country: Required path parameter. ISO 3166 alpha-3 country code, for example DEU.
            end: Optional query parameter.
            start: Optional query parameter.

        Returns:
            GovernmentFinanceHistory: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        return await self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/government/balance/observations",
                {"country": country},
            ),
            _query,
            None,
            models.decode_GovernmentFinanceHistory,
        )

    async def government_consumption(
        self, country: str, *, period: str | None = None, series_id: str | None = None
    ) -> models.GovernmentConsumptionLatest:
        """Get Depth Latest

        Stability: stable.

        Args:
            country: Required path parameter.
            period: Optional query parameter.
            series_id: Optional query parameter.

        Returns:
            GovernmentConsumptionLatest: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("period", period, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "series_id", series_id, "single", required=False, decimal=False
            )
        )
        return await self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/government-consumption", {"country": country}
            ),
            _query,
            None,
            models.decode_GovernmentConsumptionLatest,
        )

    async def government_consumption_history(
        self,
        country: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        series_id: str | None = None,
        start: str | None = None,
    ) -> models.GovernmentConsumptionHistory:
        """Get Depth History

        Stability: stable.

        Args:
            country: Required path parameter.
            cursor: Optional query parameter.
            end: Optional query parameter.
            limit: Optional query parameter.
            series_id: Optional query parameter.
            start: Optional query parameter.

        Returns:
            GovernmentConsumptionHistory: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "series_id", series_id, "single", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        return await self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/government-consumption/observations",
                {"country": country},
            ),
            _query,
            None,
            models.decode_GovernmentConsumptionHistory,
        )

    def government_consumption_history_iter(
        self,
        country: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        series_id: str | None = None,
        start: str | None = None,
    ) -> AsyncIterator[models.DepthObservation]:
        """Get Depth History

        Stability: stable.

        Args:
            country: Required path parameter.
            cursor: Optional query parameter.
            end: Optional query parameter.
            limit: Optional query parameter.
            series_id: Optional query parameter.
            start: Optional query parameter.

        Returns:
            AsyncIterator[DepthObservation]: Items yielded lazily across pages.
        """

        async def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.DepthObservation], str | None]:
            result = await self.government_consumption_history(
                country=country,
                cursor=next_cursor,
                end=end,
                limit=limit,
                series_id=series_id,
                start=start,
            )
            return [item for item in result.observations], result.next_cursor

        return iterate_async(page, cursor)

    async def government_debt(self, country: str) -> models.GovernmentFinance:
        """Get Government Debt

        Stability: stable.

        Args:
            country: Required path parameter. ISO 3166 alpha-3 country code, for example DEU.

        Returns:
            GovernmentFinance: Decoded response with header metadata.
        """
        _query: Query = []
        return await self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/government/debt", {"country": country}
            ),
            _query,
            None,
            models.decode_GovernmentFinance,
        )

    async def government_debt_history(
        self, country: str, *, end: str | None = None, start: str | None = None
    ) -> models.GovernmentFinanceHistory:
        """Get Government Debt History

        Stability: stable.

        Args:
            country: Required path parameter. ISO 3166 alpha-3 country code, for example DEU.
            end: Optional query parameter.
            start: Optional query parameter.

        Returns:
            GovernmentFinanceHistory: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        return await self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/government/debt/observations",
                {"country": country},
            ),
            _query,
            None,
            models.decode_GovernmentFinanceHistory,
        )

    async def gross_fixed_capital_formation(
        self, country: str, *, period: str | None = None, series_id: str | None = None
    ) -> models.InvestmentLatest:
        """Get Depth Latest

        Stability: stable.

        Args:
            country: Required path parameter.
            period: Optional query parameter.
            series_id: Optional query parameter.

        Returns:
            InvestmentLatest: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("period", period, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "series_id", series_id, "single", required=False, decimal=False
            )
        )
        return await self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/gross-fixed-capital-formation",
                {"country": country},
            ),
            _query,
            None,
            models.decode_InvestmentLatest,
        )

    async def gross_fixed_capital_formation_history(
        self,
        country: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        series_id: str | None = None,
        start: str | None = None,
    ) -> models.InvestmentHistory:
        """Get Depth History

        Stability: stable.

        Args:
            country: Required path parameter.
            cursor: Optional query parameter.
            end: Optional query parameter.
            limit: Optional query parameter.
            series_id: Optional query parameter.
            start: Optional query parameter.

        Returns:
            InvestmentHistory: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "series_id", series_id, "single", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        return await self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/gross-fixed-capital-formation/observations",
                {"country": country},
            ),
            _query,
            None,
            models.decode_InvestmentHistory,
        )

    def gross_fixed_capital_formation_history_iter(
        self,
        country: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        series_id: str | None = None,
        start: str | None = None,
    ) -> AsyncIterator[models.DepthObservation]:
        """Get Depth History

        Stability: stable.

        Args:
            country: Required path parameter.
            cursor: Optional query parameter.
            end: Optional query parameter.
            limit: Optional query parameter.
            series_id: Optional query parameter.
            start: Optional query parameter.

        Returns:
            AsyncIterator[DepthObservation]: Items yielded lazily across pages.
        """

        async def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.DepthObservation], str | None]:
            result = await self.gross_fixed_capital_formation_history(
                country=country,
                cursor=next_cursor,
                end=end,
                limit=limit,
                series_id=series_id,
                start=start,
            )
            return [item for item in result.observations], result.next_cursor

        return iterate_async(page, cursor)

    async def harmonised_inflation(
        self, country: str, *, period: str | None = None, series_id: str | None = None
    ) -> models.HarmonisedInflationLatest:
        """Get Harmonised Inflation

        Latest monthly harmonised inflation (HICP) for a country, or one month with `period`. The annual rate by default; the index level with `series_id`. Not the national inflation route.

        Stability: stable.

        Args:
            country: Required path parameter. Uppercase three-letter country code from the coverage list.
            period: Optional query parameter. Month to read, YYYY-MM. Omit it for the latest month.
            series_id: Optional query parameter. Leave out for the annual rate. Pass the index level series id to read that. Find it with GET /v1/economics/{country}/series?family=harmonised-inflation: the series with unit index.

        Returns:
            HarmonisedInflationLatest: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("period", period, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "series_id", series_id, "single", required=False, decimal=False
            )
        )
        return await self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/harmonised-inflation", {"country": country}
            ),
            _query,
            None,
            models.decode_HarmonisedInflationLatest,
        )

    async def harmonised_inflation_history(
        self,
        country: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        series_id: str | None = None,
        start: str | None = None,
    ) -> models.HarmonisedInflationHistory:
        """Get Harmonised Inflation History

        Monthly harmonised inflation (HICP), oldest first. The annual rate by default; the index level with `series_id`. Not the national inflation route.

        Stability: stable.

        Args:
            country: Required path parameter. Uppercase three-letter country code from the coverage list.
            cursor: Optional query parameter. The next_cursor from the previous page.
            end: Optional query parameter. Last month to include, YYYY-MM.
            limit: Optional query parameter. Maximum months per page.
            series_id: Optional query parameter. Leave out for the annual rate. Pass the index level series id to read that. Find it with GET /v1/economics/{country}/series?family=harmonised-inflation: the series with unit index.
            start: Optional query parameter. First month to include, YYYY-MM.

        Returns:
            HarmonisedInflationHistory: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "series_id", series_id, "single", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        return await self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/harmonised-inflation/observations",
                {"country": country},
            ),
            _query,
            None,
            models.decode_HarmonisedInflationHistory,
        )

    def harmonised_inflation_history_iter(
        self,
        country: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        series_id: str | None = None,
        start: str | None = None,
    ) -> AsyncIterator[models.SignedDepthObservation]:
        """Get Harmonised Inflation History

        Monthly harmonised inflation (HICP), oldest first. The annual rate by default; the index level with `series_id`. Not the national inflation route.

        Stability: stable.

        Args:
            country: Required path parameter. Uppercase three-letter country code from the coverage list.
            cursor: Optional query parameter. The next_cursor from the previous page.
            end: Optional query parameter. Last month to include, YYYY-MM.
            limit: Optional query parameter. Maximum months per page.
            series_id: Optional query parameter. Leave out for the annual rate. Pass the index level series id to read that. Find it with GET /v1/economics/{country}/series?family=harmonised-inflation: the series with unit index.
            start: Optional query parameter. First month to include, YYYY-MM.

        Returns:
            AsyncIterator[SignedDepthObservation]: Items yielded lazily across pages.
        """

        async def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.SignedDepthObservation], str | None]:
            result = await self.harmonised_inflation_history(
                country=country,
                cursor=next_cursor,
                end=end,
                limit=limit,
                series_id=series_id,
                start=start,
            )
            return [item for item in result.observations], result.next_cursor

        return iterate_async(page, cursor)

    async def household_consumption(
        self, country: str, *, period: str | None = None, series_id: str | None = None
    ) -> models.HouseholdConsumptionLatest:
        """Get Depth Latest

        Stability: stable.

        Args:
            country: Required path parameter.
            period: Optional query parameter.
            series_id: Optional query parameter.

        Returns:
            HouseholdConsumptionLatest: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("period", period, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "series_id", series_id, "single", required=False, decimal=False
            )
        )
        return await self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/household-consumption", {"country": country}
            ),
            _query,
            None,
            models.decode_HouseholdConsumptionLatest,
        )

    async def household_consumption_history(
        self,
        country: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        series_id: str | None = None,
        start: str | None = None,
    ) -> models.HouseholdConsumptionHistory:
        """Get Depth History

        Stability: stable.

        Args:
            country: Required path parameter.
            cursor: Optional query parameter.
            end: Optional query parameter.
            limit: Optional query parameter.
            series_id: Optional query parameter.
            start: Optional query parameter.

        Returns:
            HouseholdConsumptionHistory: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "series_id", series_id, "single", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        return await self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/household-consumption/observations",
                {"country": country},
            ),
            _query,
            None,
            models.decode_HouseholdConsumptionHistory,
        )

    def household_consumption_history_iter(
        self,
        country: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        series_id: str | None = None,
        start: str | None = None,
    ) -> AsyncIterator[models.DepthObservation]:
        """Get Depth History

        Stability: stable.

        Args:
            country: Required path parameter.
            cursor: Optional query parameter.
            end: Optional query parameter.
            limit: Optional query parameter.
            series_id: Optional query parameter.
            start: Optional query parameter.

        Returns:
            AsyncIterator[DepthObservation]: Items yielded lazily across pages.
        """

        async def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.DepthObservation], str | None]:
            result = await self.household_consumption_history(
                country=country,
                cursor=next_cursor,
                end=end,
                limit=limit,
                series_id=series_id,
                start=start,
            )
            return [item for item in result.observations], result.next_cursor

        return iterate_async(page, cursor)

    async def industrial_production(
        self, country: str, *, period: str | None = None, series_id: str | None = None
    ) -> models.IndustrialProductionLatest:
        """Get Industrial Production

        Latest monthly industrial production index for a country, or one month with `period`.

        Stability: stable.

        Args:
            country: Required path parameter. Uppercase three-letter country code from the coverage list.
            period: Optional query parameter. Month to read, YYYY-MM. Omit it for the latest month.
            series_id: Optional query parameter. Leave out. Each country has one series.

        Returns:
            IndustrialProductionLatest: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("period", period, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "series_id", series_id, "single", required=False, decimal=False
            )
        )
        return await self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/industrial-production", {"country": country}
            ),
            _query,
            None,
            models.decode_IndustrialProductionLatest,
        )

    async def industrial_production_history(
        self,
        country: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        series_id: str | None = None,
        start: str | None = None,
    ) -> models.IndustrialProductionHistory:
        """Get Industrial Production History

        Monthly industrial production index, oldest first, from 2000-01.

        Stability: stable.

        Args:
            country: Required path parameter. Uppercase three-letter country code from the coverage list.
            cursor: Optional query parameter. The next_cursor from the previous page.
            end: Optional query parameter. Last month to include, YYYY-MM.
            limit: Optional query parameter. Maximum months per page.
            series_id: Optional query parameter. Leave out. Each country has one series.
            start: Optional query parameter. First month to include, YYYY-MM.

        Returns:
            IndustrialProductionHistory: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "series_id", series_id, "single", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        return await self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/industrial-production/observations",
                {"country": country},
            ),
            _query,
            None,
            models.decode_IndustrialProductionHistory,
        )

    def industrial_production_history_iter(
        self,
        country: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        series_id: str | None = None,
        start: str | None = None,
    ) -> AsyncIterator[models.IndustrialObservation]:
        """Get Industrial Production History

        Monthly industrial production index, oldest first, from 2000-01.

        Stability: stable.

        Args:
            country: Required path parameter. Uppercase three-letter country code from the coverage list.
            cursor: Optional query parameter. The next_cursor from the previous page.
            end: Optional query parameter. Last month to include, YYYY-MM.
            limit: Optional query parameter. Maximum months per page.
            series_id: Optional query parameter. Leave out. Each country has one series.
            start: Optional query parameter. First month to include, YYYY-MM.

        Returns:
            AsyncIterator[IndustrialObservation]: Items yielded lazily across pages.
        """

        async def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.IndustrialObservation], str | None]:
            result = await self.industrial_production_history(
                country=country,
                cursor=next_cursor,
                end=end,
                limit=limit,
                series_id=series_id,
                start=start,
            )
            return [item for item in result.observations], result.next_cursor

        return iterate_async(page, cursor)

    async def inflation(
        self, country: str, *, period: str | None = None, version_id: str | None = None
    ) -> models.Inflation:
        """Get Inflation

        Latest headline inflation for a country, or one period with `period`.

        Stability: stable.

        Args:
            country: Required path parameter. Uppercase three-letter country code, for example USA.
            period: Optional query parameter. Period to read: YYYY-MM, or YYYY-QN for a country that publishes the series quarterly. Omit it for the latest period.
            version_id: Optional query parameter. Immutable publication version to read. Omit it for the current version.

        Returns:
            Inflation: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("period", period, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "version_id", version_id, "single", required=False, decimal=False
            )
        )
        return await self._transport.request(
            "GET",
            encode_path("/v1/economics/{country}/inflation", {"country": country}),
            _query,
            None,
            models.decode_Inflation,
        )

    async def inflation_calculator(
        self, country: str, *, amount: Decimal | str, from_: str, to: str | None = None
    ) -> models.InflationCalculator:
        """Get Inflation Calculator

        Stability: stable.

        Args:
            country: Required path parameter. ISO 3166 alpha-3 country code, for example DEU.
            amount: Required query parameter.
            from_: Required query parameter.
            to: Optional query parameter.

        Returns:
            InflationCalculator: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("amount", amount, "single", required=True, decimal=True)
        )
        _query.extend(
            encode_query("from", from_, "single", required=True, decimal=False)
        )
        _query.extend(encode_query("to", to, "single", required=False, decimal=False))
        return await self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/inflation/calculator", {"country": country}
            ),
            _query,
            None,
            models.decode_InflationCalculator,
        )

    async def inflation_expectations(
        self, country: str, *, measure: str
    ) -> models.InflationExpectation:
        """Latest expected inflation

        The newest figure of one measure of expected inflation in the United States: a breakeven rate between two Treasury yields or the five year, five year forward rate, both computed by Narwhal, or the median of the New York Fed's household survey. The answer names its source.

        Stability: stable.

        Args:
            country: Required path parameter. USA; any other country is not covered.
            measure: Required query parameter. `breakeven_5y` or `breakeven_10y`: the Treasury nominal par yield minus the Treasury par real yield, by day. `forward_5y5y`: expected inflation over the five years that start five years ahead, computed from the 5 and 10 year breakevens, by day. `survey_1y`, `survey_3y` or `survey_5y`: the median expected inflation rate one, three or five years ahead in the New York Fed survey, by month.

        Returns:
            InflationExpectation: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("measure", measure, "single", required=True, decimal=False)
        )
        return await self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/inflation-expectations", {"country": country}
            ),
            _query,
            None,
            models.decode_InflationExpectation,
        )

    async def inflation_expectations_history(
        self,
        country: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        measure: str,
        start: str | None = None,
    ) -> models.InflationExpectationHistory:
        """Expected inflation history

        The history of one measure of expected inflation in the United States, oldest first: breakeven and forward rates by day, survey medians by month. An empty page costs nothing.

        Stability: stable.

        Args:
            country: Required path parameter. USA; any other country is not covered.
            cursor: Optional query parameter. The next_cursor from the previous page.
            end: Optional query parameter. Last day to return, YYYY-MM-DD.
            limit: Optional query parameter. Most observations in one page.
            measure: Required query parameter. `breakeven_5y` or `breakeven_10y`: the Treasury nominal par yield minus the Treasury par real yield, by day. `forward_5y5y`: expected inflation over the five years that start five years ahead, computed from the 5 and 10 year breakevens, by day. `survey_1y`, `survey_3y` or `survey_5y`: the median expected inflation rate one, three or five years ahead in the New York Fed survey, by month.
            start: Optional query parameter. First day to return, YYYY-MM-DD. A survey month is returned when it is the month of this day or later.

        Returns:
            InflationExpectationHistory: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("measure", measure, "single", required=True, decimal=False)
        )
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        return await self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/inflation-expectations/observations",
                {"country": country},
            ),
            _query,
            None,
            models.decode_InflationExpectationHistory,
        )

    def inflation_expectations_history_iter(
        self,
        country: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        measure: str,
        start: str | None = None,
    ) -> AsyncIterator[models.InflationExpectationPoint]:
        """Expected inflation history

        The history of one measure of expected inflation in the United States, oldest first: breakeven and forward rates by day, survey medians by month. An empty page costs nothing.

        Stability: stable.

        Args:
            country: Required path parameter. USA; any other country is not covered.
            cursor: Optional query parameter. The next_cursor from the previous page.
            end: Optional query parameter. Last day to return, YYYY-MM-DD.
            limit: Optional query parameter. Most observations in one page.
            measure: Required query parameter. `breakeven_5y` or `breakeven_10y`: the Treasury nominal par yield minus the Treasury par real yield, by day. `forward_5y5y`: expected inflation over the five years that start five years ahead, computed from the 5 and 10 year breakevens, by day. `survey_1y`, `survey_3y` or `survey_5y`: the median expected inflation rate one, three or five years ahead in the New York Fed survey, by month.
            start: Optional query parameter. First day to return, YYYY-MM-DD. A survey month is returned when it is the month of this day or later.

        Returns:
            AsyncIterator[InflationExpectationPoint]: Items yielded lazily across pages.
        """

        async def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.InflationExpectationPoint], str | None]:
            result = await self.inflation_expectations_history(
                country=country,
                cursor=next_cursor,
                end=end,
                limit=limit,
                measure=measure,
                start=start,
            )
            return [item for item in result.observations], result.next_cursor

        return iterate_async(page, cursor)

    async def inflation_history(
        self,
        country: str,
        *,
        as_of: str | None = None,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        start: str | None = None,
        version: str | None = None,
    ) -> models.InflationHistory:
        """Get Inflation History

        The headline inflation by period, oldest first.

        Stability: stable.

        Args:
            country: Required path parameter. Uppercase three-letter country code, for example USA.
            as_of: Optional query parameter. The series as published up to the end of this UTC day.
            cursor: Optional query parameter. The next_cursor from the previous page.
            end: Optional query parameter. Last period to include: YYYY, YYYY-MM or YYYY-QN.
            limit: Optional query parameter. Maximum periods per page.
            start: Optional query parameter. First period to include: YYYY, YYYY-MM or YYYY-QN.
            version: Optional query parameter. first_reported: the first value stored per period.

        Returns:
            InflationHistory: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("as_of", as_of, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("version", version, "single", required=False, decimal=False)
        )
        return await self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/inflation/observations", {"country": country}
            ),
            _query,
            None,
            models.decode_InflationHistory,
        )

    def inflation_history_iter(
        self,
        country: str,
        *,
        as_of: str | None = None,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        start: str | None = None,
        version: str | None = None,
    ) -> AsyncIterator[models.InflationHistoryObservation]:
        """Get Inflation History

        The headline inflation by period, oldest first.

        Stability: stable.

        Args:
            country: Required path parameter. Uppercase three-letter country code, for example USA.
            as_of: Optional query parameter. The series as published up to the end of this UTC day.
            cursor: Optional query parameter. The next_cursor from the previous page.
            end: Optional query parameter. Last period to include: YYYY, YYYY-MM or YYYY-QN.
            limit: Optional query parameter. Maximum periods per page.
            start: Optional query parameter. First period to include: YYYY, YYYY-MM or YYYY-QN.
            version: Optional query parameter. first_reported: the first value stored per period.

        Returns:
            AsyncIterator[InflationHistoryObservation]: Items yielded lazily across pages.
        """

        async def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.InflationHistoryObservation], str | None]:
            result = await self.inflation_history(
                country=country,
                as_of=as_of,
                cursor=next_cursor,
                end=end,
                limit=limit,
                start=start,
                version=version,
            )
            return [item for item in result.observations], result.next_cursor

        return iterate_async(page, cursor)

    async def job_vacancies(self, country: str) -> models.JobVacancies:
        """Get Job Vacancies

        Stability: stable.

        Args:
            country: Required path parameter. ISO 3166 alpha-3 country code, for example DEU.

        Returns:
            JobVacancies: Decoded response with header metadata.
        """
        _query: Query = []
        return await self._transport.request(
            "GET",
            encode_path("/v1/economics/{country}/job-vacancies", {"country": country}),
            _query,
            None,
            models.decode_JobVacancies,
        )

    async def job_vacancies_history(
        self,
        country: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        start: str | None = None,
    ) -> models.JobVacanciesHistory:
        """Get Job Vacancies History

        Stability: stable.

        Args:
            country: Required path parameter. ISO 3166 alpha-3 country code, for example DEU.
            cursor: Optional query parameter.
            end: Optional query parameter.
            limit: Optional query parameter.
            start: Optional query parameter.

        Returns:
            JobVacanciesHistory: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        return await self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/job-vacancies/observations",
                {"country": country},
            ),
            _query,
            None,
            models.decode_JobVacanciesHistory,
        )

    def job_vacancies_history_iter(
        self,
        country: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        start: str | None = None,
    ) -> AsyncIterator[models.JobVacanciesObservation]:
        """Get Job Vacancies History

        Stability: stable.

        Args:
            country: Required path parameter. ISO 3166 alpha-3 country code, for example DEU.
            cursor: Optional query parameter.
            end: Optional query parameter.
            limit: Optional query parameter.
            start: Optional query parameter.

        Returns:
            AsyncIterator[JobVacanciesObservation]: Items yielded lazily across pages.
        """

        async def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.JobVacanciesObservation], str | None]:
            result = await self.job_vacancies_history(
                country=country, cursor=next_cursor, end=end, limit=limit, start=start
            )
            return [item for item in result.observations], result.next_cursor

        return iterate_async(page, cursor)

    async def labour_costs(self, country: str) -> models.LabourCosts:
        """Get Labour Costs

        Stability: stable.

        Args:
            country: Required path parameter. ISO 3166 alpha-3 country code, for example DEU.

        Returns:
            LabourCosts: Decoded response with header metadata.
        """
        _query: Query = []
        return await self._transport.request(
            "GET",
            encode_path("/v1/economics/{country}/labour-costs", {"country": country}),
            _query,
            None,
            models.decode_LabourCosts,
        )

    async def labour_costs_history(
        self,
        country: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        start: str | None = None,
    ) -> models.LabourCostsHistory:
        """Get Labour Costs History

        Stability: stable.

        Args:
            country: Required path parameter. ISO 3166 alpha-3 country code, for example DEU.
            cursor: Optional query parameter.
            end: Optional query parameter.
            limit: Optional query parameter.
            start: Optional query parameter.

        Returns:
            LabourCostsHistory: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        return await self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/labour-costs/observations",
                {"country": country},
            ),
            _query,
            None,
            models.decode_LabourCostsHistory,
        )

    def labour_costs_history_iter(
        self,
        country: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        start: str | None = None,
    ) -> AsyncIterator[models.LabourCostsObservation]:
        """Get Labour Costs History

        Stability: stable.

        Args:
            country: Required path parameter. ISO 3166 alpha-3 country code, for example DEU.
            cursor: Optional query parameter.
            end: Optional query parameter.
            limit: Optional query parameter.
            start: Optional query parameter.

        Returns:
            AsyncIterator[LabourCostsObservation]: Items yielded lazily across pages.
        """

        async def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.LabourCostsObservation], str | None]:
            result = await self.labour_costs_history(
                country=country, cursor=next_cursor, end=end, limit=limit, start=start
            )
            return [item for item in result.observations], result.next_cursor

        return iterate_async(page, cursor)

    async def labour_force_participation(
        self, country: str, *, period: str | None = None, version_id: str | None = None
    ) -> models.LabourForceParticipation:
        """Get Labour Force Participation

        Latest labour-force participation rate for a country, or one period with `period`.

        Stability: stable.

        Args:
            country: Required path parameter. Uppercase three-letter country code, for example USA.
            period: Optional query parameter. Period to read: YYYY-MM, or YYYY-QN for a country that publishes the series quarterly. Omit it for the latest period.
            version_id: Optional query parameter. Immutable publication version to read. Omit it for the current version.

        Returns:
            LabourForceParticipation: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("period", period, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "version_id", version_id, "single", required=False, decimal=False
            )
        )
        return await self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/labour-force-participation",
                {"country": country},
            ),
            _query,
            None,
            models.decode_LabourForceParticipation,
        )

    async def labour_force_participation_history(
        self,
        country: str,
        *,
        as_of: str | None = None,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        start: str | None = None,
        version: str | None = None,
    ) -> models.RateHistory:
        """Get Labour Force Participation History

        The labour-force participation rate by period, oldest first.

        Stability: stable.

        Args:
            country: Required path parameter. Uppercase three-letter country code, for example USA.
            as_of: Optional query parameter. The series as published up to the end of this UTC day.
            cursor: Optional query parameter. The next_cursor from the previous page.
            end: Optional query parameter. Last period to include: YYYY, YYYY-MM or YYYY-QN.
            limit: Optional query parameter. Maximum periods per page.
            start: Optional query parameter. First period to include: YYYY, YYYY-MM or YYYY-QN.
            version: Optional query parameter. first_reported: the first value stored per period.

        Returns:
            RateHistory: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("as_of", as_of, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("version", version, "single", required=False, decimal=False)
        )
        return await self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/labour-force-participation/observations",
                {"country": country},
            ),
            _query,
            None,
            models.decode_RateHistory,
        )

    def labour_force_participation_history_iter(
        self,
        country: str,
        *,
        as_of: str | None = None,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        start: str | None = None,
        version: str | None = None,
    ) -> AsyncIterator[models.RateHistoryObservation]:
        """Get Labour Force Participation History

        The labour-force participation rate by period, oldest first.

        Stability: stable.

        Args:
            country: Required path parameter. Uppercase three-letter country code, for example USA.
            as_of: Optional query parameter. The series as published up to the end of this UTC day.
            cursor: Optional query parameter. The next_cursor from the previous page.
            end: Optional query parameter. Last period to include: YYYY, YYYY-MM or YYYY-QN.
            limit: Optional query parameter. Maximum periods per page.
            start: Optional query parameter. First period to include: YYYY, YYYY-MM or YYYY-QN.
            version: Optional query parameter. first_reported: the first value stored per period.

        Returns:
            AsyncIterator[RateHistoryObservation]: Items yielded lazily across pages.
        """

        async def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.RateHistoryObservation], str | None]:
            result = await self.labour_force_participation_history(
                country=country,
                as_of=as_of,
                cursor=next_cursor,
                end=end,
                limit=limit,
                start=start,
                version=version,
            )
            return [item for item in result.observations], result.next_cursor

        return iterate_async(page, cursor)

    async def money_supply(
        self, country: str, *, period: str | None = None, series_id: str | None = None
    ) -> models.MoneySupplyLatest:
        """Get Money Supply

        Latest monthly money supply for a country, or one month with `period`: broad money, the stock at month end, in whole units of the national currency, not seasonally adjusted. The International Monetary Fund distributes the series and `source` names the original publisher. The data is free from the IMF. Source: International Monetary Fund, Monetary and Financial Statistics (MFS), Monetary Aggregates.

        Stability: stable.

        Args:
            country: Required path parameter. Uppercase three-letter country code from the coverage list.
            period: Optional query parameter. Month to read, YYYY-MM. Omit it for the latest month.
            series_id: Optional query parameter. Leave out. Each country has one series.

        Returns:
            MoneySupplyLatest: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("period", period, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "series_id", series_id, "single", required=False, decimal=False
            )
        )
        return await self._transport.request(
            "GET",
            encode_path("/v1/economics/{country}/money-supply", {"country": country}),
            _query,
            None,
            models.decode_MoneySupplyLatest,
        )

    async def money_supply_history(
        self,
        country: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        series_id: str | None = None,
        start: str | None = None,
    ) -> models.MoneySupplyHistory:
        """Get Money Supply History

        Monthly money supply, oldest first: broad money, the stock at month end, in whole units of the national currency, not seasonally adjusted. The International Monetary Fund distributes the series and `source` names the original publisher. The data is free from the IMF. Source: International Monetary Fund, Monetary and Financial Statistics (MFS), Monetary Aggregates.

        Stability: stable.

        Args:
            country: Required path parameter. Uppercase three-letter country code from the coverage list.
            cursor: Optional query parameter. The next_cursor from the previous page.
            end: Optional query parameter. Last month to include, YYYY-MM.
            limit: Optional query parameter. Maximum periods per page.
            series_id: Optional query parameter. Leave out. Each country has one series.
            start: Optional query parameter. First month to include, YYYY-MM.

        Returns:
            MoneySupplyHistory: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "series_id", series_id, "single", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        return await self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/money-supply/observations",
                {"country": country},
            ),
            _query,
            None,
            models.decode_MoneySupplyHistory,
        )

    def money_supply_history_iter(
        self,
        country: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        series_id: str | None = None,
        start: str | None = None,
    ) -> AsyncIterator[models.DepthObservation]:
        """Get Money Supply History

        Monthly money supply, oldest first: broad money, the stock at month end, in whole units of the national currency, not seasonally adjusted. The International Monetary Fund distributes the series and `source` names the original publisher. The data is free from the IMF. Source: International Monetary Fund, Monetary and Financial Statistics (MFS), Monetary Aggregates.

        Stability: stable.

        Args:
            country: Required path parameter. Uppercase three-letter country code from the coverage list.
            cursor: Optional query parameter. The next_cursor from the previous page.
            end: Optional query parameter. Last month to include, YYYY-MM.
            limit: Optional query parameter. Maximum periods per page.
            series_id: Optional query parameter. Leave out. Each country has one series.
            start: Optional query parameter. First month to include, YYYY-MM.

        Returns:
            AsyncIterator[DepthObservation]: Items yielded lazily across pages.
        """

        async def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.DepthObservation], str | None]:
            result = await self.money_supply_history(
                country=country,
                cursor=next_cursor,
                end=end,
                limit=limit,
                series_id=series_id,
                start=start,
            )
            return [item for item in result.observations], result.next_cursor

        return iterate_async(page, cursor)

    async def policy_rate(
        self, country: str, *, date: str | None = None
    ) -> models.PolicyRate:
        """Get Policy Rate

        Stability: stable.

        Args:
            country: Required path parameter. Use an uppercase ISO alpha-3 code for `country`.
            date: Optional query parameter.

        Returns:
            PolicyRate: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("date", date, "single", required=False, decimal=False)
        )
        return await self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/central-bank/policy-rate", {"country": country}
            ),
            _query,
            None,
            models.decode_PolicyRate,
        )

    async def policy_rate_history(
        self,
        country: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        start: str | None = None,
    ) -> models.PolicyRateHistoryResponse:
        """Get Policy Rate History

        Stability: stable.

        Args:
            country: Required path parameter. Use an uppercase ISO alpha-3 code for `country`.
            cursor: Optional query parameter.
            end: Optional query parameter.
            limit: Optional query parameter.
            start: Optional query parameter.

        Returns:
            PolicyRateHistoryResponse: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        return await self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/central-bank/policy-rate/history",
                {"country": country},
            ),
            _query,
            None,
            models.decode_PolicyRateHistoryResponse,
        )

    def policy_rate_history_iter(
        self,
        country: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        start: str | None = None,
    ) -> AsyncIterator[models.PolicyRateObservation]:
        """Get Policy Rate History

        Stability: stable.

        Args:
            country: Required path parameter. Use an uppercase ISO alpha-3 code for `country`.
            cursor: Optional query parameter.
            end: Optional query parameter.
            limit: Optional query parameter.
            start: Optional query parameter.

        Returns:
            AsyncIterator[PolicyRateObservation]: Items yielded lazily across pages.
        """

        async def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.PolicyRateObservation], str | None]:
            result = await self.policy_rate_history(
                country=country, cursor=next_cursor, end=end, limit=limit, start=start
            )
            return [item for item in result.observations], result.next_cursor

        return iterate_async(page, cursor)

    async def population_history(
        self,
        country: str,
        *,
        as_of: str | None = None,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        start: str | None = None,
        version: str | None = None,
    ) -> models.PopulationHistory:
        """Get Population History

        Total population by year, oldest first: mid-year estimates in persons, from 1960.

        Stability: stable.

        Args:
            country: Required path parameter. Uppercase three-letter country code, for example USA.
            as_of: Optional query parameter. The series as published up to the end of this UTC day.
            cursor: Optional query parameter. The next_cursor from the previous page.
            end: Optional query parameter. Last period to include: YYYY, YYYY-MM or YYYY-QN.
            limit: Optional query parameter. Maximum periods per page.
            start: Optional query parameter. First period to include: YYYY, YYYY-MM or YYYY-QN.
            version: Optional query parameter. first_reported: the first value stored per period.

        Returns:
            PopulationHistory: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("as_of", as_of, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("version", version, "single", required=False, decimal=False)
        )
        return await self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/population/observations", {"country": country}
            ),
            _query,
            None,
            models.decode_PopulationHistory,
        )

    def population_history_iter(
        self,
        country: str,
        *,
        as_of: str | None = None,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        start: str | None = None,
        version: str | None = None,
    ) -> AsyncIterator[models.PopulationHistoryObservation]:
        """Get Population History

        Total population by year, oldest first: mid-year estimates in persons, from 1960.

        Stability: stable.

        Args:
            country: Required path parameter. Uppercase three-letter country code, for example USA.
            as_of: Optional query parameter. The series as published up to the end of this UTC day.
            cursor: Optional query parameter. The next_cursor from the previous page.
            end: Optional query parameter. Last period to include: YYYY, YYYY-MM or YYYY-QN.
            limit: Optional query parameter. Maximum periods per page.
            start: Optional query parameter. First period to include: YYYY, YYYY-MM or YYYY-QN.
            version: Optional query parameter. first_reported: the first value stored per period.

        Returns:
            AsyncIterator[PopulationHistoryObservation]: Items yielded lazily across pages.
        """

        async def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.PopulationHistoryObservation], str | None]:
            result = await self.population_history(
                country=country,
                as_of=as_of,
                cursor=next_cursor,
                end=end,
                limit=limit,
                start=start,
                version=version,
            )
            return [item for item in result.observations], result.next_cursor

        return iterate_async(page, cursor)

    async def producer_prices(
        self, country: str, *, period: str | None = None, series_id: str | None = None
    ) -> models.ProducerPricesLatest:
        """Get Producer Prices

        Latest monthly producer price index for a country, or one month with `period`.

        Stability: stable.

        Args:
            country: Required path parameter. Uppercase three-letter country code from the coverage list.
            period: Optional query parameter. Month to read, YYYY-MM. Omit it for the latest month.
            series_id: Optional query parameter. Leave out. Each country has one series.

        Returns:
            ProducerPricesLatest: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("period", period, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "series_id", series_id, "single", required=False, decimal=False
            )
        )
        return await self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/producer-prices", {"country": country}
            ),
            _query,
            None,
            models.decode_ProducerPricesLatest,
        )

    async def producer_prices_history(
        self,
        country: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        series_id: str | None = None,
        start: str | None = None,
    ) -> models.ProducerPricesHistory:
        """Get Producer Prices History

        Monthly producer price index, oldest first.

        Stability: stable.

        Args:
            country: Required path parameter. Uppercase three-letter country code from the coverage list.
            cursor: Optional query parameter. The next_cursor from the previous page.
            end: Optional query parameter. Last month to include, YYYY-MM.
            limit: Optional query parameter. Maximum months per page.
            series_id: Optional query parameter. Leave out. Each country has one series.
            start: Optional query parameter. First month to include, YYYY-MM.

        Returns:
            ProducerPricesHistory: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "series_id", series_id, "single", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        return await self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/producer-prices/observations",
                {"country": country},
            ),
            _query,
            None,
            models.decode_ProducerPricesHistory,
        )

    def producer_prices_history_iter(
        self,
        country: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        series_id: str | None = None,
        start: str | None = None,
    ) -> AsyncIterator[models.IndustrialObservation]:
        """Get Producer Prices History

        Monthly producer price index, oldest first.

        Stability: stable.

        Args:
            country: Required path parameter. Uppercase three-letter country code from the coverage list.
            cursor: Optional query parameter. The next_cursor from the previous page.
            end: Optional query parameter. Last month to include, YYYY-MM.
            limit: Optional query parameter. Maximum months per page.
            series_id: Optional query parameter. Leave out. Each country has one series.
            start: Optional query parameter. First month to include, YYYY-MM.

        Returns:
            AsyncIterator[IndustrialObservation]: Items yielded lazily across pages.
        """

        async def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.IndustrialObservation], str | None]:
            result = await self.producer_prices_history(
                country=country,
                cursor=next_cursor,
                end=end,
                limit=limit,
                series_id=series_id,
                start=start,
            )
            return [item for item in result.observations], result.next_cursor

        return iterate_async(page, cursor)

    async def property_prices(
        self, country: str, *, period: str | None = None, series_id: str | None = None
    ) -> models.PropertyPricesLatest:
        """Get Property Prices

        Latest quarterly house price index for a country, or one quarter with `period`. The index level by default; the quarter on quarter or year on year change, calculated by Narwhal from the index, with `series_id`.

        Stability: stable.

        Args:
            country: Required path parameter. Uppercase three-letter country code from the coverage list.
            period: Optional query parameter. Quarter to read, YYYY-Qn, for example 2026-Q2. Omit it for the latest quarter.
            series_id: Optional query parameter. Leave out for the index level. Pass a rate series id to read the quarter on quarter or year on year change. Find it with GET /v1/economics/{country}/series?family=property-prices: the series with unit percent.

        Returns:
            PropertyPricesLatest: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("period", period, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "series_id", series_id, "single", required=False, decimal=False
            )
        )
        return await self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/property-prices", {"country": country}
            ),
            _query,
            None,
            models.decode_PropertyPricesLatest,
        )

    async def property_prices_history(
        self,
        country: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        series_id: str | None = None,
        start: str | None = None,
    ) -> models.PropertyPricesHistory:
        """Get Property Prices History

        Quarterly house price index, oldest first. The index level by default; the quarter on quarter or year on year change, calculated by Narwhal from the index, with `series_id`.

        Stability: stable.

        Args:
            country: Required path parameter. Uppercase three-letter country code from the coverage list.
            cursor: Optional query parameter. The next_cursor from the previous page.
            end: Optional query parameter. Last quarter to include, YYYY-Qn.
            limit: Optional query parameter. Maximum quarters per page.
            series_id: Optional query parameter. Leave out for the index level. Pass a rate series id to read the quarter on quarter or year on year change. Find it with GET /v1/economics/{country}/series?family=property-prices: the series with unit percent.
            start: Optional query parameter. First quarter to include, YYYY-Qn.

        Returns:
            PropertyPricesHistory: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "series_id", series_id, "single", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        return await self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/property-prices/observations",
                {"country": country},
            ),
            _query,
            None,
            models.decode_PropertyPricesHistory,
        )

    def property_prices_history_iter(
        self,
        country: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        series_id: str | None = None,
        start: str | None = None,
    ) -> AsyncIterator[models.SignedDepthObservation]:
        """Get Property Prices History

        Quarterly house price index, oldest first. The index level by default; the quarter on quarter or year on year change, calculated by Narwhal from the index, with `series_id`.

        Stability: stable.

        Args:
            country: Required path parameter. Uppercase three-letter country code from the coverage list.
            cursor: Optional query parameter. The next_cursor from the previous page.
            end: Optional query parameter. Last quarter to include, YYYY-Qn.
            limit: Optional query parameter. Maximum quarters per page.
            series_id: Optional query parameter. Leave out for the index level. Pass a rate series id to read the quarter on quarter or year on year change. Find it with GET /v1/economics/{country}/series?family=property-prices: the series with unit percent.
            start: Optional query parameter. First quarter to include, YYYY-Qn.

        Returns:
            AsyncIterator[SignedDepthObservation]: Items yielded lazily across pages.
        """

        async def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.SignedDepthObservation], str | None]:
            result = await self.property_prices_history(
                country=country,
                cursor=next_cursor,
                end=end,
                limit=limit,
                series_id=series_id,
                start=start,
            )
            return [item for item in result.observations], result.next_cursor

        return iterate_async(page, cursor)

    async def rate_decisions(
        self,
        country: str,
        *,
        end: str | None = None,
        limit: int | None = None,
        start: str | None = None,
    ) -> models.RateDecisions:
        """Central bank rate decisions

        What the country's central bank decided at each meeting, newest first, holds included. This is not the rate in force: for that, use policy-rate. `action` is null when the bank's page did not state the move; null is not a hold. A member of a union (euro area, WAEMU, CEMAC, ECCU, CBCS, IEOM) gets the union's decision with `from_union` set. `coverage` says why a country has no decisions: it follows another country, its bank sets no policy rate, or we have no trusted source yet. Every economy we track gets a 200 with an empty `decisions` list in those cases; a country we do not track is not found.

        Stability: stable.

        Args:
            country: Required path parameter. An uppercase ISO 3166-1 alpha-3 country code, or the id of a union: `EMU`, `WAEMU`, `CEMAC`, `ECCU`, `CBCS` or `IEOM`. `EA20` is another name for `EMU`, and the response then shows `EMU`. A member of a union gets the union's decisions, see Union members.
            end: Optional query parameter.
            limit: Optional query parameter.
            start: Optional query parameter.

        Returns:
            RateDecisions: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        return await self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/central-bank/decisions", {"country": country}
            ),
            _query,
            None,
            models.decode_RateDecisions,
        )

    async def real_gdp(
        self, country: str, *, period: str | None = None, series_id: str | None = None
    ) -> models.RealGdpLatest:
        """Get Depth Latest

        Stability: stable.

        Args:
            country: Required path parameter.
            period: Optional query parameter.
            series_id: Optional query parameter.

        Returns:
            RealGdpLatest: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("period", period, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "series_id", series_id, "single", required=False, decimal=False
            )
        )
        return await self._transport.request(
            "GET",
            encode_path("/v1/economics/{country}/real-gdp", {"country": country}),
            _query,
            None,
            models.decode_RealGdpLatest,
        )

    async def real_gdp_history(
        self,
        country: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        series_id: str | None = None,
        start: str | None = None,
    ) -> models.RealGdpHistory:
        """Get Depth History

        Stability: stable.

        Args:
            country: Required path parameter.
            cursor: Optional query parameter.
            end: Optional query parameter.
            limit: Optional query parameter.
            series_id: Optional query parameter.
            start: Optional query parameter.

        Returns:
            RealGdpHistory: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "series_id", series_id, "single", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        return await self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/real-gdp/observations", {"country": country}
            ),
            _query,
            None,
            models.decode_RealGdpHistory,
        )

    def real_gdp_history_iter(
        self,
        country: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        series_id: str | None = None,
        start: str | None = None,
    ) -> AsyncIterator[models.DepthObservation]:
        """Get Depth History

        Stability: stable.

        Args:
            country: Required path parameter.
            cursor: Optional query parameter.
            end: Optional query parameter.
            limit: Optional query parameter.
            series_id: Optional query parameter.
            start: Optional query parameter.

        Returns:
            AsyncIterator[DepthObservation]: Items yielded lazily across pages.
        """

        async def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.DepthObservation], str | None]:
            result = await self.real_gdp_history(
                country=country,
                cursor=next_cursor,
                end=end,
                limit=limit,
                series_id=series_id,
                start=start,
            )
            return [item for item in result.observations], result.next_cursor

        return iterate_async(page, cursor)

    async def reference_rates(self, country: str) -> models.ReferenceRates:
        """Get Reference Rates

        Stability: stable.

        Args:
            country: Required path parameter. ISO 3166 alpha-3 country code, or EMU for the euro area, for example USA.

        Returns:
            ReferenceRates: Decoded response with header metadata.
        """
        _query: Query = []
        return await self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/reference-rates", {"country": country}
            ),
            _query,
            None,
            models.decode_ReferenceRates,
        )

    async def regional_cpi(
        self, country: str, region: str, *, period: str | None = None
    ) -> models.RegionalCpi:
        """Get Regional CPI

        Latest headline consumer price index of one Malaysian state or federal territory. The United States has no regional CPI (404). `index_base` names the base, for example 2010=100. Only the latest period is available for now: omit `period` or send exactly the latest, an earlier one is 404.

        Stability: stable.

        Args:
            country: Required path parameter. Uppercase three-letter country code. MYS is the only country with a regional CPI.
            region: Required path parameter. Uppercase ISO 3166-2 region code that belongs to `country`, for example MY-10 (Selangor) or US-CA (California).
            period: Optional query parameter. Period to read: YYYY-MM. Omit it for the latest period.

        Returns:
            RegionalCpi: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("period", period, "single", required=False, decimal=False)
        )
        return await self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/regions/{region}/cpi",
                {"country": country, "region": region},
            ),
            _query,
            None,
            models.decode_RegionalCpi,
        )

    async def regional_gdp(
        self, country: str, region: str, *, period: str | None = None
    ) -> models.RegionalGdp:
        """Get Regional GDP

        Latest GDP of one Malaysian state or federal territory (annual, constant 2015 prices, MYR) or one US state or DC (quarterly, current prices, seasonally adjusted at annual rates, USD). Putrajaya (MY-16) has no GDP of its own: DOSM counts it inside Kuala Lumpur (MY-14), so it is 404. Only the latest period is available for now: omit `period` or send exactly the latest, an earlier one is 404.

        Stability: stable.

        Args:
            country: Required path parameter. Uppercase three-letter country code: MYS or USA.
            region: Required path parameter. Uppercase ISO 3166-2 region code that belongs to `country`, for example MY-10 (Selangor) or US-CA (California).
            period: Optional query parameter. Period to read: YYYY for Malaysia, YYYY-QN for the United States. Omit it for the latest period.

        Returns:
            RegionalGdp: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("period", period, "single", required=False, decimal=False)
        )
        return await self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/regions/{region}/gdp",
                {"country": country, "region": region},
            ),
            _query,
            None,
            models.decode_RegionalGdp,
        )

    async def get_release(
        self, release_id: str, *, version_id: str | None = None
    ) -> models.EconomicReleaseDetail:
        """Get Economic Release

        One release calendar entry by release ID.

        Stability: stable.

        Args:
            release_id: Required path parameter. Release ID (UUID).
            version_id: Optional query parameter. Immutable release version to read. Omit it for the current one.

        Returns:
            EconomicReleaseDetail: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query(
                "version_id", version_id, "single", required=False, decimal=False
            )
        )
        return await self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/calendar/{release_id}", {"release_id": release_id}
            ),
            _query,
            None,
            models.decode_EconomicReleaseDetail,
        )

    async def remittances(self, country: str) -> models.CapitalFlow:
        """Get Remittances

        Stability: stable.

        Args:
            country: Required path parameter. ISO 3166 alpha-3 country code, for example DEU.

        Returns:
            CapitalFlow: Decoded response with header metadata.
        """
        _query: Query = []
        return await self._transport.request(
            "GET",
            encode_path("/v1/economics/{country}/remittances", {"country": country}),
            _query,
            None,
            models.decode_CapitalFlow,
        )

    async def remittances_history(
        self, country: str, *, end: str | None = None, start: str | None = None
    ) -> models.CapitalFlowHistory:
        """Get Remittances History

        Stability: stable.

        Args:
            country: Required path parameter. ISO 3166 alpha-3 country code, for example DEU.
            end: Optional query parameter.
            start: Optional query parameter.

        Returns:
            CapitalFlowHistory: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        return await self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/remittances/observations", {"country": country}
            ),
            _query,
            None,
            models.decode_CapitalFlowHistory,
        )

    async def retail_sales(
        self, country: str, *, period: str | None = None, series_id: str | None = None
    ) -> models.RetailSalesLatest:
        """Get Retail Sales

        Latest monthly retail sales volume index for a country, or one month with `period`.

        Stability: stable.

        Args:
            country: Required path parameter. Uppercase three-letter country code from the coverage list.
            period: Optional query parameter. Month to read, YYYY-MM. Omit it for the latest month.
            series_id: Optional query parameter. Leave out. Each country has one series.

        Returns:
            RetailSalesLatest: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("period", period, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "series_id", series_id, "single", required=False, decimal=False
            )
        )
        return await self._transport.request(
            "GET",
            encode_path("/v1/economics/{country}/retail-sales", {"country": country}),
            _query,
            None,
            models.decode_RetailSalesLatest,
        )

    async def retail_sales_history(
        self,
        country: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        series_id: str | None = None,
        start: str | None = None,
    ) -> models.RetailSalesHistory:
        """Get Retail Sales History

        Monthly retail sales volume index, oldest first.

        Stability: stable.

        Args:
            country: Required path parameter. Uppercase three-letter country code from the coverage list.
            cursor: Optional query parameter. The next_cursor from the previous page.
            end: Optional query parameter. Last month to include, YYYY-MM.
            limit: Optional query parameter. Maximum months per page.
            series_id: Optional query parameter. Leave out. Each country has one series.
            start: Optional query parameter. First month to include, YYYY-MM.

        Returns:
            RetailSalesHistory: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "series_id", series_id, "single", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        return await self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/retail-sales/observations",
                {"country": country},
            ),
            _query,
            None,
            models.decode_RetailSalesHistory,
        )

    def retail_sales_history_iter(
        self,
        country: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        series_id: str | None = None,
        start: str | None = None,
    ) -> AsyncIterator[models.RetailObservation]:
        """Get Retail Sales History

        Monthly retail sales volume index, oldest first.

        Stability: stable.

        Args:
            country: Required path parameter. Uppercase three-letter country code from the coverage list.
            cursor: Optional query parameter. The next_cursor from the previous page.
            end: Optional query parameter. Last month to include, YYYY-MM.
            limit: Optional query parameter. Maximum months per page.
            series_id: Optional query parameter. Leave out. Each country has one series.
            start: Optional query parameter. First month to include, YYYY-MM.

        Returns:
            AsyncIterator[RetailObservation]: Items yielded lazily across pages.
        """

        async def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.RetailObservation], str | None]:
            result = await self.retail_sales_history(
                country=country,
                cursor=next_cursor,
                end=end,
                limit=limit,
                series_id=series_id,
                start=start,
            )
            return [item for item in result.observations], result.next_cursor

        return iterate_async(page, cursor)

    async def tax_rates(self, country: str) -> models.TaxRates:
        """A country's headline tax rates

        The corporate income tax, VAT and top personal income tax rate of one country, each with its year and source. A rate we do not hold is null.

        Stability: stable.

        Args:
            country: Required path parameter. ISO 3166 alpha-3 country code, for example DEU.

        Returns:
            TaxRates: Decoded response with header metadata.
        """
        _query: Query = []
        return await self._transport.request(
            "GET",
            encode_path("/v1/economics/{country}/tax-rates", {"country": country}),
            _query,
            None,
            models.decode_TaxRates,
        )

    async def trade(
        self, country: str, *, period: str | None = None, version_id: str | None = None
    ) -> models.TradeSummary:
        """Get Trade

        Latest merchandise trade for a country, or one period with `period`.

        Stability: stable.

        Args:
            country: Required path parameter. Uppercase three-letter country code, for example USA.
            period: Optional query parameter. Period to read: YYYY or YYYY-MM. Omit it for the latest period.
            version_id: Optional query parameter. Immutable publication version to read. Omit it for the current version.

        Returns:
            TradeSummary: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("period", period, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "version_id", version_id, "single", required=False, decimal=False
            )
        )
        return await self._transport.request(
            "GET",
            encode_path("/v1/economics/{country}/trade", {"country": country}),
            _query,
            None,
            models.decode_TradeSummary,
        )

    async def trade_history(
        self,
        country: str,
        *,
        as_of: str | None = None,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        start: str | None = None,
        version: str | None = None,
    ) -> models.TradeHistory:
        """Get Trade History

        The merchandise trade by period, oldest first.

        Stability: stable.

        Args:
            country: Required path parameter. Uppercase three-letter country code, for example USA.
            as_of: Optional query parameter. The series as published up to the end of this UTC day.
            cursor: Optional query parameter. The next_cursor from the previous page.
            end: Optional query parameter. Last period to include: YYYY, YYYY-MM or YYYY-QN.
            limit: Optional query parameter. Maximum periods per page.
            start: Optional query parameter. First period to include: YYYY, YYYY-MM or YYYY-QN.
            version: Optional query parameter. first_reported: the first value stored per period.

        Returns:
            TradeHistory: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("as_of", as_of, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("version", version, "single", required=False, decimal=False)
        )
        return await self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/trade/observations", {"country": country}
            ),
            _query,
            None,
            models.decode_TradeHistory,
        )

    def trade_history_iter(
        self,
        country: str,
        *,
        as_of: str | None = None,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        start: str | None = None,
        version: str | None = None,
    ) -> AsyncIterator[models.TradeHistoryObservation]:
        """Get Trade History

        The merchandise trade by period, oldest first.

        Stability: stable.

        Args:
            country: Required path parameter. Uppercase three-letter country code, for example USA.
            as_of: Optional query parameter. The series as published up to the end of this UTC day.
            cursor: Optional query parameter. The next_cursor from the previous page.
            end: Optional query parameter. Last period to include: YYYY, YYYY-MM or YYYY-QN.
            limit: Optional query parameter. Maximum periods per page.
            start: Optional query parameter. First period to include: YYYY, YYYY-MM or YYYY-QN.
            version: Optional query parameter. first_reported: the first value stored per period.

        Returns:
            AsyncIterator[TradeHistoryObservation]: Items yielded lazily across pages.
        """

        async def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.TradeHistoryObservation], str | None]:
            result = await self.trade_history(
                country=country,
                as_of=as_of,
                cursor=next_cursor,
                end=end,
                limit=limit,
                start=start,
                version=version,
            )
            return [item for item in result.observations], result.next_cursor

        return iterate_async(page, cursor)

    async def trade_prices(self, country: str) -> models.TradePrices:
        """Get Trade Prices

        Stability: stable.

        Args:
            country: Required path parameter. ISO 3166 alpha-3 country code, for example DEU.

        Returns:
            TradePrices: Decoded response with header metadata.
        """
        _query: Query = []
        return await self._transport.request(
            "GET",
            encode_path("/v1/economics/{country}/trade-prices", {"country": country}),
            _query,
            None,
            models.decode_TradePrices,
        )

    async def trade_prices_history(
        self,
        country: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        start: str | None = None,
    ) -> models.TradePricesHistory:
        """Get Trade Prices History

        Stability: stable.

        Args:
            country: Required path parameter. ISO 3166 alpha-3 country code, for example DEU.
            cursor: Optional query parameter.
            end: Optional query parameter.
            limit: Optional query parameter.
            start: Optional query parameter.

        Returns:
            TradePricesHistory: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        return await self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/trade-prices/observations",
                {"country": country},
            ),
            _query,
            None,
            models.decode_TradePricesHistory,
        )

    def trade_prices_history_iter(
        self,
        country: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        start: str | None = None,
    ) -> AsyncIterator[models.TradePricesObservation]:
        """Get Trade Prices History

        Stability: stable.

        Args:
            country: Required path parameter. ISO 3166 alpha-3 country code, for example DEU.
            cursor: Optional query parameter.
            end: Optional query parameter.
            limit: Optional query parameter.
            start: Optional query parameter.

        Returns:
            AsyncIterator[TradePricesObservation]: Items yielded lazily across pages.
        """

        async def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.TradePricesObservation], str | None]:
            result = await self.trade_prices_history(
                country=country, cursor=next_cursor, end=end, limit=limit, start=start
            )
            return [item for item in result.observations], result.next_cursor

        return iterate_async(page, cursor)

    async def unemployment(
        self, country: str, *, period: str | None = None, version_id: str | None = None
    ) -> models.Unemployment:
        """Get Unemployment

        Latest unemployment rate for a country, or one period with `period`.

        Stability: stable.

        Args:
            country: Required path parameter. Uppercase three-letter country code, for example USA.
            period: Optional query parameter. Period to read: YYYY-MM, or YYYY-QN for a country that publishes the series quarterly. Omit it for the latest period.
            version_id: Optional query parameter. Immutable publication version to read. Omit it for the current version.

        Returns:
            Unemployment: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("period", period, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "version_id", version_id, "single", required=False, decimal=False
            )
        )
        return await self._transport.request(
            "GET",
            encode_path("/v1/economics/{country}/unemployment", {"country": country}),
            _query,
            None,
            models.decode_Unemployment,
        )

    async def unemployment_history(
        self,
        country: str,
        *,
        as_of: str | None = None,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        start: str | None = None,
        version: str | None = None,
    ) -> models.UnemploymentHistory:
        """Get Unemployment History

        The unemployment rate by period, oldest first.

        Stability: stable.

        Args:
            country: Required path parameter. Uppercase three-letter country code, for example USA.
            as_of: Optional query parameter. The series as published up to the end of this UTC day.
            cursor: Optional query parameter. The next_cursor from the previous page.
            end: Optional query parameter. Last period to include: YYYY, YYYY-MM or YYYY-QN.
            limit: Optional query parameter. Maximum periods per page.
            start: Optional query parameter. First period to include: YYYY, YYYY-MM or YYYY-QN.
            version: Optional query parameter. first_reported: the first value stored per period.

        Returns:
            UnemploymentHistory: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("as_of", as_of, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("version", version, "single", required=False, decimal=False)
        )
        return await self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/unemployment/observations",
                {"country": country},
            ),
            _query,
            None,
            models.decode_UnemploymentHistory,
        )

    def unemployment_history_iter(
        self,
        country: str,
        *,
        as_of: str | None = None,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        start: str | None = None,
        version: str | None = None,
    ) -> AsyncIterator[models.UnemploymentHistoryObservation]:
        """Get Unemployment History

        The unemployment rate by period, oldest first.

        Stability: stable.

        Args:
            country: Required path parameter. Uppercase three-letter country code, for example USA.
            as_of: Optional query parameter. The series as published up to the end of this UTC day.
            cursor: Optional query parameter. The next_cursor from the previous page.
            end: Optional query parameter. Last period to include: YYYY, YYYY-MM or YYYY-QN.
            limit: Optional query parameter. Maximum periods per page.
            start: Optional query parameter. First period to include: YYYY, YYYY-MM or YYYY-QN.
            version: Optional query parameter. first_reported: the first value stored per period.

        Returns:
            AsyncIterator[UnemploymentHistoryObservation]: Items yielded lazily across pages.
        """

        async def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.UnemploymentHistoryObservation], str | None]:
            result = await self.unemployment_history(
                country=country,
                as_of=as_of,
                cursor=next_cursor,
                end=end,
                limit=limit,
                start=start,
                version=version,
            )
            return [item for item in result.observations], result.next_cursor

        return iterate_async(page, cursor)

    async def wages(self, country: str) -> models.Wages:
        """Get Wages

        Stability: stable.

        Args:
            country: Required path parameter. ISO 3166 alpha-3 country code, for example DEU.

        Returns:
            Wages: Decoded response with header metadata.
        """
        _query: Query = []
        return await self._transport.request(
            "GET",
            encode_path("/v1/economics/{country}/wages", {"country": country}),
            _query,
            None,
            models.decode_Wages,
        )

    async def wages_history(
        self,
        country: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        start: str | None = None,
    ) -> models.WagesHistory:
        """Get Wages History

        Stability: stable.

        Args:
            country: Required path parameter. ISO 3166 alpha-3 country code, for example DEU.
            cursor: Optional query parameter.
            end: Optional query parameter.
            limit: Optional query parameter.
            start: Optional query parameter.

        Returns:
            WagesHistory: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        return await self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/wages/observations", {"country": country}
            ),
            _query,
            None,
            models.decode_WagesHistory,
        )

    def wages_history_iter(
        self,
        country: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        start: str | None = None,
    ) -> AsyncIterator[models.WagesObservation]:
        """Get Wages History

        Stability: stable.

        Args:
            country: Required path parameter. ISO 3166 alpha-3 country code, for example DEU.
            cursor: Optional query parameter.
            end: Optional query parameter.
            limit: Optional query parameter.
            start: Optional query parameter.

        Returns:
            AsyncIterator[WagesObservation]: Items yielded lazily across pages.
        """

        async def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.WagesObservation], str | None]:
            result = await self.wages_history(
                country=country, cursor=next_cursor, end=end, limit=limit, start=start
            )
            return [item for item in result.observations], result.next_cursor

        return iterate_async(page, cursor)

    async def yield_curve(
        self,
        country: str,
        *,
        curve_type: str | None = None,
        date: str | None = None,
        maturity: builtins.list[str] | None = None,
        spreads: bool | None = None,
        version_id: str | None = None,
    ) -> models.YieldCurve:
        """Get Yield Curve

        Government bond yield curve for one source date, in percent. `curve_type` shows how the country's source defines the curve. Omit `date` for the latest curve. Switzerland (CHE) is the Swiss National Bank's spot rates, added monthly, so its latest date can be a month old.

        Stability: stable.

        Args:
            country: Required path parameter. Uppercase three-letter country code, for example USA.
            curve_type: Optional query parameter.
            date: Optional query parameter. Source date, YYYY-MM-DD. Omit it for the latest curve.
            maturity: Optional query parameter. Comma-separated maturities to return, for example 2y,10y. Omit for all.
            spreads: Optional query parameter.
            version_id: Optional query parameter. Immutable publication version to read. Omit it for the current one.

        Returns:
            YieldCurve: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query(
                "curve_type", curve_type, "single", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query("date", date, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "maturity", maturity, "comma_join", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query("spreads", spreads, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "version_id", version_id, "single", required=False, decimal=False
            )
        )
        return await self._transport.request(
            "GET",
            encode_path("/v1/economics/{country}/yield-curve", {"country": country}),
            _query,
            None,
            models.decode_YieldCurve,
        )

    async def yield_curve_history(
        self,
        country: str,
        *,
        as_of: str | None = None,
        cursor: str | None = None,
        curve_type: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        maturity: builtins.list[str] | None = None,
        start: str | None = None,
    ) -> models.YieldCurveHistoryResponse:
        """Get Yield Curve History

        Government bond yield curves by source date, oldest first, in percent.

        Stability: stable.

        Args:
            country: Required path parameter. Uppercase three-letter country code, for example USA.
            as_of: Optional query parameter. The curves as published up to the end of this UTC day.
            cursor: Optional query parameter. The next_cursor from the previous page.
            curve_type: Optional query parameter.
            end: Optional query parameter. Last source date to include, YYYY-MM-DD.
            limit: Optional query parameter. Maximum rows per page.
            maturity: Optional query parameter. Comma-separated maturities to return, for example 2y,10y. Omit for all.
            start: Optional query parameter. First source date to include, YYYY-MM-DD.

        Returns:
            YieldCurveHistoryResponse: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("as_of", as_of, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "curve_type", curve_type, "single", required=False, decimal=False
            )
        )
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "maturity", maturity, "comma_join", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        return await self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/yield-curve/history", {"country": country}
            ),
            _query,
            None,
            models.decode_YieldCurveHistoryResponse,
        )

    def yield_curve_history_iter(
        self,
        country: str,
        *,
        as_of: str | None = None,
        cursor: str | None = None,
        curve_type: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        maturity: builtins.list[str] | None = None,
        start: str | None = None,
    ) -> AsyncIterator[models.YieldCurveHistoryObservation]:
        """Get Yield Curve History

        Government bond yield curves by source date, oldest first, in percent.

        Stability: stable.

        Args:
            country: Required path parameter. Uppercase three-letter country code, for example USA.
            as_of: Optional query parameter. The curves as published up to the end of this UTC day.
            cursor: Optional query parameter. The next_cursor from the previous page.
            curve_type: Optional query parameter.
            end: Optional query parameter. Last source date to include, YYYY-MM-DD.
            limit: Optional query parameter. Maximum rows per page.
            maturity: Optional query parameter. Comma-separated maturities to return, for example 2y,10y. Omit for all.
            start: Optional query parameter. First source date to include, YYYY-MM-DD.

        Returns:
            AsyncIterator[YieldCurveHistoryObservation]: Items yielded lazily across pages.
        """

        async def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.YieldCurveHistoryObservation], str | None]:
            result = await self.yield_curve_history(
                country=country,
                as_of=as_of,
                cursor=next_cursor,
                curve_type=curve_type,
                end=end,
                limit=limit,
                maturity=maturity,
                start=start,
            )
            return [item for item in result.observations], result.next_cursor

        return iterate_async(page, cursor)

    async def youth_unemployment(self, country: str) -> models.YouthUnemployment:
        """Get Youth Unemployment

        Stability: stable.

        Args:
            country: Required path parameter. ISO 3166 alpha-3 country code, for example DEU.

        Returns:
            YouthUnemployment: Decoded response with header metadata.
        """
        _query: Query = []
        return await self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/youth-unemployment", {"country": country}
            ),
            _query,
            None,
            models.decode_YouthUnemployment,
        )

    async def youth_unemployment_history(
        self,
        country: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        start: str | None = None,
    ) -> models.YouthUnemploymentHistory:
        """Get Youth Unemployment History

        Stability: stable.

        Args:
            country: Required path parameter. ISO 3166 alpha-3 country code, for example DEU.
            cursor: Optional query parameter.
            end: Optional query parameter.
            limit: Optional query parameter.
            start: Optional query parameter.

        Returns:
            YouthUnemploymentHistory: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        return await self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/{country}/youth-unemployment/observations",
                {"country": country},
            ),
            _query,
            None,
            models.decode_YouthUnemploymentHistory,
        )

    def youth_unemployment_history_iter(
        self,
        country: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        start: str | None = None,
    ) -> AsyncIterator[models.YouthUnemploymentObservation]:
        """Get Youth Unemployment History

        Stability: stable.

        Args:
            country: Required path parameter. ISO 3166 alpha-3 country code, for example DEU.
            cursor: Optional query parameter.
            end: Optional query parameter.
            limit: Optional query parameter.
            start: Optional query parameter.

        Returns:
            AsyncIterator[YouthUnemploymentObservation]: Items yielded lazily across pages.
        """

        async def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.YouthUnemploymentObservation], str | None]:
            result = await self.youth_unemployment_history(
                country=country, cursor=next_cursor, end=end, limit=limit, start=start
            )
            return [item for item in result.observations], result.next_cursor

        return iterate_async(page, cursor)

    async def list_credit_ratings(self) -> models.CreditRatingList:
        """List credit ratings for all countries

        The credit rating and default spread of every country in the table, sorted by country code, with the month the table was updated.

        Stability: stable.

        Returns:
            CreditRatingList: Decoded response with header metadata.
        """
        _query: Query = []
        return await self._transport.request(
            "GET",
            encode_path("/v1/economics/credit-rating", {}),
            _query,
            None,
            models.decode_CreditRatingList,
        )

    async def list_equity_risk_premium(self) -> models.EquityRiskPremiumList:
        """List equity risk premiums for all countries

        The latest equity risk premium of every country that has one, sorted by country.

        Stability: stable.

        Returns:
            EquityRiskPremiumList: Decoded response with header metadata.
        """
        _query: Query = []
        return await self._transport.request(
            "GET",
            encode_path("/v1/economics/equity-risk-premium", {}),
            _query,
            None,
            models.decode_EquityRiskPremiumList,
        )

    async def list_releases(
        self,
        *,
        countries: builtins.list[str] | None = None,
        cursor: str | None = None,
        end_date: str | None = None,
        importance: builtins.list[str] | None = None,
        indicator: builtins.list[str] | None = None,
        limit: int | None = None,
        start_date: str | None = None,
    ) -> models.EconomicCalendar:
        """List Economic Releases

        Release calendar entries for the chosen countries within a date window. Each entry has `last_checked_at`, and `sources` shows the same time for each source calendar. Past releases of USA and DEU reach back to 2019, and GBR releases carry values from 2019.

        Stability: stable.

        Args:
            countries: Optional query parameter. Uppercase three-letter country codes (EMU for the euro area). Omit for all.
            cursor: Optional query parameter. The next_cursor from the previous page.
            end_date: Optional query parameter. Last date of the window.
            importance: Optional query parameter. Keep only releases of these importance levels; repeat for more than one.
            indicator: Optional query parameter. Keep only releases of these indicators: each value matches a release's topic (consumer_prices), its series_id or the concept of one of its values. Repeat for more than one.
            limit: Optional query parameter. Maximum rows per page.
            start_date: Optional query parameter. First date of the window.

        Returns:
            EconomicCalendar: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query(
                "countries", countries, "repeat", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("end_date", end_date, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "importance", importance, "repeat", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query(
                "indicator", indicator, "repeat", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "start_date", start_date, "single", required=False, decimal=False
            )
        )
        return await self._transport.request(
            "GET",
            encode_path("/v1/economics/calendar", {}),
            _query,
            None,
            models.decode_EconomicCalendar,
        )

    def list_releases_iter(
        self,
        *,
        countries: builtins.list[str] | None = None,
        cursor: str | None = None,
        end_date: str | None = None,
        importance: builtins.list[str] | None = None,
        indicator: builtins.list[str] | None = None,
        limit: int | None = None,
        start_date: str | None = None,
    ) -> AsyncIterator[models.EconomicReleaseSummary]:
        """List Economic Releases

        Release calendar entries for the chosen countries within a date window. Each entry has `last_checked_at`, and `sources` shows the same time for each source calendar. Past releases of USA and DEU reach back to 2019, and GBR releases carry values from 2019.

        Stability: stable.

        Args:
            countries: Optional query parameter. Uppercase three-letter country codes (EMU for the euro area). Omit for all.
            cursor: Optional query parameter. The next_cursor from the previous page.
            end_date: Optional query parameter. Last date of the window.
            importance: Optional query parameter. Keep only releases of these importance levels; repeat for more than one.
            indicator: Optional query parameter. Keep only releases of these indicators: each value matches a release's topic (consumer_prices), its series_id or the concept of one of its values. Repeat for more than one.
            limit: Optional query parameter. Maximum rows per page.
            start_date: Optional query parameter. First date of the window.

        Returns:
            AsyncIterator[EconomicReleaseSummary]: Items yielded lazily across pages.
        """

        async def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.EconomicReleaseSummary], str | None]:
            result = await self.list_releases(
                countries=countries,
                cursor=next_cursor,
                end_date=end_date,
                importance=importance,
                indicator=indicator,
                limit=limit,
                start_date=start_date,
            )
            return [item for item in result.releases], result.next_cursor

        return iterate_async(page, cursor)

    async def list_series(
        self,
        country: str,
        *,
        cursor: str | None = None,
        family: str | None = None,
        limit: int | None = None,
    ) -> models.SeriesPage:
        """List Depth Series

        Stability: stable.

        Args:
            country: Required path parameter. ISO 3166 alpha-3 country code, for example FRA.
            cursor: Optional query parameter.
            family: Optional query parameter.
            limit: Optional query parameter.

        Returns:
            SeriesPage: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("family", family, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        return await self._transport.request(
            "GET",
            encode_path("/v1/economics/{country}/series", {"country": country}),
            _query,
            None,
            models.decode_SeriesPage,
        )

    def list_series_iter(
        self,
        country: str,
        *,
        cursor: str | None = None,
        family: str | None = None,
        limit: int | None = None,
    ) -> AsyncIterator[models.SeriesPageItem]:
        """List Depth Series

        Stability: stable.

        Args:
            country: Required path parameter. ISO 3166 alpha-3 country code, for example FRA.
            cursor: Optional query parameter.
            family: Optional query parameter.
            limit: Optional query parameter.

        Returns:
            AsyncIterator[SeriesPageItem]: Items yielded lazily across pages.
        """

        async def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.SeriesPageItem], str | None]:
            result = await self.list_series(
                country=country, cursor=next_cursor, family=family, limit=limit
            )
            return [item for item in result.series], result.next_cursor

        return iterate_async(page, cursor)

    async def list_treasury_auctions(
        self,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        start: str | None = None,
        type: str | None = None,
    ) -> models.TreasuryAuctions:
        """US Treasury auction results

        Results of US Treasury auctions of bills, notes, bonds, cash management bills, TIPS and floating rate notes, newest first: amounts in US dollars, rates in percent, bid-to-cover and the bidder split. History from 1979; older auctions lack some figures. One call a page; a page with no auction is free. Source: US Department of the Treasury, TreasuryDirect.

        Stability: stable.

        Args:
            cursor: Optional query parameter. `next_cursor` of the page before. Send the same filters with it.
            end: Optional query parameter. Last auction date, YYYY-MM-DD.
            limit: Optional query parameter. Auctions in a page, 1 to 500.
            start: Optional query parameter. First auction date, YYYY-MM-DD.
            type: Optional query parameter. bill, note, bond, cmb (cash management bill), tips or frn. Omit it for every type.

        Returns:
            TreasuryAuctions: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("type", type, "single", required=False, decimal=False)
        )
        return await self._transport.request(
            "GET",
            encode_path("/v1/economics/USA/treasury/auctions", {}),
            _query,
            None,
            models.decode_TreasuryAuctions,
        )

    def list_treasury_auctions_iter(
        self,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        start: str | None = None,
        type: str | None = None,
    ) -> AsyncIterator[models.TreasuryAuction]:
        """US Treasury auction results

        Results of US Treasury auctions of bills, notes, bonds, cash management bills, TIPS and floating rate notes, newest first: amounts in US dollars, rates in percent, bid-to-cover and the bidder split. History from 1979; older auctions lack some figures. One call a page; a page with no auction is free. Source: US Department of the Treasury, TreasuryDirect.

        Stability: stable.

        Args:
            cursor: Optional query parameter. `next_cursor` of the page before. Send the same filters with it.
            end: Optional query parameter. Last auction date, YYYY-MM-DD.
            limit: Optional query parameter. Auctions in a page, 1 to 500.
            start: Optional query parameter. First auction date, YYYY-MM-DD.
            type: Optional query parameter. bill, note, bond, cmb (cash management bill), tips or frn. Omit it for every type.

        Returns:
            AsyncIterator[TreasuryAuction]: Items yielded lazily across pages.
        """

        async def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.TreasuryAuction], str | None]:
            result = await self.list_treasury_auctions(
                cursor=next_cursor, end=end, limit=limit, start=start, type=type
            )
            return [item for item in result.auctions], result.next_cursor

        return iterate_async(page, cursor)

    async def list_upcoming_treasury_auctions(
        self, *, type: str | None = None
    ) -> models.UpcomingTreasuryAuctions:
        """Announced US Treasury auctions

        US Treasury auctions that are announced and have no result yet, soonest first, with the offering amount, the dates and the bid deadline. One call; an empty list is free. Source: US Department of the Treasury, TreasuryDirect.

        Stability: stable.

        Args:
            type: Optional query parameter. bill, note, bond, cmb (cash management bill), tips or frn. Omit it for every type.

        Returns:
            UpcomingTreasuryAuctions: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("type", type, "single", required=False, decimal=False)
        )
        return await self._transport.request(
            "GET",
            encode_path("/v1/economics/USA/treasury/auctions/upcoming", {}),
            _query,
            None,
            models.decode_UpcomingTreasuryAuctions,
        )

    async def read_catalogue_latest_batch(
        self, *, ids: str
    ) -> models.CatalogueBulkLatest:
        """Read Catalogue Latest Batch

        Stability: stable.

        Args:
            ids: Required query parameter.

        Returns:
            CatalogueBulkLatest: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(encode_query("ids", ids, "single", required=True, decimal=False))
        return await self._transport.request(
            "GET",
            encode_path("/v1/economics/catalogue/latest", {}),
            _query,
            None,
            models.decode_CatalogueBulkLatest,
        )

    async def read_catalogue_observations(
        self,
        *,
        cursor: str | None = None,
        end: str | None = None,
        id: str,
        limit: int | None = None,
        start: str | None = None,
    ) -> models.CatalogueHistory:
        """Read Catalogue History

        Stability: stable.

        Args:
            cursor: Optional query parameter.
            end: Optional query parameter.
            id: Required query parameter.
            limit: Optional query parameter.
            start: Optional query parameter.

        Returns:
            CatalogueHistory: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(encode_query("id", id, "single", required=True, decimal=False))
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        return await self._transport.request(
            "GET",
            encode_path("/v1/economics/catalogue/series/observations", {}),
            _query,
            None,
            models.decode_CatalogueHistory,
        )

    def read_catalogue_observations_iter(
        self,
        *,
        cursor: str | None = None,
        end: str | None = None,
        id: str,
        limit: int | None = None,
        start: str | None = None,
    ) -> AsyncIterator[models.ResourceObservation]:
        """Read Catalogue History

        Stability: stable.

        Args:
            cursor: Optional query parameter.
            end: Optional query parameter.
            id: Required query parameter.
            limit: Optional query parameter.
            start: Optional query parameter.

        Returns:
            AsyncIterator[ResourceObservation]: Items yielded lazily across pages.
        """

        async def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.ResourceObservation], str | None]:
            result = await self.read_catalogue_observations(
                cursor=next_cursor, end=end, id=id, limit=limit, start=start
            )
            return [item for item in result.observations], result.next_cursor

        return iterate_async(page, cursor)

    async def read_catalogue_series(self, *, id: str) -> models.CatalogueSeries:
        """Read Catalogue Series

        Stability: stable.

        Args:
            id: Required query parameter.

        Returns:
            CatalogueSeries: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(encode_query("id", id, "single", required=True, decimal=False))
        return await self._transport.request(
            "GET",
            encode_path("/v1/economics/catalogue/series", {}),
            _query,
            None,
            models.decode_CatalogueSeries,
        )

    async def read_series_observations(
        self,
        series_id: str,
        *,
        as_of: str | None = None,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        start: str | None = None,
        version: str | None = None,
    ) -> models.ResourceHistory:
        """Read Resource History

        Observations of one economic series, oldest first.

        Stability: stable.

        Args:
            series_id: Required path parameter. Series ID (UUID).
            as_of: Optional query parameter. The series as published up to the end of this UTC day.
            cursor: Optional query parameter. The next_cursor from the previous page.
            end: Optional query parameter. Last observation period to include.
            limit: Optional query parameter. Maximum rows per page.
            start: Optional query parameter. First observation period to include.
            version: Optional query parameter. first_reported: the first value stored per period.

        Returns:
            ResourceHistory: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("as_of", as_of, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("version", version, "single", required=False, decimal=False)
        )
        return await self._transport.request(
            "GET",
            encode_path(
                "/v1/economics/series/{series_id}/observations",
                {"series_id": series_id},
            ),
            _query,
            None,
            models.decode_ResourceHistory,
        )

    def read_series_observations_iter(
        self,
        series_id: str,
        *,
        as_of: str | None = None,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        start: str | None = None,
        version: str | None = None,
    ) -> AsyncIterator[models.ResourceObservation]:
        """Read Resource History

        Observations of one economic series, oldest first.

        Stability: stable.

        Args:
            series_id: Required path parameter. Series ID (UUID).
            as_of: Optional query parameter. The series as published up to the end of this UTC day.
            cursor: Optional query parameter. The next_cursor from the previous page.
            end: Optional query parameter. Last observation period to include.
            limit: Optional query parameter. Maximum rows per page.
            start: Optional query parameter. First observation period to include.
            version: Optional query parameter. first_reported: the first value stored per period.

        Returns:
            AsyncIterator[ResourceObservation]: Items yielded lazily across pages.
        """

        async def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.ResourceObservation], str | None]:
            result = await self.read_series_observations(
                series_id=series_id,
                as_of=as_of,
                cursor=next_cursor,
                end=end,
                limit=limit,
                start=start,
                version=version,
            )
            return [item for item in result.observations], result.next_cursor

        return iterate_async(page, cursor)

    async def search_catalogue(
        self,
        *,
        country: str | None = None,
        cursor: str | None = None,
        frequency: str | None = None,
        limit: int | None = None,
        q: str | None = None,
        source: str | None = None,
    ) -> models.CatalogueSearchPage:
        """Search Series Catalogue

        Stability: stable.

        Args:
            country: Optional query parameter.
            cursor: Optional query parameter.
            frequency: Optional query parameter.
            limit: Optional query parameter.
            q: Optional query parameter.
            source: Optional query parameter.

        Returns:
            CatalogueSearchPage: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("country", country, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "frequency", frequency, "single", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("q", q, "single", required=False, decimal=False))
        _query.extend(
            encode_query("source", source, "single", required=False, decimal=False)
        )
        return await self._transport.request(
            "GET",
            encode_path("/v1/economics/catalogue", {}),
            _query,
            None,
            models.decode_CatalogueSearchPage,
        )

    def search_catalogue_iter(
        self,
        *,
        country: str | None = None,
        cursor: str | None = None,
        frequency: str | None = None,
        limit: int | None = None,
        q: str | None = None,
        source: str | None = None,
    ) -> AsyncIterator[models.CatalogueEntry]:
        """Search Series Catalogue

        Stability: stable.

        Args:
            country: Optional query parameter.
            cursor: Optional query parameter.
            frequency: Optional query parameter.
            limit: Optional query parameter.
            q: Optional query parameter.
            source: Optional query parameter.

        Returns:
            AsyncIterator[CatalogueEntry]: Items yielded lazily across pages.
        """

        async def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.CatalogueEntry], str | None]:
            result = await self.search_catalogue(
                country=country,
                cursor=next_cursor,
                frequency=frequency,
                limit=limit,
                q=q,
                source=source,
            )
            return [item for item in result.results], result.next_cursor

        return iterate_async(page, cursor)


class AsyncEquities:
    def __init__(self, transport: AsyncTransport) -> None:
        self._transport = transport

    async def bars(
        self,
        id: str,
        *,
        adjusted: bool | None = None,
        cursor: str | None = None,
        end: str | None = None,
        interval: str | None = None,
        start: str | None = None,
    ) -> models.EquityBars:
        """Price bars of one stock

        Bars, oldest first, as `1d` (default), `1m`, `5m`, `15m`, `1h`, `1w` or `1mo`: prices as traded, corrected for splits; send adjusted=true for prices also adjusted for dividends. History: everything, for every account. One-minute bars reach back to 2020 and cover at most 5 days a call (400 range_too_large). Today's daily bar appears after the exchange closes. Up to 5,000 bars a page, with `next_cursor`; a cursor that no longer matches the prices is 409 cursor_expired. One call a page.

        Stability: stable.

        Args:
            id: Required path parameter. Listing id: the exchange's four-letter code, a colon and the ticker, for example XNAS:MSFT or XNYS:BRK.B. A bare US ticker such as MSFT also works when it names one US listing; the answer carries the canonical id. Share classes use a dot (BRK.B); BRK-B is accepted.
            adjusted: Optional query parameter. Left out or `false`: prices as traded, corrected for splits. Send `adjusted=true` for prices also adjusted for dividends.
            cursor: Optional query parameter. `next_cursor` of the previous page, with the same other parameters. A cursor stops working when the prices behind it changed (a split or dividend): 409 cursor_expired.
            end: Optional query parameter. Last bar. `1d`: a date, inclusive; left out means the latest session whose bar is out. `1m`, `5m`, `15m`, `1h`: a UTC time, exclusive; left out means now, or five days after `start`. At most 5 days between `start` and `end` for these (400 range_too_large). `1w`, `1mo`: a date, inclusive.
            interval: Optional query parameter. `1d` (one bar per session), `1m` (one-minute bars), `5m`, `15m`, `1h` (built from the one-minute bars, buckets start at the session open), `1w` (Monday to Sunday) or `1mo` (calendar month; both built from the daily bars by the exchange's calendar). A bucket still forming is not shown. `5m`, `15m` and `1h` follow the `1m` rules: 5 days a call, from 2020. `1w` and `1mo` follow the `1d` rules and never carry a `next_cursor`. Anything else is 400 invalid_interval.
            start: Optional query parameter. First bar. `1d`: a date (YYYY-MM-DD), inclusive; left out means the oldest bar there is. `1m`, `5m`, `15m`, `1h`: a UTC time (YYYY-MM-DDTHH:MM:SSZ, or a date for 00:00 UTC), inclusive; left out means one day before `end`. `1w`, `1mo`: a date.

        Returns:
            EquityBars: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("adjusted", adjusted, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(
            encode_query("interval", interval, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        return await self._transport.request(
            "GET",
            encode_path("/v1/equities/{id}/bars", {"id": id}),
            _query,
            None,
            models.decode_EquityBars,
        )

    def bars_iter(
        self,
        id: str,
        *,
        adjusted: bool | None = None,
        cursor: str | None = None,
        end: str | None = None,
        interval: str | None = None,
        start: str | None = None,
    ) -> AsyncIterator[models.EquityBar]:
        """Price bars of one stock

        Bars, oldest first, as `1d` (default), `1m`, `5m`, `15m`, `1h`, `1w` or `1mo`: prices as traded, corrected for splits; send adjusted=true for prices also adjusted for dividends. History: everything, for every account. One-minute bars reach back to 2020 and cover at most 5 days a call (400 range_too_large). Today's daily bar appears after the exchange closes. Up to 5,000 bars a page, with `next_cursor`; a cursor that no longer matches the prices is 409 cursor_expired. One call a page.

        Stability: stable.

        Args:
            id: Required path parameter. Listing id: the exchange's four-letter code, a colon and the ticker, for example XNAS:MSFT or XNYS:BRK.B. A bare US ticker such as MSFT also works when it names one US listing; the answer carries the canonical id. Share classes use a dot (BRK.B); BRK-B is accepted.
            adjusted: Optional query parameter. Left out or `false`: prices as traded, corrected for splits. Send `adjusted=true` for prices also adjusted for dividends.
            cursor: Optional query parameter. `next_cursor` of the previous page, with the same other parameters. A cursor stops working when the prices behind it changed (a split or dividend): 409 cursor_expired.
            end: Optional query parameter. Last bar. `1d`: a date, inclusive; left out means the latest session whose bar is out. `1m`, `5m`, `15m`, `1h`: a UTC time, exclusive; left out means now, or five days after `start`. At most 5 days between `start` and `end` for these (400 range_too_large). `1w`, `1mo`: a date, inclusive.
            interval: Optional query parameter. `1d` (one bar per session), `1m` (one-minute bars), `5m`, `15m`, `1h` (built from the one-minute bars, buckets start at the session open), `1w` (Monday to Sunday) or `1mo` (calendar month; both built from the daily bars by the exchange's calendar). A bucket still forming is not shown. `5m`, `15m` and `1h` follow the `1m` rules: 5 days a call, from 2020. `1w` and `1mo` follow the `1d` rules and never carry a `next_cursor`. Anything else is 400 invalid_interval.
            start: Optional query parameter. First bar. `1d`: a date (YYYY-MM-DD), inclusive; left out means the oldest bar there is. `1m`, `5m`, `15m`, `1h`: a UTC time (YYYY-MM-DDTHH:MM:SSZ, or a date for 00:00 UTC), inclusive; left out means one day before `end`. `1w`, `1mo`: a date.

        Returns:
            AsyncIterator[EquityBar]: Items yielded lazily across pages.
        """

        async def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.EquityBar], str | None]:
            result = await self.bars(
                id=id,
                adjusted=adjusted,
                cursor=next_cursor,
                end=end,
                interval=interval,
                start=start,
            )
            return [item for item in result.bars], result.next_cursor

        return iterate_async(page, cursor)

    async def cost_of_capital(
        self,
        id: str,
        *,
        benchmark: str | None = None,
        beta: str | None = None,
        erp: str | None = None,
        frequency: str | None = None,
        period: str | None = None,
        risk_free: str | None = None,
        tax_rate: str | None = None,
        window: str | None = None,
    ) -> models.EquityCostOfCapital:
        """Beta, cost of equity, cost of debt and WACC of one stock

        Beta of one US or Korean stock against a benchmark ETF (weekly returns over two years by default, from prices adjusted for splits and dividends), the risk-free rate (the 10-year point of the country's government yield curve, or yours), the cost of equity (risk-free plus beta times the equity risk premium: yours in `erp`, or by default our own published total premium of the stock's country), the cost of debt (interest expense over average total debt from company filings, or, where that cannot be used, the risk-free rate plus a public table's default spread for the company's interest coverage; before and after tax, with the country's corporate tax rate from a public table unless you send `tax_rate`) and WACC, weighted by market cap and total debt. Every input is in the answer with its value, its basis and its date. Banks and insurers are 422 not_applicable; an input that cannot be worked out correctly is named in 422 inputs_unavailable, never repaired; a number that is shown but needs care comes with a `warnings` entry. One call.

        Stability: stable.

        Args:
            id: Required path parameter. Listing id: the exchange's four-letter code, a colon and the ticker, for example XNAS:MSFT or XNYS:BRK.B. A bare US ticker such as MSFT also works when it names one US listing; the answer carries the canonical id. Share classes use a dot (BRK.B); BRK-B is accepted.
            benchmark: Optional query parameter. Listing id of the market proxy beta is measured against: an ETF, fund or stock priced in the same currency as the stock. Left out, it is ARCX:SPY for a US stock, XKRX:069500 for a Korean one and XTKS:1306 for a Japanese one; any other market needs it.
            beta: Optional query parameter. Which beta feeds the cost of equity: `raw` (default) or `adjusted` (0.67 raw plus 0.33). Both are always in the answer.
            erp: Optional query parameter. Your equity risk premium, in percent (5 means 5%). Left out, it is our own published total equity risk premium of the stock's country (the answer names its date and basis). Where we publish none, without it the answer is 400 erp_required. Above 0 and at most 25.
            frequency: Optional query parameter. Return interval: `weekly` (default; the last common trading day of each ISO week) or `monthly`.
            period: Optional query parameter. Period of interest expense: the last 12 months (`ttm`, default) or the latest full fiscal year (`annual`). Korea and Japan have annual figures only, so `annual` is what they get.
            risk_free: Optional query parameter. Your own risk-free rate, in percent. Left out, it is the 10-year point of the country's government yield curve. Needed where we have no curve (Korea): without it the answer is 422 risk_free_unavailable.
            tax_rate: Optional query parameter. Your own tax rate for the debt shield, in percent. Left out, it is the corporate tax rate of the stock's country from Damodaran's public table (PwC rates). Between 0 and 60.
            window: Optional query parameter. How far back the returns reach: `2y` (default) or `5y`.

        Returns:
            EquityCostOfCapital: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query(
                "benchmark", benchmark, "single", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query("beta", beta, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("erp", erp, "single", required=False, decimal=False))
        _query.extend(
            encode_query(
                "frequency", frequency, "single", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query("period", period, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "risk_free", risk_free, "single", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query("tax_rate", tax_rate, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("window", window, "single", required=False, decimal=False)
        )
        return await self._transport.request(
            "GET",
            encode_path("/v1/equities/{id}/cost-of-capital", {"id": id}),
            _query,
            None,
            models.decode_EquityCostOfCapital,
        )

    async def dividends(
        self, id: str, *, cursor: str | None = None
    ) -> models.EquityDividends:
        """Dividends of one stock

        Cash dividends of one listing, newest ex-date first, paged. The list may include announced future rows. US common stocks add the declaration date and the type (regular or special) where the company's 8-K states them. Every account gets the full history. Upcoming rows are never cut. Each request counts one call. An unknown id is 404 not_found; a market without data yet is 404 not_covered.

        Stability: stable.

        Args:
            id: Required path parameter. Listing id: the exchange's four-letter code, a colon and the ticker, for example XNAS:MSFT or XNYS:BRK.B. A bare US ticker such as MSFT also works when it names one US listing; the answer carries the canonical id. Share classes use a dot (BRK.B); BRK-B is accepted.
            cursor: Optional query parameter.

        Returns:
            EquityDividends: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        return await self._transport.request(
            "GET",
            encode_path("/v1/equities/{id}/dividends", {"id": id}),
            _query,
            None,
            models.decode_EquityDividends,
        )

    def dividends_iter(
        self, id: str, *, cursor: str | None = None
    ) -> AsyncIterator[models.EquityDividend]:
        """Dividends of one stock

        Cash dividends of one listing, newest ex-date first, paged. The list may include announced future rows. US common stocks add the declaration date and the type (regular or special) where the company's 8-K states them. Every account gets the full history. Upcoming rows are never cut. Each request counts one call. An unknown id is 404 not_found; a market without data yet is 404 not_covered.

        Stability: stable.

        Args:
            id: Required path parameter. Listing id: the exchange's four-letter code, a colon and the ticker, for example XNAS:MSFT or XNYS:BRK.B. A bare US ticker such as MSFT also works when it names one US listing; the answer carries the canonical id. Share classes use a dot (BRK.B); BRK-B is accepted.
            cursor: Optional query parameter.

        Returns:
            AsyncIterator[EquityDividend]: Items yielded lazily across pages.
        """

        async def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.EquityDividend], str | None]:
            result = await self.dividends(id=id, cursor=next_cursor)
            return [item for item in result.dividends], result.next_cursor

        return iterate_async(page, cursor)

    async def earnings(
        self, id: str, *, cursor: str | None = None
    ) -> models.EquityEarnings:
        """Earnings of one stock

        Past earnings reports of one listing (dated today or earlier at the exchange), with estimate, actual and surprise, newest first, paged. Upcoming report dates are not included yet. `surprise_percent` is in percent. `eps_actual` is on the market data basis and can differ from the filings EPS in the valuation. `filing_id` names the annual or quarterly report that covers a past report when we hold it. Every account gets the full history. Each request counts one call. An unknown id is 404 not_found; a market without data yet is 404 not_covered.

        Stability: stable.

        Args:
            id: Required path parameter. Listing id: the exchange's four-letter code, a colon and the ticker, for example XNAS:MSFT or XNYS:BRK.B. A bare US ticker such as MSFT also works when it names one US listing; the answer carries the canonical id. Share classes use a dot (BRK.B); BRK-B is accepted.
            cursor: Optional query parameter.

        Returns:
            EquityEarnings: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        return await self._transport.request(
            "GET",
            encode_path("/v1/equities/{id}/earnings", {"id": id}),
            _query,
            None,
            models.decode_EquityEarnings,
        )

    def earnings_iter(
        self, id: str, *, cursor: str | None = None
    ) -> AsyncIterator[models.EquityEarning]:
        """Earnings of one stock

        Past earnings reports of one listing (dated today or earlier at the exchange), with estimate, actual and surprise, newest first, paged. Upcoming report dates are not included yet. `surprise_percent` is in percent. `eps_actual` is on the market data basis and can differ from the filings EPS in the valuation. `filing_id` names the annual or quarterly report that covers a past report when we hold it. Every account gets the full history. Each request counts one call. An unknown id is 404 not_found; a market without data yet is 404 not_covered.

        Stability: stable.

        Args:
            id: Required path parameter. Listing id: the exchange's four-letter code, a colon and the ticker, for example XNAS:MSFT or XNYS:BRK.B. A bare US ticker such as MSFT also works when it names one US listing; the answer carries the canonical id. Share classes use a dot (BRK.B); BRK-B is accepted.
            cursor: Optional query parameter.

        Returns:
            AsyncIterator[EquityEarning]: Items yielded lazily across pages.
        """

        async def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.EquityEarning], str | None]:
            result = await self.earnings(id=id, cursor=next_cursor)
            return [item for item in result.earnings], result.next_cursor

        return iterate_async(page, cursor)

    async def movers(
        self, *, direction: str | None = None, market: str | None = None
    ) -> models.EquityMovers:
        """Top US stock movers

        The top 25 US stocks and ETFs by `direction`: `gainers`, `losers` or `active` (most traded by value among the day's biggest gainers and losers, not the whole market). Only ordinary shares and ETFs priced at $1 or more, with at least 100,000 shares and $1 million traded today; ranked by us and cached for 10 minutes. `change_percent` is in percent. `market` is `us` for now; another market is 404 not_covered, an unknown `direction` is 400 invalid_query. One call.

        Stability: stable.

        Args:
            direction: Optional query parameter. `gainers` (biggest rise), `losers` (biggest fall) or `active` (most traded by value among the day's biggest gainers and losers, not the whole market). Anything else is 400 invalid_query.
            market: Optional query parameter. Market to rank. Only `us` for now; another market is 404 not_covered.

        Returns:
            EquityMovers: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query(
                "direction", direction, "single", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query("market", market, "single", required=False, decimal=False)
        )
        return await self._transport.request(
            "GET",
            encode_path("/v1/equities/movers", {}),
            _query,
            None,
            models.decode_EquityMovers,
        )

    async def price(self, id: str) -> models.EquityPrice:
        """Latest price of one stock

        Latest price of one listing. `change_percent` is in percent. An unknown id is 404 not_found; a market without prices yet is 404 not_covered.

        Stability: stable.

        Args:
            id: Required path parameter. Listing id: the exchange's four-letter code, a colon and the ticker, for example XNAS:MSFT or XNYS:BRK.B. A bare US ticker such as MSFT also works when it names one US listing; the answer carries the canonical id. Share classes use a dot (BRK.B); BRK-B is accepted.

        Returns:
            EquityPrice: Decoded response with header metadata.
        """
        _query: Query = []
        return await self._transport.request(
            "GET",
            encode_path("/v1/equities/{id}/price", {"id": id}),
            _query,
            None,
            models.decode_EquityPrice,
        )

    async def prices(self, *, ids: str) -> models.EquityPrices:
        """Latest prices for up to 50 stocks

        Latest price of each listed id. One call is counted for each id that returns a price, taken in one step: if your balance cannot pay for the ids that resolved, the whole request is refused with 402 insufficient_credits. Ids that return no price are listed in `errors` and cost nothing. `change_percent` is in percent.

        Stability: stable.

        Args:
            ids: Required query parameter. Comma-separated listing ids, at most 50 after duplicates are removed. Each id follows the same rules as the single-price route. One call is counted for each id that returns a price.

        Returns:
            EquityPrices: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(encode_query("ids", ids, "single", required=True, decimal=False))
        return await self._transport.request(
            "GET",
            encode_path("/v1/equities/prices", {}),
            _query,
            None,
            models.decode_EquityPrices,
        )

    async def profile(self, id: str) -> models.EquityProfile:
        """Profile of one stock

        The listing (symbol, name, type, exchange, country, currency), the company's sector and website, where known, and `company_id` when the listing matches a company in our filings. Open to every account. Japan listings carry only name, exchange, country, currency and `company_id`. Fields that are not known are left out.

        Stability: stable.

        Args:
            id: Required path parameter. Listing id: the exchange's four-letter code, a colon and the ticker, for example XNAS:MSFT or XNYS:BRK.B. A bare US ticker such as MSFT also works when it names one US listing; the answer carries the canonical id. Share classes use a dot (BRK.B); BRK-B is accepted.

        Returns:
            EquityProfile: Decoded response with header metadata.
        """
        _query: Query = []
        return await self._transport.request(
            "GET",
            encode_path("/v1/equities/{id}", {"id": id}),
            _query,
            None,
            models.decode_EquityProfile,
        )

    async def short_interest(self, id: str) -> models.EquityShortInterest:
        """Latest short interest of one stock

        FINRA's latest short interest of one US listing: shares sold short at the newest settlement date, the figure before it, the change in percent, FINRA's average daily volume and days to cover (null when the volume is 0, where FINRA writes a placeholder). Published twice a month, about two weeks after the settlement date. Every answer names FINRA as the source. A listing outside the US, or one FINRA has no row for, is 404 not_covered. One call.

        Stability: stable.

        Args:
            id: Required path parameter. Listing id: the exchange's four-letter code, a colon and the ticker, for example XNAS:MSFT or XNYS:BRK.B. A bare US ticker such as MSFT also works when it names one US listing; the answer carries the canonical id. Share classes use a dot (BRK.B); BRK-B is accepted.

        Returns:
            EquityShortInterest: Decoded response with header metadata.
        """
        _query: Query = []
        return await self._transport.request(
            "GET",
            encode_path("/v1/equities/{id}/short-interest", {"id": id}),
            _query,
            None,
            models.decode_EquityShortInterest,
        )

    async def short_interest_history(
        self,
        id: str,
        *,
        cursor: str | None = None,
        dataset: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        start: str | None = None,
    ) -> models.EquityShortHistory:
        """Short interest history of one stock

        FINRA's short interest of one US listing at each settlement date (the 15th and the last day of a month, moved back to a business day), newest first: shares sold short, the figure before it, the change in percent, FINRA's average daily volume and days to cover (null when the volume is 0). Every answer names FINRA as the source. Figures come out about two weeks after the settlement date. `dataset` chooses what is returned: `short_interest` (default), `short_volume` (FINRA's daily short sale volume of trades reported to its trade reporting facilities, the TRFs and the ORF, not exchange volume; from 2023-01-01) or `fails_to_deliver` (the SEC's fails to deliver by settlement day). `start` and `end` limit the dates; up to 500 dates a page, with `next_cursor`. A listing outside the US, or one FINRA has no row for, is 404 not_covered. One call a page, whatever the dataset.

        Stability: stable.

        Args:
            id: Required path parameter. Listing id: the exchange's four-letter code, a colon and the ticker, for example XNAS:MSFT or XNYS:BRK.B. A bare US ticker such as MSFT also works when it names one US listing; the answer carries the canonical id. Share classes use a dot (BRK.B); BRK-B is accepted.
            cursor: Optional query parameter. The `next_cursor` of the last page.
            dataset: Optional query parameter. `short_interest` (default), `short_volume` (FINRA daily short sale volume of trades reported to its trade reporting facilities, not exchange volume) or `fails_to_deliver` (SEC).
            end: Optional query parameter. Last date, YYYY-MM-DD (inclusive).
            limit: Optional query parameter. Dates a page, newest first.
            start: Optional query parameter. First date, YYYY-MM-DD (inclusive).

        Returns:
            EquityShortHistory: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("dataset", dataset, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        return await self._transport.request(
            "GET",
            encode_path("/v1/equities/{id}/short-interest/history", {"id": id}),
            _query,
            None,
            models.decode_EquityShortHistory,
        )

    async def splits(self, id: str) -> models.EquitySplits:
        """Splits of one stock

        Share splits of one listing, newest first. Every account gets the full history. Upcoming rows are never cut. Each request counts one call. An unknown id is 404 not_found; a market without data yet is 404 not_covered.

        Stability: stable.

        Args:
            id: Required path parameter. Listing id: the exchange's four-letter code, a colon and the ticker, for example XNAS:MSFT or XNYS:BRK.B. A bare US ticker such as MSFT also works when it names one US listing; the answer carries the canonical id. Share classes use a dot (BRK.B); BRK-B is accepted.

        Returns:
            EquitySplits: Decoded response with header metadata.
        """
        _query: Query = []
        return await self._transport.request(
            "GET",
            encode_path("/v1/equities/{id}/splits", {"id": id}),
            _query,
            None,
            models.decode_EquitySplits,
        )

    async def technicals(
        self,
        id: str,
        *,
        acceleration: str | None = None,
        cursor: str | None = None,
        end: str | None = None,
        fast_dperiod: int | None = None,
        fast_kperiod: int | None = None,
        fast_period: int | None = None,
        function: str,
        maximum: str | None = None,
        period: int | None = None,
        signal_period: int | None = None,
        slow_dperiod: int | None = None,
        slow_kperiod: int | None = None,
        slow_period: int | None = None,
        start: str | None = None,
    ) -> models.EquityTechnicals:
        """Technical indicators of one stock

        One technical indicator of one stock, worked out from its split- and dividend-adjusted daily bars: `sma`, `ema`, `wma`, `rsi`, `macd`, `bbands`, `atr`, `stochastic`, `adx`, `dmi`, `cci`, `sar` or `stochrsi` (EODHD's names and field names). Every value is worked out from the listing's first bar with the TA-Lib method, so it does not depend on `start`; `start` and `end` only choose the dates returned. Defaults are the usual ones (RSI 14, SMA 50, MACD 12/26/9). Oldest date first, up to 5,000 rows a page with `next_cursor`; a cursor that no longer matches the prices is 409 cursor_expired. A listing with too few bars is 404 not_covered. One call a page.

        Stability: stable.

        Args:
            id: Required path parameter. Listing id: the exchange's four-letter code, a colon and the ticker, for example XNAS:MSFT or XNYS:BRK.B. A bare US ticker such as MSFT also works when it names one US listing; the answer carries the canonical id. Share classes use a dot (BRK.B); BRK-B is accepted.
            acceleration: Optional query parameter. `sar` acceleration factor, 0.001 to 1 (up to 4 decimals), default 0.02.
            cursor: Optional query parameter. The `next_cursor` of the previous page.
            end: Optional query parameter. Last date to return (inclusive).
            fast_dperiod: Optional query parameter. `stochrsi` %D average, 2 to 400, default 3.
            fast_kperiod: Optional query parameter. `stochastic` fast %K window, or `stochrsi` RSI period and %K window, 2 to 400, default 14.
            fast_period: Optional query parameter. `macd` fast EMA, 2 to 400, default 12. Less than `slow_period`.
            function: Required query parameter. `sma`, `ema`, `wma`, `rsi`, `macd`, `bbands`, `atr`, `stochastic`, `adx`, `dmi`, `cci`, `sar` or `stochrsi`. Each is worked out from the listing's first bar, so a value does not change with `start`.
            maximum: Optional query parameter. `sar` largest acceleration factor, 0.001 to 1, default 0.2. At least `acceleration`.
            period: Optional query parameter. Bars in the window, 2 to 400, for `sma`, `ema`, `wma`, `rsi`, `bbands`, `atr`, `adx`, `dmi` and `cci`. Defaults: 50 for `sma`, `ema` and `wma`, 14 for `rsi`, `atr`, `adx` and `dmi`, 20 for `bbands` and `cci`.
            signal_period: Optional query parameter. `macd` signal EMA, 2 to 400, default 9.
            slow_dperiod: Optional query parameter. `stochastic` %D average, 2 to 400, default 3.
            slow_kperiod: Optional query parameter. `stochastic` slow %K average, 2 to 400, default 3.
            slow_period: Optional query parameter. `macd` slow EMA, 2 to 400, default 26.
            start: Optional query parameter. First date to return (inclusive). The calculation starts at the first bar.

        Returns:
            EquityTechnicals: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query(
                "acceleration", acceleration, "single", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(
            encode_query(
                "fast_dperiod", fast_dperiod, "single", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query(
                "fast_kperiod", fast_kperiod, "single", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query(
                "fast_period", fast_period, "single", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query("function", function, "single", required=True, decimal=False)
        )
        _query.extend(
            encode_query("maximum", maximum, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("period", period, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "signal_period", signal_period, "single", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query(
                "slow_dperiod", slow_dperiod, "single", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query(
                "slow_kperiod", slow_kperiod, "single", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query(
                "slow_period", slow_period, "single", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        return await self._transport.request(
            "GET",
            encode_path("/v1/equities/{id}/technicals", {"id": id}),
            _query,
            None,
            models.decode_EquityTechnicals,
        )

    def technicals_iter(
        self,
        id: str,
        *,
        acceleration: str | None = None,
        cursor: str | None = None,
        end: str | None = None,
        fast_dperiod: int | None = None,
        fast_kperiod: int | None = None,
        fast_period: int | None = None,
        function: str,
        maximum: str | None = None,
        period: int | None = None,
        signal_period: int | None = None,
        slow_dperiod: int | None = None,
        slow_kperiod: int | None = None,
        slow_period: int | None = None,
        start: str | None = None,
    ) -> AsyncIterator[models.TechnicalValue]:
        """Technical indicators of one stock

        One technical indicator of one stock, worked out from its split- and dividend-adjusted daily bars: `sma`, `ema`, `wma`, `rsi`, `macd`, `bbands`, `atr`, `stochastic`, `adx`, `dmi`, `cci`, `sar` or `stochrsi` (EODHD's names and field names). Every value is worked out from the listing's first bar with the TA-Lib method, so it does not depend on `start`; `start` and `end` only choose the dates returned. Defaults are the usual ones (RSI 14, SMA 50, MACD 12/26/9). Oldest date first, up to 5,000 rows a page with `next_cursor`; a cursor that no longer matches the prices is 409 cursor_expired. A listing with too few bars is 404 not_covered. One call a page.

        Stability: stable.

        Args:
            id: Required path parameter. Listing id: the exchange's four-letter code, a colon and the ticker, for example XNAS:MSFT or XNYS:BRK.B. A bare US ticker such as MSFT also works when it names one US listing; the answer carries the canonical id. Share classes use a dot (BRK.B); BRK-B is accepted.
            acceleration: Optional query parameter. `sar` acceleration factor, 0.001 to 1 (up to 4 decimals), default 0.02.
            cursor: Optional query parameter. The `next_cursor` of the previous page.
            end: Optional query parameter. Last date to return (inclusive).
            fast_dperiod: Optional query parameter. `stochrsi` %D average, 2 to 400, default 3.
            fast_kperiod: Optional query parameter. `stochastic` fast %K window, or `stochrsi` RSI period and %K window, 2 to 400, default 14.
            fast_period: Optional query parameter. `macd` fast EMA, 2 to 400, default 12. Less than `slow_period`.
            function: Required query parameter. `sma`, `ema`, `wma`, `rsi`, `macd`, `bbands`, `atr`, `stochastic`, `adx`, `dmi`, `cci`, `sar` or `stochrsi`. Each is worked out from the listing's first bar, so a value does not change with `start`.
            maximum: Optional query parameter. `sar` largest acceleration factor, 0.001 to 1, default 0.2. At least `acceleration`.
            period: Optional query parameter. Bars in the window, 2 to 400, for `sma`, `ema`, `wma`, `rsi`, `bbands`, `atr`, `adx`, `dmi` and `cci`. Defaults: 50 for `sma`, `ema` and `wma`, 14 for `rsi`, `atr`, `adx` and `dmi`, 20 for `bbands` and `cci`.
            signal_period: Optional query parameter. `macd` signal EMA, 2 to 400, default 9.
            slow_dperiod: Optional query parameter. `stochastic` %D average, 2 to 400, default 3.
            slow_kperiod: Optional query parameter. `stochastic` slow %K average, 2 to 400, default 3.
            slow_period: Optional query parameter. `macd` slow EMA, 2 to 400, default 26.
            start: Optional query parameter. First date to return (inclusive). The calculation starts at the first bar.

        Returns:
            AsyncIterator[TechnicalValue]: Items yielded lazily across pages.
        """

        async def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.TechnicalValue], str | None]:
            result = await self.technicals(
                id=id,
                acceleration=acceleration,
                cursor=next_cursor,
                end=end,
                fast_dperiod=fast_dperiod,
                fast_kperiod=fast_kperiod,
                fast_period=fast_period,
                function=function,
                maximum=maximum,
                period=period,
                signal_period=signal_period,
                slow_dperiod=slow_dperiod,
                slow_kperiod=slow_kperiod,
                slow_period=slow_period,
                start=start,
            )
            return [item for item in result.values], result.next_cursor

        return iterate_async(page, cursor)

    async def valuation(self, id: str) -> models.EquityValuation:
        """Market cap, P/E, P/S, P/B and dividend yield of one stock

        Market cap (latest price times shares outstanding), P/E (latest price over trailing 12-month diluted EPS from company filings, GAAP or IFRS as reported), P/S (market cap over trailing 12-month revenue), P/B (market cap over total equity of the latest balance sheet) and dividend yield (trailing 12-month dividends per share over the price, in percent) of one US or Korean listing, with the inputs and the dates they are as of. Korea has P/E only for now; market cap, P/S, P/B and yield come with share counts and dividends. A figure that cannot be worked out correctly is left out, never sent as 0: market cap after a split since the share count, for several share classes whose cover page gives no count for each, and for a depositary receipt or foreign filer; P/E when EPS is negative or under 0.01, reported in another currency, or for a depositary receipt. Another class of a company, such as a preferred line, has no figures of its own and shows none. A listing outside the US and Korea, or without a clean company match, is 404 not_covered. One call.

        Stability: stable.

        Args:
            id: Required path parameter. Listing id: the exchange's four-letter code, a colon and the ticker, for example XNAS:MSFT or XNYS:BRK.B. A bare US ticker such as MSFT also works when it names one US listing; the answer carries the canonical id. Share classes use a dot (BRK.B); BRK-B is accepted.

        Returns:
            EquityValuation: Decoded response with header metadata.
        """
        _query: Query = []
        return await self._transport.request(
            "GET",
            encode_path("/v1/equities/{id}/valuation", {"id": id}),
            _query,
            None,
            models.decode_EquityValuation,
        )

    async def valuation_history(self, id: str) -> models.EquityValuationHistory:
        """Valuation history of one stock

        Market cap, P/E, P/S, P/B and dividend yield at every fiscal period end (quarter or year end) of one US or Korean listing, oldest first. Each point is the closing price on or just before that day, adjusted for splits only, and the figures filed for that period (trailing 12-month EPS, revenue and dividends, total equity, the nearest share count), so a later restatement is in it. A figure that cannot be worked out is left out, never sent as 0, by the same rules as the valuation. History: everything, for every account. A listing outside the US and Korea, or without a clean company match, is 404 not_covered. One call.

        Stability: stable.

        Args:
            id: Required path parameter. Listing id: the exchange's four-letter code, a colon and the ticker, for example XNAS:MSFT or XNYS:BRK.B. A bare US ticker such as MSFT also works when it names one US listing; the answer carries the canonical id. Share classes use a dot (BRK.B); BRK-B is accepted.

        Returns:
            EquityValuationHistory: Decoded response with header metadata.
        """
        _query: Query = []
        return await self._transport.request(
            "GET",
            encode_path("/v1/equities/{id}/valuation/history", {"id": id}),
            _query,
            None,
            models.decode_EquityValuationHistory,
        )

    async def list_symbols(
        self,
        *,
        cursor: str | None = None,
        mic: str,
        status: str | None = None,
        type: str | None = None,
    ) -> models.EquitySymbolList:
        """Stocks and ETFs listed on one exchange

        Every stock and ETF we list on one exchange, by its four-letter code `mic` (for example XIDX): id, ticker, name, type, currency, exchange, country, and ISIN, FIGI and CIK where known, in the order of the ids. Optional `type`. `status` `delisted` lists the names that left the exchange instead; they carry an ISIN only where our symbol list gave one, and no FIGI or CIK. Up to 1,000 a page, with `next_cursor`. Read from our own symbol list. Nothing to list is 404 not_found. One call a page.

        Stability: stable.

        Args:
            cursor: Optional query parameter. `next_cursor` of the previous page, with the same other parameters.
            mic: Required query parameter. The exchange's four-letter code, any case (for example XIDX).
            status: Optional query parameter. `delisted` lists the names that left the exchange (recorded from 27 October 2026) in place of those listed now. A delisted name carries an ISIN only where our symbol list gave one, and no FIGI or CIK.
            type: Optional query parameter. Only this kind of listing.

        Returns:
            EquitySymbolList: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("mic", mic, "single", required=True, decimal=False))
        _query.extend(
            encode_query("status", status, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("type", type, "single", required=False, decimal=False)
        )
        return await self._transport.request(
            "GET",
            encode_path("/v1/equities/symbols", {}),
            _query,
            None,
            models.decode_EquitySymbolList,
        )

    def list_symbols_iter(
        self,
        *,
        cursor: str | None = None,
        mic: str,
        status: str | None = None,
        type: str | None = None,
    ) -> AsyncIterator[models.ListedSecurity]:
        """Stocks and ETFs listed on one exchange

        Every stock and ETF we list on one exchange, by its four-letter code `mic` (for example XIDX): id, ticker, name, type, currency, exchange, country, and ISIN, FIGI and CIK where known, in the order of the ids. Optional `type`. `status` `delisted` lists the names that left the exchange instead; they carry an ISIN only where our symbol list gave one, and no FIGI or CIK. Up to 1,000 a page, with `next_cursor`. Read from our own symbol list. Nothing to list is 404 not_found. One call a page.

        Stability: stable.

        Args:
            cursor: Optional query parameter. `next_cursor` of the previous page, with the same other parameters.
            mic: Required query parameter. The exchange's four-letter code, any case (for example XIDX).
            status: Optional query parameter. `delisted` lists the names that left the exchange (recorded from 27 October 2026) in place of those listed now. A delisted name carries an ISIN only where our symbol list gave one, and no FIGI or CIK.
            type: Optional query parameter. Only this kind of listing.

        Returns:
            AsyncIterator[ListedSecurity]: Items yielded lazily across pages.
        """

        async def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.ListedSecurity], str | None]:
            result = await self.list_symbols(
                cursor=next_cursor, mic=mic, status=status, type=type
            )
            return [item for item in result.symbols], result.next_cursor

        return iterate_async(page, cursor)

    async def search(
        self,
        *,
        cik: str | None = None,
        country: str | None = None,
        cursor: str | None = None,
        figi: str | None = None,
        isin: str | None = None,
        q: str | None = None,
        type: str | None = None,
    ) -> models.EquitySearchResults:
        """Search stocks by ticker, name or identifier

        Listings whose ticker or name starts with `q`, any case: an exact ticker first, then other tickers, then names. Or send `isin`, `figi` or `cik` in place of `q`: every stock carrying that identifier, with its identifiers and `status`; none is 404 not_found. A delisted stock carries an ISIN only where our symbol list gave one and never a FIGI or CIK, so a FIGI or CIK search does not find it. Optional `country` (three letters) and `type` filters. Up to 50 a page, with `next_cursor`. Read from our own symbol list, so it is open to every account and counts one call.

        Stability: stable.

        Args:
            cik: Optional query parameter. Every stock of the company with this SEC Central Index Key.
            country: Optional query parameter. Only listings in this country, three letters (USA, KOR).
            cursor: Optional query parameter. `next_cursor` of the previous page, with the same other parameters.
            figi: Optional query parameter. Every stock whose listing, composite or share class FIGI is this one.
            isin: Optional query parameter. Every stock with this ISIN, any case, in the order of the ids.
            q: Optional query parameter. Start of a ticker or of a company name, any case, at least 2 characters (for example `ms` or `micro`). Order: the exact ticker, other tickers, the start of a name, then the start of a later word of a name; US primary listings first within each. Give exactly one of `q`, `isin`, `figi` and `cik`.
            type: Optional query parameter. Only this kind of listing.

        Returns:
            EquitySearchResults: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(encode_query("cik", cik, "single", required=False, decimal=False))
        _query.extend(
            encode_query("country", country, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("figi", figi, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("isin", isin, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("q", q, "single", required=False, decimal=False))
        _query.extend(
            encode_query("type", type, "single", required=False, decimal=False)
        )
        return await self._transport.request(
            "GET",
            encode_path("/v1/equities/search", {}),
            _query,
            None,
            models.decode_EquitySearchResults,
        )

    def search_iter(
        self,
        *,
        cik: str | None = None,
        country: str | None = None,
        cursor: str | None = None,
        figi: str | None = None,
        isin: str | None = None,
        q: str | None = None,
        type: str | None = None,
    ) -> AsyncIterator[models.EquitySearchResult]:
        """Search stocks by ticker, name or identifier

        Listings whose ticker or name starts with `q`, any case: an exact ticker first, then other tickers, then names. Or send `isin`, `figi` or `cik` in place of `q`: every stock carrying that identifier, with its identifiers and `status`; none is 404 not_found. A delisted stock carries an ISIN only where our symbol list gave one and never a FIGI or CIK, so a FIGI or CIK search does not find it. Optional `country` (three letters) and `type` filters. Up to 50 a page, with `next_cursor`. Read from our own symbol list, so it is open to every account and counts one call.

        Stability: stable.

        Args:
            cik: Optional query parameter. Every stock of the company with this SEC Central Index Key.
            country: Optional query parameter. Only listings in this country, three letters (USA, KOR).
            cursor: Optional query parameter. `next_cursor` of the previous page, with the same other parameters.
            figi: Optional query parameter. Every stock whose listing, composite or share class FIGI is this one.
            isin: Optional query parameter. Every stock with this ISIN, any case, in the order of the ids.
            q: Optional query parameter. Start of a ticker or of a company name, any case, at least 2 characters (for example `ms` or `micro`). Order: the exact ticker, other tickers, the start of a name, then the start of a later word of a name; US primary listings first within each. Give exactly one of `q`, `isin`, `figi` and `cik`.
            type: Optional query parameter. Only this kind of listing.

        Returns:
            AsyncIterator[EquitySearchResult]: Items yielded lazily across pages.
        """

        async def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.EquitySearchResult], str | None]:
            result = await self.search(
                cik=cik,
                country=country,
                cursor=next_cursor,
                figi=figi,
                isin=isin,
                q=q,
                type=type,
            )
            return [item for item in result.results], result.next_cursor

        return iterate_async(page, cursor)


class AsyncEvents:
    def __init__(self, transport: AsyncTransport) -> None:
        self._transport = transport

    async def get(self, event_id: str) -> models.EventDetail:
        """Get Delivery Event

        One delivery event by ID.

        Stability: stable.

        Args:
            event_id: Required path parameter. Event ID (UUID).

        Returns:
            EventDetail: Decoded response with header metadata.
        """
        _query: Query = []
        return await self._transport.request(
            "GET",
            encode_path("/v1/events/{event_id}", {"event_id": event_id}),
            _query,
            None,
            models.decode_EventDetail,
        )

    async def list(
        self,
        *,
        countries: builtins.list[str] | None = None,
        cursor: str | None = None,
        limit: int | None = None,
    ) -> models.EventsPage:
        """List Delivery Events

        A page of delivery events, oldest first. `next_cursor` is null at the head.

        Stability: stable.

        Args:
            countries: Optional query parameter. Uppercase three-letter country codes (EMU for the euro area). Omit for all.
            cursor: Optional query parameter. Event position to read from: the cursor or next_cursor of an earlier page.
            limit: Optional query parameter. Maximum events per page.

        Returns:
            EventsPage: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query(
                "countries", countries, "repeat", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        return await self._transport.request(
            "GET", encode_path("/v1/events", {}), _query, None, models.decode_EventsPage
        )

    def list_iter(
        self,
        *,
        countries: builtins.list[str] | None = None,
        cursor: str | None = None,
        limit: int | None = None,
    ) -> AsyncIterator[models.DeliveryEvent]:
        """List Delivery Events

        A page of delivery events, oldest first. `next_cursor` is null at the head.

        Stability: stable.

        Args:
            countries: Optional query parameter. Uppercase three-letter country codes (EMU for the euro area). Omit for all.
            cursor: Optional query parameter. Event position to read from: the cursor or next_cursor of an earlier page.
            limit: Optional query parameter. Maximum events per page.

        Returns:
            AsyncIterator[DeliveryEvent]: Items yielded lazily across pages.
        """

        async def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.DeliveryEvent], str | None]:
            result = await self.list(
                countries=countries, cursor=next_cursor, limit=limit
            )
            return [item for item in result.events], result.next_cursor

        return iterate_async(page, cursor)


class AsyncFilings:
    def __init__(self, transport: AsyncTransport) -> None:
        self._transport = transport

    async def as_reported(self, filing_id: str) -> models.AsReportedPage:
        """Get financials as reported

        The financial facts of one filing exactly as the company tagged them, with the filing's own concept names and no standardisation. US filings list every concept in SEC companyfacts (not the dimensional facts, and not the company's own extension concepts, which companyfacts leaves out). Korean filings list every account line DART gives a concept id (`account_id`), labelled with its Korean name. Japanese filings list every numeric element of the filing without a dimension, by its EDINET element id, labelled with its Japanese item name. EU, EEA and UK filings (ESEF) list every numeric fact without a dimension, by its concept name, with no label. Taiwan gives no concept names and is not served (`404 as_reported_unavailable`). Each concept lists the standard items it feeds in `standard_items`, `[]` when none. Values are what was tagged, so a payment is positive and a change in an asset is an increase. `filing_id` combines the company id and the registry's accession number, for example `usa:0000320193:0000320193-25-000079`.

        Stability: stable.

        Args:
            filing_id: Required path parameter. A filing id, such as usa:0000320193:0000320193-25-000079.

        Returns:
            AsReportedPage: Decoded response with header metadata.
        """
        _query: Query = []
        return await self._transport.request(
            "GET",
            encode_path(
                "/v1/filings/{filing_id}/financials/as-reported",
                {"filing_id": filing_id},
            ),
            _query,
            None,
            models.decode_AsReportedPage,
        )

    async def company(
        self, company_id: str, *, as_of: str | None = None, lang: str | None = None
    ) -> models.CompanyWithListings:
        """Get a company

        A company's identity, reporting standard, name history, securities and related companies. `id` is the company id search returned, for example `usa:0000320193`; a ticker alias such as `usa:AAPL` is accepted and resolves to it. `fiscal_year_end` is `MMDD`.

        Stability: stable.

        Args:
            company_id: Required path parameter. A company id such as usa:0000789019, or a ticker alias such as usa:MSFT.
            as_of: Optional query parameter.
            lang: Optional query parameter.

        Returns:
            CompanyWithListings: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("as_of", as_of, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("lang", lang, "single", required=False, decimal=False)
        )
        return await self._transport.request(
            "GET",
            encode_path("/v1/companies/{company_id}", {"company_id": company_id}),
            _query,
            None,
            models.decode_CompanyWithListings,
        )

    async def financials(
        self,
        company_id: str,
        *,
        as_of: str | None = None,
        basis: str | None = None,
        fields: str | None = None,
        fiscal_year: int | None = None,
        growth: bool | None = None,
        period: str | None = None,
        segments: bool | None = None,
        statement: str | None = None,
        version: str | None = None,
    ) -> models.Financials:
        """Get financials

        Standard financial items for a company's fiscal periods, newest first, in the filing's own currency without conversion. Pick items with `fields` or `statement`, the period with `period` and `fiscal_year`, and the figures as first reported or as known on a date with `version` and `as_of`. The rows sit under `annual`, `semiannual` or `quarterly`, according to `period`. `segments=true` adds the company's segments. An annual period shows the figure in its own annual report; a later filing's different figure is listed in the row's `restated`, keyed by item. `fy` is the calendar year in which the fiscal year ends, and a year end on 1 to 7 January counts as the year before.

        Stability: stable.

        Args:
            company_id: Required path parameter. A company id such as usa:0000789019, or a ticker alias such as usa:MSFT.
            as_of: Optional query parameter.
            basis: Optional query parameter.
            fields: Optional query parameter.
            fiscal_year: Optional query parameter.
            growth: Optional query parameter. `true` adds `growth` to each annual, semiannual or quarterly row: the year on year change of each item, computed by Narwhal. `period=ttm` rows carry it without asking.
            period: Optional query parameter.
            segments: Optional query parameter. `true` adds `segments`: the revenue, operating income, assets, capex, depreciation, goodwill and long-lived assets that filers break down by segment, product or geography, for the periods in the answer. Labels are the company's own, in the filing's language, and each figure carries its `currency`. A figure is given as filed in the report of its own period (`value`, `filing_id`) and, where a later filing changed it, as `restated` with that filing; `version=first_reported` gives the figures as filed only. A period whose report has not been read for segments is named in `segments_unread`, and its rows come from later filings. A company of a country the breakdown does not cover is 404 `not_covered`.
            statement: Optional query parameter.
            version: Optional query parameter.

        Returns:
            Financials: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("as_of", as_of, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("basis", basis, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("fields", fields, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "fiscal_year", fiscal_year, "single", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query("growth", growth, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("period", period, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("segments", segments, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "statement", statement, "single", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query("version", version, "single", required=False, decimal=False)
        )
        return await self._transport.request(
            "GET",
            encode_path(
                "/v1/companies/{company_id}/financials", {"company_id": company_id}
            ),
            _query,
            None,
            models.decode_Financials,
        )

    async def screen_filters(self) -> models.ScreenFilters:
        """List the screener's fields and limits

        Every field a screen can filter, order and return, with its type, unit and operators, the bases, the currencies and registries the screener holds, and its limits. Free: this route is not charged.

        Stability: stable.

        Returns:
            ScreenFilters: Decoded response with header metadata.
        """
        _query: Query = []
        return await self._transport.request(
            "GET",
            encode_path("/v1/companies/screen/filters", {}),
            _query,
            None,
            models.decode_ScreenFilters,
        )

    async def list_company_funds(
        self,
        company_id: str,
        *,
        cursor: str | None = None,
        limit: int | None = None,
        period: str | None = None,
    ) -> models.CompanyFundsPage:
        """List the funds that hold a company

        The ETFs and funds that reported a position in a company on Form N-PORT, largest value first. Each row is one position of one fund, from that fund's report.

        Stability: stable.

        Args:
            company_id: Required path parameter. A company id such as usa:0000789019, or a ticker alias such as usa:MSFT.
            cursor: Optional query parameter.
            limit: Optional query parameter.
            period: Optional query parameter.

        Returns:
            CompanyFundsPage: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("period", period, "single", required=False, decimal=False)
        )
        return await self._transport.request(
            "GET",
            encode_path("/v1/companies/{company_id}/funds", {"company_id": company_id}),
            _query,
            None,
            models.decode_CompanyFundsPage,
        )

    def list_company_funds_iter(
        self,
        company_id: str,
        *,
        cursor: str | None = None,
        limit: int | None = None,
        period: str | None = None,
    ) -> AsyncIterator[models.CompanyFund]:
        """List the funds that hold a company

        The ETFs and funds that reported a position in a company on Form N-PORT, largest value first. Each row is one position of one fund, from that fund's report.

        Stability: stable.

        Args:
            company_id: Required path parameter. A company id such as usa:0000789019, or a ticker alias such as usa:MSFT.
            cursor: Optional query parameter.
            limit: Optional query parameter.
            period: Optional query parameter.

        Returns:
            AsyncIterator[CompanyFund]: Items yielded lazily across pages.
        """

        async def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.CompanyFund], str | None]:
            result = await self.list_company_funds(
                company_id=company_id, cursor=next_cursor, limit=limit, period=period
            )
            return [item for item in result.funds], result.next_cursor

        return iterate_async(page, cursor)

    async def list_fund_holdings(
        self,
        fund_id: str,
        *,
        as_of: str | None = None,
        asset_class: str | None = None,
        cursor: str | None = None,
        limit: int | None = None,
        period: str | None = None,
    ) -> models.FundHoldingsPage:
        """List what an ETF or fund holds

        Every holding one ETF or fund reported on Form N-PORT, largest value first, with the fund's totals and its composition by asset class. `fund_id` is a series id, a ticker or a listing id. One report at a time.

        Stability: stable.

        Args:
            fund_id: Required path parameter. Fund id: a series id, a registrant CIK, a fund ticker or a listing id, for example S000002839 or SPY.
            as_of: Optional query parameter.
            asset_class: Optional query parameter.
            cursor: Optional query parameter.
            limit: Optional query parameter.
            period: Optional query parameter.

        Returns:
            FundHoldingsPage: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("as_of", as_of, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "asset_class", asset_class, "single", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("period", period, "single", required=False, decimal=False)
        )
        return await self._transport.request(
            "GET",
            encode_path("/v1/funds/{fund_id}/holdings", {"fund_id": fund_id}),
            _query,
            None,
            models.decode_FundHoldingsPage,
        )

    def list_fund_holdings_iter(
        self,
        fund_id: str,
        *,
        as_of: str | None = None,
        asset_class: str | None = None,
        cursor: str | None = None,
        limit: int | None = None,
        period: str | None = None,
    ) -> AsyncIterator[models.FundHolding]:
        """List what an ETF or fund holds

        Every holding one ETF or fund reported on Form N-PORT, largest value first, with the fund's totals and its composition by asset class. `fund_id` is a series id, a ticker or a listing id. One report at a time.

        Stability: stable.

        Args:
            fund_id: Required path parameter. Fund id: a series id, a registrant CIK, a fund ticker or a listing id, for example S000002839 or SPY.
            as_of: Optional query parameter.
            asset_class: Optional query parameter.
            cursor: Optional query parameter.
            limit: Optional query parameter.
            period: Optional query parameter.

        Returns:
            AsyncIterator[FundHolding]: Items yielded lazily across pages.
        """

        async def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.FundHolding], str | None]:
            result = await self.list_fund_holdings(
                fund_id=fund_id,
                as_of=as_of,
                asset_class=asset_class,
                cursor=next_cursor,
                limit=limit,
                period=period,
            )
            return [item for item in result.holdings], result.next_cursor

        return iterate_async(page, cursor)

    async def screen_companies(
        self,
        *,
        as_of: str | None | Unset = UNSET,
        basis: str | None | Unset = UNSET,
        currency: str | None | Unset = UNSET,
        cursor: str | None | Unset = UNSET,
        fields: builtins.list[str] | None | Unset = UNSET,
        filters: object | None | Unset = UNSET,
        lang: str | None | Unset = UNSET,
        limit: int | None | Unset = UNSET,
        order: str | None | Unset = UNSET,
        order_by: str | None | Unset = UNSET,
    ) -> models.ScreenPage:
        """Screen companies by their fundamentals

        Find listed companies by their fundamentals across the filings registries: a list of `filters` on the fields from the filter list, `basis` (`annual` by default, `quarterly` or `ttm`), an optional order and the fields to return. 25 companies a page by default, at most 100. Paged with `next_cursor`. `filed_on` is the date of the company's own annual report that the row's figures come from. Amounts are in the company's own currency; the `_usd` fields convert them. The price depends on the companies returned: one call for every 10, rounded up.

        Stability: stable.

        Args:
            as_of: Optional body parameter. Screen the companies as they stood on this day: each company's newest row built from filings made by then, from 2010-01-31 on. Rows are kept for month ends, so a filing shows from the month end after it was made (never earlier). Only companies that are listed today are covered, and a company whose newest figures end more than 18 months before the day is left out. The price fields (`close`, `market_cap`, the price ratios and yields) are not kept and cannot be used with it.
            basis: Optional body parameter. Which row of each company to screen: `annual`: The newest fiscal year. Flows cover the year; balances are at its end.; `quarterly`: The newest quarter. Flows cover that quarter alone (a fourth quarter that is not filed on its own is the year minus the first three); balances are at its end. Growth is against the same quarter a year before. A company that files only annually has no quarterly row.; `ttm`: The last four quarters added up (the fiscal year itself for a company that files only annually or whose quarters are not four in a row); balances are at the end of the last quarter. Growth is against the four quarters ending a year before. Price ratios, where offered, use this basis whatever row is asked for.
            currency: Optional body parameter. Only companies that report in this currency. Amounts are not converted, so a filter or order on an amount or per-share field needs one currency here or a `currency` `eq` filter.
            cursor: Optional body parameter.
            fields: Optional body parameter. Numeric fields to return. Default: the ones filtered or ordered on.
            filters: Optional body parameter.
            lang: Optional body parameter.
            limit: Optional body parameter.
            order: Optional body parameter.
            order_by: Optional body parameter. A numeric field. Default: company id.

        Returns:
            ScreenPage: Decoded response with header metadata.
        """
        _query: Query = []
        return await self._transport.request(
            "POST",
            encode_path("/v1/companies/screen", {}),
            _query,
            encode_body(
                {
                    "as_of": as_of,
                    "basis": basis,
                    "currency": currency,
                    "cursor": cursor,
                    "fields": fields,
                    "filters": filters,
                    "lang": lang,
                    "limit": limit,
                    "order": order,
                    "order_by": order_by,
                }
            ),
            models.decode_ScreenPage,
        )

    async def search_companies(
        self,
        *,
        as_of: str | None = None,
        country: str | None = None,
        lang: str | None = None,
        limit: int | None = None,
        q: str | None = None,
        registry: str | None = None,
    ) -> models.CompanySearchPage:
        """Search companies

        Find companies by name, ticker or code, with optional `country` and `registry` filters. `registry` is where the company files, the regulator or register it reports to; it is the prefix of the company `id`. `country` is where the company is incorporated. The two can differ: a company in the `gbr` registry is not always incorporated in the UK. `as_of` selects the ticker in force on a date. Each company carries `matched`, which says whether `id`, `code`, `name`, `former_code` or `former_name` matched. Without `q` the answer also holds `coverage`, the number of companies loaded per registry.

        Stability: stable.

        Args:
            as_of: Optional query parameter.
            country: Optional query parameter. Where the company is incorporated, as a three-letter ISO 3166-1 code. Not the same as `registry`.
            lang: Optional query parameter.
            limit: Optional query parameter.
            q: Optional query parameter.
            registry: Optional query parameter. Where the company files its reports, which is the prefix of its id. Not the same as `country`.

        Returns:
            CompanySearchPage: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("as_of", as_of, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("country", country, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("lang", lang, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("q", q, "single", required=False, decimal=False))
        _query.extend(
            encode_query("registry", registry, "single", required=False, decimal=False)
        )
        return await self._transport.request(
            "GET",
            encode_path("/v1/companies", {}),
            _query,
            None,
            models.decode_CompanySearchPage,
        )

    async def search_line_items(
        self,
        *,
        end_date: str | None | Unset = UNSET,
        limit: int | None | Unset = UNSET,
        line_items: builtins.list[str],
        period: str | None | Unset = UNSET,
        start_date: str | None | Unset = UNSET,
        tickers: builtins.list[str],
    ) -> models.LineItemsPage:
        """Get chosen line items for up to 10 companies

        Chosen financial line items for up to 10 `tickers` in one request: the periods of each company, newest first. A line item is a standard item or, for a company of the US, Korea, Japan, the EU, the EEA or the UK, the name of any concept its filings report, as `filings_get_as_reported` lists it (Taiwan companies take standard items only). Tickers that match no company are listed in `not_found`. One call for each company found.

        Stability: stable.

        Args:
            end_date: Optional body parameter. Only periods ending on or before this day.
            limit: Optional body parameter. Periods per company, newest first. Default: 1, or every period in the date range (at most 40) when a date is given.
            line_items: Required body parameter. Standard item names, as `fields` of the financials route, or the name of any concept the company reports, exactly as `filings_get_as_reported` lists it (`PaymentsForProceedsFromOtherInvestingActivities`; companies of the US, Korea, Japan, the EU, the EEA and the UK; Taiwan companies take standard items only). A name that is neither is `unknown_field`. A concept figure is the one the period's own filing gives for that period, in the concept's own unit (named in the row's `units`); it works with `period` annual, semiannual and quarterly, not ttm.
            period: Optional body parameter. `ttm` is the last four quarters added up at each quarter end (balance-sheet items are those of the last quarter; a company that files only annually gets its fiscal years). The others are as on the financials route.
            start_date: Optional body parameter. Only periods ending on or after this day.
            tickers: Required body parameter. Company ids (usa:0000320193), registry tickers (usa:AAPL, jpn:7203) or bare US tickers (AAPL).

        Returns:
            LineItemsPage: Decoded response with header metadata.
        """
        _query: Query = []
        return await self._transport.request(
            "POST",
            encode_path("/v1/companies/line-items", {}),
            _query,
            encode_body(
                {
                    "end_date": end_date,
                    "limit": limit,
                    "line_items": line_items,
                    "period": period,
                    "start_date": start_date,
                    "tickers": tickers,
                }
            ),
            models.decode_LineItemsPage,
        )


class AsyncFunds:
    def __init__(self, transport: AsyncTransport) -> None:
        self._transport = transport

    async def bars(
        self,
        id: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        interval: str | None = None,
        start: str | None = None,
    ) -> models.EquityBars:
        """Price bars of one fund

        Bars, oldest first, in the stock bar shape, as `1d` (default), `1m`, `5m`, `15m`, `1h`, `1w` or `1mo`. A mutual fund's daily bar is its daily NAV (open, high, low and close are the NAV, no volume); it has no intraday bars (400 invalid_interval). Intraday bars are for ETFs only. History: everything, for every account. Up to 5,000 bars a page, with `next_cursor`; a cursor that no longer matches the prices is 409 cursor_expired. One call a page.

        Stability: stable.

        Args:
            id: Required path parameter. Fund id. An ETF is its listing id: the exchange's four-letter code, a colon and the ticker (ARCX:SPY). A mutual fund is FUND, a colon and its ticker (FUND:VFIAX). A bare US ticker such as SPY also works when it names one US listing; the answer carries the canonical id.
            cursor: Optional query parameter. `next_cursor` of the previous page, with the same other parameters. A cursor stops working when the prices behind it changed (a split or dividend): 409 cursor_expired.
            end: Optional query parameter. Last bar. `1d`: a date, inclusive; left out means the latest session whose bar is out. `1m`, `5m`, `15m`, `1h`: a UTC time, exclusive; left out means now, or five days after `start`. At most 5 days between `start` and `end` for these (400 range_too_large). `1w`, `1mo`: a date, inclusive.
            interval: Optional query parameter. `1d` (one bar per session; a mutual fund's bar is its daily NAV), `1m`, `5m`, `15m` or `1h` (ETFs only; `5m`, `15m` and `1h` are built from the one-minute bars, buckets start at the session open), `1w` (Monday to Sunday) or `1mo` (calendar month; both built from the daily bars, also for a mutual fund). A bucket still forming is not shown. Anything else is 400 invalid_interval.
            start: Optional query parameter. First bar. `1d`: a date (YYYY-MM-DD), inclusive; left out means the oldest bar there is. `1m`, `5m`, `15m`, `1h`: a UTC time (YYYY-MM-DDTHH:MM:SSZ, or a date for 00:00 UTC), inclusive; left out means one day before `end`. `1w`, `1mo`: a date.

        Returns:
            EquityBars: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(
            encode_query("interval", interval, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        return await self._transport.request(
            "GET",
            encode_path("/v1/funds/{id}/bars", {"id": id}),
            _query,
            None,
            models.decode_EquityBars,
        )

    def bars_iter(
        self,
        id: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        interval: str | None = None,
        start: str | None = None,
    ) -> AsyncIterator[models.EquityBar]:
        """Price bars of one fund

        Bars, oldest first, in the stock bar shape, as `1d` (default), `1m`, `5m`, `15m`, `1h`, `1w` or `1mo`. A mutual fund's daily bar is its daily NAV (open, high, low and close are the NAV, no volume); it has no intraday bars (400 invalid_interval). Intraday bars are for ETFs only. History: everything, for every account. Up to 5,000 bars a page, with `next_cursor`; a cursor that no longer matches the prices is 409 cursor_expired. One call a page.

        Stability: stable.

        Args:
            id: Required path parameter. Fund id. An ETF is its listing id: the exchange's four-letter code, a colon and the ticker (ARCX:SPY). A mutual fund is FUND, a colon and its ticker (FUND:VFIAX). A bare US ticker such as SPY also works when it names one US listing; the answer carries the canonical id.
            cursor: Optional query parameter. `next_cursor` of the previous page, with the same other parameters. A cursor stops working when the prices behind it changed (a split or dividend): 409 cursor_expired.
            end: Optional query parameter. Last bar. `1d`: a date, inclusive; left out means the latest session whose bar is out. `1m`, `5m`, `15m`, `1h`: a UTC time, exclusive; left out means now, or five days after `start`. At most 5 days between `start` and `end` for these (400 range_too_large). `1w`, `1mo`: a date, inclusive.
            interval: Optional query parameter. `1d` (one bar per session; a mutual fund's bar is its daily NAV), `1m`, `5m`, `15m` or `1h` (ETFs only; `5m`, `15m` and `1h` are built from the one-minute bars, buckets start at the session open), `1w` (Monday to Sunday) or `1mo` (calendar month; both built from the daily bars, also for a mutual fund). A bucket still forming is not shown. Anything else is 400 invalid_interval.
            start: Optional query parameter. First bar. `1d`: a date (YYYY-MM-DD), inclusive; left out means the oldest bar there is. `1m`, `5m`, `15m`, `1h`: a UTC time (YYYY-MM-DDTHH:MM:SSZ, or a date for 00:00 UTC), inclusive; left out means one day before `end`. `1w`, `1mo`: a date.

        Returns:
            AsyncIterator[EquityBar]: Items yielded lazily across pages.
        """

        async def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.EquityBar], str | None]:
            result = await self.bars(
                id=id, cursor=next_cursor, end=end, interval=interval, start=start
            )
            return [item for item in result.bars], result.next_cursor

        return iterate_async(page, cursor)

    async def distributions(
        self, id: str, *, cursor: str | None = None
    ) -> models.FundDistributions:
        """Distributions of one fund

        Distributions of one fund, newest ex-date first, paged. Every account gets the full history. Each request counts one call. An unknown id is 404 not_found.

        Stability: stable.

        Args:
            id: Required path parameter. Fund id. An ETF is its listing id: the exchange's four-letter code, a colon and the ticker (ARCX:SPY). A mutual fund is FUND, a colon and its ticker (FUND:VFIAX). A bare US ticker such as SPY also works when it names one US listing; the answer carries the canonical id.
            cursor: Optional query parameter.

        Returns:
            FundDistributions: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        return await self._transport.request(
            "GET",
            encode_path("/v1/funds/{id}/distributions", {"id": id}),
            _query,
            None,
            models.decode_FundDistributions,
        )

    def distributions_iter(
        self, id: str, *, cursor: str | None = None
    ) -> AsyncIterator[models.FundDistribution]:
        """Distributions of one fund

        Distributions of one fund, newest ex-date first, paged. Every account gets the full history. Each request counts one call. An unknown id is 404 not_found.

        Stability: stable.

        Args:
            id: Required path parameter. Fund id. An ETF is its listing id: the exchange's four-letter code, a colon and the ticker (ARCX:SPY). A mutual fund is FUND, a colon and its ticker (FUND:VFIAX). A bare US ticker such as SPY also works when it names one US listing; the answer carries the canonical id.
            cursor: Optional query parameter.

        Returns:
            AsyncIterator[FundDistribution]: Items yielded lazily across pages.
        """

        async def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.FundDistribution], str | None]:
            result = await self.distributions(id=id, cursor=next_cursor)
            return [item for item in result.distributions], result.next_cursor

        return iterate_async(page, cursor)

    async def price(self, id: str) -> models.FundPrice:
        """Latest price of one fund

        An ETF's last price, in the stock price shape plus `type: etf`, or a mutual fund's latest NAV (`type: mutual_fund`: `nav`, `previous_nav`, `change`, `change_percent` and the NAV's `date`; an end-of-day value, `stale` once it is older than the next business day). `change_percent` is in percent. A stock id is 404 not_found.

        Stability: stable.

        Args:
            id: Required path parameter. Fund id. An ETF is its listing id: the exchange's four-letter code, a colon and the ticker (ARCX:SPY). A mutual fund is FUND, a colon and its ticker (FUND:VFIAX). A bare US ticker such as SPY also works when it names one US listing; the answer carries the canonical id.

        Returns:
            FundPrice: Decoded response with header metadata.
        """
        _query: Query = []
        return await self._transport.request(
            "GET",
            encode_path("/v1/funds/{id}/price", {"id": id}),
            _query,
            None,
            models.decode_FundPrice,
        )

    async def prices(self, *, ids: str) -> models.FundPrices:
        """Latest prices for up to 50 funds

        Latest price of each listed fund: an ETF's last price or a mutual fund's latest NAV. One call is counted for each id that returns a price, taken in one step: if your balance cannot pay for the ids that resolved, the whole request is refused with 402 insufficient_credits. Ids that return no price are listed in `errors` and cost nothing. `change_percent` is in percent.

        Stability: stable.

        Args:
            ids: Required query parameter. Comma-separated fund ids, at most 50 after duplicates are removed. Each id follows the same rules as the single-price route. One call is counted for each id that returns a price.

        Returns:
            FundPrices: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(encode_query("ids", ids, "single", required=True, decimal=False))
        return await self._transport.request(
            "GET",
            encode_path("/v1/funds/prices", {}),
            _query,
            None,
            models.decode_FundPrices,
        )

    async def profile(self, id: str) -> models.FundProfile:
        """Profile of one fund

        The fund's symbol, name, type (`etf` or `mutual_fund`), exchange (ETFs only), country and currency. A US fund also carries what is held for it: `registration` (fund family and kinds), `prospectus` (expense ratio and fees of the share class), `portfolio` (net assets, holdings count, ten largest holdings and weights by asset class, country and sector) and, for an ETF, `performance` (returns over 1 month to 5 years). Each part has its own `as_of` date, and `derived` names the computed fields. Open to every account. A part or field that is not held is left out.

        Stability: stable.

        Args:
            id: Required path parameter. Fund id. An ETF is its listing id: the exchange's four-letter code, a colon and the ticker (ARCX:SPY). A mutual fund is FUND, a colon and its ticker (FUND:VFIAX). A bare US ticker such as SPY also works when it names one US listing; the answer carries the canonical id.

        Returns:
            FundProfile: Decoded response with header metadata.
        """
        _query: Query = []
        return await self._transport.request(
            "GET",
            encode_path("/v1/funds/{id}", {"id": id}),
            _query,
            None,
            models.decode_FundProfile,
        )

    async def splits(self, id: str) -> models.FundSplits:
        """Splits of one fund

        Share splits of one ETF or mutual fund, newest first; empty when there are none. Every account gets the full history. Each request counts one call. An unknown id is 404 not_found.

        Stability: stable.

        Args:
            id: Required path parameter. Fund id. An ETF is its listing id: the exchange's four-letter code, a colon and the ticker (ARCX:SPY). A mutual fund is FUND, a colon and its ticker (FUND:VFIAX). A bare US ticker such as SPY also works when it names one US listing; the answer carries the canonical id.

        Returns:
            FundSplits: Decoded response with header metadata.
        """
        _query: Query = []
        return await self._transport.request(
            "GET",
            encode_path("/v1/funds/{id}/splits", {"id": id}),
            _query,
            None,
            models.decode_FundSplits,
        )

    async def search(
        self,
        *,
        country: str | None = None,
        cursor: str | None = None,
        q: str,
        type: str | None = None,
    ) -> models.FundSearchResults:
        """Search ETFs and mutual funds by ticker or name

        Funds whose ticker or name starts with `q`, any case: an exact ticker first, then other tickers, then names. Optional `type` (`etf` or `mutual_fund`) and `country` (three letters) filters. Up to 50 a page, with `next_cursor`. Read from our own symbol list, so it is open to every account and counts one call.

        Stability: stable.

        Args:
            country: Optional query parameter. Only funds in this country, three letters (USA).
            cursor: Optional query parameter. `next_cursor` of the previous page, with the same other parameters.
            q: Required query parameter. Start of a ticker or of a fund name, any case, at least 2 characters (for example `vf` or `vanguard 500`). Order: the exact ticker, other tickers, the start of a name, then the start of a later word of a name.
            type: Optional query parameter. Only ETFs or only mutual funds.

        Returns:
            FundSearchResults: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("country", country, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("q", q, "single", required=True, decimal=False))
        _query.extend(
            encode_query("type", type, "single", required=False, decimal=False)
        )
        return await self._transport.request(
            "GET",
            encode_path("/v1/funds/search", {}),
            _query,
            None,
            models.decode_FundSearchResults,
        )

    def search_iter(
        self,
        *,
        country: str | None = None,
        cursor: str | None = None,
        q: str,
        type: str | None = None,
    ) -> AsyncIterator[models.FundSearchResult]:
        """Search ETFs and mutual funds by ticker or name

        Funds whose ticker or name starts with `q`, any case: an exact ticker first, then other tickers, then names. Optional `type` (`etf` or `mutual_fund`) and `country` (three letters) filters. Up to 50 a page, with `next_cursor`. Read from our own symbol list, so it is open to every account and counts one call.

        Stability: stable.

        Args:
            country: Optional query parameter. Only funds in this country, three letters (USA).
            cursor: Optional query parameter. `next_cursor` of the previous page, with the same other parameters.
            q: Required query parameter. Start of a ticker or of a fund name, any case, at least 2 characters (for example `vf` or `vanguard 500`). Order: the exact ticker, other tickers, the start of a name, then the start of a later word of a name.
            type: Optional query parameter. Only ETFs or only mutual funds.

        Returns:
            AsyncIterator[FundSearchResult]: Items yielded lazily across pages.
        """

        async def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.FundSearchResult], str | None]:
            result = await self.search(
                country=country, cursor=next_cursor, q=q, type=type
            )
            return [item for item in result.results], result.next_cursor

        return iterate_async(page, cursor)


class AsyncFx:
    def __init__(self, transport: AsyncTransport) -> None:
        self._transport = transport

    async def convert_currency(
        self, *, amount: Decimal | str, from_: str, to: str
    ) -> models.FxConversion:
        """Convert Fx

        Stability: stable.

        Args:
            amount: Required query parameter.
            from_: Required query parameter.
            to: Required query parameter.

        Returns:
            FxConversion: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("amount", amount, "single", required=True, decimal=True)
        )
        _query.extend(
            encode_query("from", from_, "single", required=True, decimal=False)
        )
        _query.extend(encode_query("to", to, "single", required=True, decimal=False))
        return await self._transport.request(
            "GET",
            encode_path("/v1/fx/convert", {}),
            _query,
            None,
            models.decode_FxConversion,
        )

    async def rate_bars(
        self,
        base: str,
        *,
        acceleration: str | None = None,
        currency: str,
        cursor: str | None = None,
        end: str,
        fast_dperiod: int | None = None,
        fast_kperiod: int | None = None,
        fast_period: int | None = None,
        function: str | None = None,
        interval: str | None = None,
        limit: int | None = None,
        maximum: str | None = None,
        period: int | None = None,
        signal_period: int | None = None,
        slow_dperiod: int | None = None,
        slow_kperiod: int | None = None,
        slow_period: int | None = None,
        start: str,
    ) -> models.FxBars:
        """Get Fx Rate Bars

        Closed bars for one currency pair, from one minute to one day, with open, high, low and close. A pair with no bars of its own and no USD side (for example EUR/JPY) is computed from the two currencies' bars against USD and has a close only; with no bar in the range it answers `404 not_found`, which is not charged. With `interval` `1d`, `function` adds one technical indicator to each bar, computed by us with the formulas of the stock technicals route. A request may span at most 3 days of 1m bars, 14 days of 5m bars, 60 days of 15m bars; a longer range returns 400. Wider intervals have no cap.

        Stability: stable.

        Args:
            base: Required path parameter. The currency one unit of which is priced, for example `USD` or `EUR`. A pair we cannot serve returns `404 currency_not_supported`.
            acceleration: Optional query parameter. `sar` acceleration factor, 0.001 to 1 (up to 4 decimals), default 0.02.
            currency: Required query parameter.
            cursor: Optional query parameter.
            end: Required query parameter.
            fast_dperiod: Optional query parameter. `stochrsi` %D average, 2 to 400, default 3.
            fast_kperiod: Optional query parameter. `stochastic` fast %K window, or `stochrsi` RSI period and %K window, 2 to 400, default 14.
            fast_period: Optional query parameter. `macd` fast EMA, 2 to 400, default 12. Less than `slow_period`.
            function: Optional query parameter. Also send one technical indicator with each bar: `sma`, `ema`, `wma`, `rsi`, `macd`, `bbands`, `atr`, `stochastic`, `adx`, `dmi`, `cci`, `sar` or `stochrsi`. Needs `interval` `1d`. Computed by us from every daily bar up to the bar's own, so a value does not change with `start`.
            interval: Optional query parameter.
            limit: Optional query parameter.
            maximum: Optional query parameter. `sar` largest acceleration factor, 0.001 to 1, default 0.2. At least `acceleration`.
            period: Optional query parameter. Bars in the window, 2 to 400, for `sma`, `ema`, `wma`, `rsi`, `bbands`, `atr`, `adx`, `dmi` and `cci`. Defaults: 50 for `sma`, `ema` and `wma`, 14 for `rsi`, `atr`, `adx` and `dmi`, 20 for `bbands` and `cci`.
            signal_period: Optional query parameter. `macd` signal EMA, 2 to 400, default 9.
            slow_dperiod: Optional query parameter. `stochastic` %D average, 2 to 400, default 3.
            slow_kperiod: Optional query parameter. `stochastic` slow %K average, 2 to 400, default 3.
            slow_period: Optional query parameter. `macd` slow EMA, 2 to 400, default 26.
            start: Required query parameter.

        Returns:
            FxBars: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query(
                "acceleration", acceleration, "single", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query("currency", currency, "single", required=True, decimal=False)
        )
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("end", end, "single", required=True, decimal=False))
        _query.extend(
            encode_query(
                "fast_dperiod", fast_dperiod, "single", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query(
                "fast_kperiod", fast_kperiod, "single", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query(
                "fast_period", fast_period, "single", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query("function", function, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("interval", interval, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("maximum", maximum, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("period", period, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "signal_period", signal_period, "single", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query(
                "slow_dperiod", slow_dperiod, "single", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query(
                "slow_kperiod", slow_kperiod, "single", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query(
                "slow_period", slow_period, "single", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query("start", start, "single", required=True, decimal=False)
        )
        return await self._transport.request(
            "GET",
            encode_path("/v1/fx/rates/{base}/bars", {"base": base}),
            _query,
            None,
            models.decode_FxBars,
        )

    def rate_bars_iter(
        self,
        base: str,
        *,
        acceleration: str | None = None,
        currency: str,
        cursor: str | None = None,
        end: str,
        fast_dperiod: int | None = None,
        fast_kperiod: int | None = None,
        fast_period: int | None = None,
        function: str | None = None,
        interval: str | None = None,
        limit: int | None = None,
        maximum: str | None = None,
        period: int | None = None,
        signal_period: int | None = None,
        slow_dperiod: int | None = None,
        slow_kperiod: int | None = None,
        slow_period: int | None = None,
        start: str,
    ) -> AsyncIterator[models.FxBar]:
        """Get Fx Rate Bars

        Closed bars for one currency pair, from one minute to one day, with open, high, low and close. A pair with no bars of its own and no USD side (for example EUR/JPY) is computed from the two currencies' bars against USD and has a close only; with no bar in the range it answers `404 not_found`, which is not charged. With `interval` `1d`, `function` adds one technical indicator to each bar, computed by us with the formulas of the stock technicals route. A request may span at most 3 days of 1m bars, 14 days of 5m bars, 60 days of 15m bars; a longer range returns 400. Wider intervals have no cap.

        Stability: stable.

        Args:
            base: Required path parameter. The currency one unit of which is priced, for example `USD` or `EUR`. A pair we cannot serve returns `404 currency_not_supported`.
            acceleration: Optional query parameter. `sar` acceleration factor, 0.001 to 1 (up to 4 decimals), default 0.02.
            currency: Required query parameter.
            cursor: Optional query parameter.
            end: Required query parameter.
            fast_dperiod: Optional query parameter. `stochrsi` %D average, 2 to 400, default 3.
            fast_kperiod: Optional query parameter. `stochastic` fast %K window, or `stochrsi` RSI period and %K window, 2 to 400, default 14.
            fast_period: Optional query parameter. `macd` fast EMA, 2 to 400, default 12. Less than `slow_period`.
            function: Optional query parameter. Also send one technical indicator with each bar: `sma`, `ema`, `wma`, `rsi`, `macd`, `bbands`, `atr`, `stochastic`, `adx`, `dmi`, `cci`, `sar` or `stochrsi`. Needs `interval` `1d`. Computed by us from every daily bar up to the bar's own, so a value does not change with `start`.
            interval: Optional query parameter.
            limit: Optional query parameter.
            maximum: Optional query parameter. `sar` largest acceleration factor, 0.001 to 1, default 0.2. At least `acceleration`.
            period: Optional query parameter. Bars in the window, 2 to 400, for `sma`, `ema`, `wma`, `rsi`, `bbands`, `atr`, `adx`, `dmi` and `cci`. Defaults: 50 for `sma`, `ema` and `wma`, 14 for `rsi`, `atr`, `adx` and `dmi`, 20 for `bbands` and `cci`.
            signal_period: Optional query parameter. `macd` signal EMA, 2 to 400, default 9.
            slow_dperiod: Optional query parameter. `stochastic` %D average, 2 to 400, default 3.
            slow_kperiod: Optional query parameter. `stochastic` slow %K average, 2 to 400, default 3.
            slow_period: Optional query parameter. `macd` slow EMA, 2 to 400, default 26.
            start: Required query parameter.

        Returns:
            AsyncIterator[FxBar]: Items yielded lazily across pages.
        """

        async def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.FxBar], str | None]:
            result = await self.rate_bars(
                base=base,
                acceleration=acceleration,
                currency=currency,
                cursor=next_cursor,
                end=end,
                fast_dperiod=fast_dperiod,
                fast_kperiod=fast_kperiod,
                fast_period=fast_period,
                function=function,
                interval=interval,
                limit=limit,
                maximum=maximum,
                period=period,
                signal_period=signal_period,
                slow_dperiod=slow_dperiod,
                slow_kperiod=slow_kperiod,
                slow_period=slow_period,
                start=start,
            )
            return [item for item in result.bars], result.next_cursor

        return iterate_async(page, cursor)

    async def rate_history(
        self,
        base: str,
        *,
        currencies: builtins.list[str],
        cursor: str | None = None,
        end_date: str,
        limit: int | None = None,
        start_date: str,
    ) -> models.FxHistory:
        """Get Fx Rate History

        Stability: stable.

        Args:
            base: Required path parameter. Uppercase circulating ISO 4217 currency in the path.
            currencies: Required query parameter.
            cursor: Optional query parameter.
            end_date: Required query parameter.
            limit: Optional query parameter.
            start_date: Required query parameter.

        Returns:
            FxHistory: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query(
                "currencies", currencies, "comma_join", required=True, decimal=False
            )
        )
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("end_date", end_date, "single", required=True, decimal=False)
        )
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "start_date", start_date, "single", required=True, decimal=False
            )
        )
        return await self._transport.request(
            "GET",
            encode_path("/v1/fx/rates/{base}/observations", {"base": base}),
            _query,
            None,
            models.decode_FxHistory,
        )

    def rate_history_iter(
        self,
        base: str,
        *,
        currencies: builtins.list[str],
        cursor: str | None = None,
        end_date: str,
        limit: int | None = None,
        start_date: str,
    ) -> AsyncIterator[models.FxHistoricalObservation]:
        """Get Fx Rate History

        Stability: stable.

        Args:
            base: Required path parameter. Uppercase circulating ISO 4217 currency in the path.
            currencies: Required query parameter.
            cursor: Optional query parameter.
            end_date: Required query parameter.
            limit: Optional query parameter.
            start_date: Required query parameter.

        Returns:
            AsyncIterator[FxHistoricalObservation]: Items yielded lazily across pages.
        """

        async def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.FxHistoricalObservation], str | None]:
            result = await self.rate_history(
                base=base,
                currencies=currencies,
                cursor=next_cursor,
                end_date=end_date,
                limit=limit,
                start_date=start_date,
            )
            return [item for item in result.observations], result.next_cursor

        return iterate_async(page, cursor)

    async def rates(
        self, base: str, *, currencies: builtins.list[str] | None = None
    ) -> models.FxRates:
        """Get Fx Rates

        Stability: stable.

        Args:
            base: Required path parameter. Required uppercase circulating ISO 4217 code.
            currencies: Optional query parameter.

        Returns:
            FxRates: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query(
                "currencies", currencies, "comma_join", required=False, decimal=False
            )
        )
        return await self._transport.request(
            "GET",
            encode_path("/v1/fx/rates/{base}", {"base": base}),
            _query,
            None,
            models.decode_FxRates,
        )

    async def list_currencies(self) -> models.CurrencyList:
        """List Currencies

        Stability: stable.

        Returns:
            CurrencyList: Decoded response with header metadata.
        """
        _query: Query = []
        return await self._transport.request(
            "GET",
            encode_path("/v1/fx/currencies", {}),
            _query,
            None,
            models.decode_CurrencyList,
        )


class AsyncPositions:
    def __init__(self, transport: AsyncTransport) -> None:
        self._transport = transport

    async def history(
        self,
        market: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        report: str | None = None,
        start: str | None = None,
    ) -> models.PositionsHistory:
        """Weekly trader positions of a futures market

        One market's weeks in one CFTC report, newest first: legacy from 1986, disaggregated and financial from 2006. Each week has every trader category's net position and net change. Up to 1,000 weeks a page, with `next_cursor`. One call a page; a page with no week is free. Source: US Commodity Futures Trading Commission.

        Stability: stable.

        Args:
            market: Required path parameter. A CFTC contract market code from the list, such as 088691, or a commodity or currency id such as XAU, WTI or EUR.
            cursor: Optional query parameter. `next_cursor` of the page before. Send the same filters with it.
            end: Optional query parameter. Last report date, YYYY-MM-DD.
            limit: Optional query parameter. Weeks in a page, 1 to 1000.
            report: Optional query parameter. legacy (every market, from 1986), disaggregated (physical commodities, from 2006) or financial (financial futures, from 2006).
            start: Optional query parameter. First report date, YYYY-MM-DD.

        Returns:
            PositionsHistory: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("report", report, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        return await self._transport.request(
            "GET",
            encode_path("/v1/markets/positions/{market}/history", {"market": market}),
            _query,
            None,
            models.decode_PositionsHistory,
        )

    def history_iter(
        self,
        market: str,
        *,
        cursor: str | None = None,
        end: str | None = None,
        limit: int | None = None,
        report: str | None = None,
        start: str | None = None,
    ) -> AsyncIterator[models.PositionsWeek]:
        """Weekly trader positions of a futures market

        One market's weeks in one CFTC report, newest first: legacy from 1986, disaggregated and financial from 2006. Each week has every trader category's net position and net change. Up to 1,000 weeks a page, with `next_cursor`. One call a page; a page with no week is free. Source: US Commodity Futures Trading Commission.

        Stability: stable.

        Args:
            market: Required path parameter. A CFTC contract market code from the list, such as 088691, or a commodity or currency id such as XAU, WTI or EUR.
            cursor: Optional query parameter. `next_cursor` of the page before. Send the same filters with it.
            end: Optional query parameter. Last report date, YYYY-MM-DD.
            limit: Optional query parameter. Weeks in a page, 1 to 1000.
            report: Optional query parameter. legacy (every market, from 1986), disaggregated (physical commodities, from 2006) or financial (financial futures, from 2006).
            start: Optional query parameter. First report date, YYYY-MM-DD.

        Returns:
            AsyncIterator[PositionsWeek]: Items yielded lazily across pages.
        """

        async def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.PositionsWeek], str | None]:
            result = await self.history(
                market=market,
                cursor=next_cursor,
                end=end,
                limit=limit,
                report=report,
                start=start,
            )
            return [item for item in result.weeks], result.next_cursor

        return iterate_async(page, cursor)

    async def get_market(self, market: str) -> models.PositionsMarket:
        """Latest trader positions of a futures market

        The newest week of each CFTC report that covers the market: open interest and the long, short and spreading contracts of each trader category, with the changes from the week before, and each category's net position (long minus short) with its change from the previous report. Weekly, futures only; positions, no prices. Source: US Commodity Futures Trading Commission.

        Stability: stable.

        Args:
            market: Required path parameter. A CFTC contract market code from the list, such as 088691, or a commodity or currency id such as XAU, WTI or EUR.

        Returns:
            PositionsMarket: Decoded response with header metadata.
        """
        _query: Query = []
        return await self._transport.request(
            "GET",
            encode_path("/v1/markets/positions/{market}", {"market": market}),
            _query,
            None,
            models.decode_PositionsMarket,
        )

    async def list_markets(self) -> models.PositionsMarkets:
        """Futures markets with trader positions

        Every US futures market in the CFTC's current Commitments of Traders reports, with its code, name, newest week and reports. A market we serve a commodity or currency for carries that id. Positions only, no prices. Source: US Commodity Futures Trading Commission.

        Stability: stable.

        Returns:
            PositionsMarkets: Decoded response with header metadata.
        """
        _query: Query = []
        return await self._transport.request(
            "GET",
            encode_path("/v1/markets/positions", {}),
            _query,
            None,
            models.decode_PositionsMarkets,
        )


class AsyncPredictions:
    def __init__(self, transport: AsyncTransport) -> None:
        self._transport = transport

    async def get_accuracy(self, topic_id: str) -> models.PredictionAccuracy:
        """Get the accuracy of one prediction topic

        One topic read 1 hour, 1 day and 7 days before the close: for a price topic how far the market's median was from the settled value, for a yes or no topic how often the favourite won. Void events are not counted. A figure is null with a reason when fewer than 20 events stand behind it.

        Stability: stable.

        Args:
            topic_id: Required path parameter. Prediction topic id: lowercase words joined by dashes, for example aus-rba.

        Returns:
            PredictionAccuracy: Decoded response with header metadata.
        """
        _query: Query = []
        return await self._transport.request(
            "GET",
            encode_path("/v1/predictions/accuracy/{topic_id}", {"topic_id": topic_id}),
            _query,
            None,
            models.decode_PredictionAccuracy,
        )

    async def binary(
        self, event_id: str, *, at: str | None = None
    ) -> models.BinaryEvent:
        """Get Binary Prediction

        Stability: stable.

        Args:
            event_id: Required path parameter. An event id, such as usa-cpi-yoy-2026-09.
            at: Optional query parameter.

        Returns:
            BinaryEvent: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(encode_query("at", at, "single", required=False, decimal=False))
        return await self._transport.request(
            "GET",
            encode_path("/v1/predictions/binary/{event_id}", {"event_id": event_id}),
            _query,
            None,
            models.decode_BinaryEvent,
        )

    async def binary_history(
        self,
        event_id: str,
        *,
        cursor: str | None = None,
        end: str,
        interval: str | None = None,
        start: str,
    ) -> models.PredictionHistory:
        """Get Binary Prediction History

        Stability: stable.

        Args:
            event_id: Required path parameter. An event id, such as usa-cpi-yoy-2026-09.
            cursor: Optional query parameter.
            end: Required query parameter.
            interval: Optional query parameter.
            start: Required query parameter.

        Returns:
            PredictionHistory: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("end", end, "single", required=True, decimal=False))
        _query.extend(
            encode_query("interval", interval, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("start", start, "single", required=True, decimal=False)
        )
        return await self._transport.request(
            "GET",
            encode_path(
                "/v1/predictions/binary/{event_id}/history", {"event_id": event_id}
            ),
            _query,
            None,
            models.decode_PredictionHistory,
        )

    def binary_history_iter(
        self,
        event_id: str,
        *,
        cursor: str | None = None,
        end: str,
        interval: str | None = None,
        start: str,
    ) -> AsyncIterator[models.PredictionSeries]:
        """Get Binary Prediction History

        Stability: stable.

        Args:
            event_id: Required path parameter. An event id, such as usa-cpi-yoy-2026-09.
            cursor: Optional query parameter.
            end: Required query parameter.
            interval: Optional query parameter.
            start: Required query parameter.

        Returns:
            AsyncIterator[PredictionSeries]: Items yielded lazily across pages.
        """

        async def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.PredictionSeries], str | None]:
            result = await self.binary_history(
                event_id=event_id,
                cursor=next_cursor,
                end=end,
                interval=interval,
                start=start,
            )
            return [item for item in result.series], result.next_cursor

        return iterate_async(page, cursor)

    async def extreme(
        self, event_id: str, *, at: str | None = None
    ) -> models.ExtremeEvent:
        """Get Extreme Prediction

        Stability: stable.

        Args:
            event_id: Required path parameter. An event id, such as usa-cpi-yoy-2026-09.
            at: Optional query parameter.

        Returns:
            ExtremeEvent: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(encode_query("at", at, "single", required=False, decimal=False))
        return await self._transport.request(
            "GET",
            encode_path("/v1/predictions/extreme/{event_id}", {"event_id": event_id}),
            _query,
            None,
            models.decode_ExtremeEvent,
        )

    async def extreme_history(
        self,
        event_id: str,
        *,
        cursor: str | None = None,
        end: str,
        interval: str | None = None,
        start: str,
    ) -> models.PredictionHistory:
        """Get Extreme Prediction History

        Stability: stable.

        Args:
            event_id: Required path parameter. An event id, such as usa-cpi-yoy-2026-09.
            cursor: Optional query parameter.
            end: Required query parameter.
            interval: Optional query parameter.
            start: Required query parameter.

        Returns:
            PredictionHistory: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("end", end, "single", required=True, decimal=False))
        _query.extend(
            encode_query("interval", interval, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("start", start, "single", required=True, decimal=False)
        )
        return await self._transport.request(
            "GET",
            encode_path(
                "/v1/predictions/extreme/{event_id}/history", {"event_id": event_id}
            ),
            _query,
            None,
            models.decode_PredictionHistory,
        )

    def extreme_history_iter(
        self,
        event_id: str,
        *,
        cursor: str | None = None,
        end: str,
        interval: str | None = None,
        start: str,
    ) -> AsyncIterator[models.PredictionSeries]:
        """Get Extreme Prediction History

        Stability: stable.

        Args:
            event_id: Required path parameter. An event id, such as usa-cpi-yoy-2026-09.
            cursor: Optional query parameter.
            end: Required query parameter.
            interval: Optional query parameter.
            start: Required query parameter.

        Returns:
            AsyncIterator[PredictionSeries]: Items yielded lazily across pages.
        """

        async def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.PredictionSeries], str | None]:
            result = await self.extreme_history(
                event_id=event_id,
                cursor=next_cursor,
                end=end,
                interval=interval,
                start=start,
            )
            return [item for item in result.series], result.next_cursor

        return iterate_async(page, cursor)

    async def policy_path(self, authority: str) -> models.PolicyPath:
        """Get Policy Path

        Stability: stable.

        Args:
            authority: Required path parameter. federal-reserve, european-central-bank, bank-of-england, bank-of-japan, bank-of-canada, reserve-bank-of-australia or bank-indonesia.

        Returns:
            PolicyPath: Decoded response with header metadata.
        """
        _query: Query = []
        return await self._transport.request(
            "GET",
            encode_path(
                "/v1/predictions/policy-paths/{authority}", {"authority": authority}
            ),
            _query,
            None,
            models.decode_PolicyPath,
        )

    async def policy_path_history(
        self, authority: str, *, end: str, start: str
    ) -> models.PolicyPathHistory:
        """Get Policy Path History

        Stability: stable.

        Args:
            authority: Required path parameter. federal-reserve, european-central-bank, bank-of-england, bank-of-japan, bank-of-canada, reserve-bank-of-australia or bank-indonesia.
            end: Required query parameter.
            start: Required query parameter.

        Returns:
            PolicyPathHistory: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(encode_query("end", end, "single", required=True, decimal=False))
        _query.extend(
            encode_query("start", start, "single", required=True, decimal=False)
        )
        return await self._transport.request(
            "GET",
            encode_path(
                "/v1/predictions/policy-paths/{authority}/history",
                {"authority": authority},
            ),
            _query,
            None,
            models.decode_PolicyPathHistory,
        )

    async def scalar(
        self, event_id: str, *, at: str | None = None
    ) -> models.ScalarEvent:
        """Get Scalar Prediction

        Stability: stable.

        Args:
            event_id: Required path parameter. An event id, such as usa-cpi-yoy-2026-09.
            at: Optional query parameter.

        Returns:
            ScalarEvent: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(encode_query("at", at, "single", required=False, decimal=False))
        return await self._transport.request(
            "GET",
            encode_path("/v1/predictions/scalar/{event_id}", {"event_id": event_id}),
            _query,
            None,
            models.decode_ScalarEvent,
        )

    async def scalar_history(
        self,
        event_id: str,
        *,
        cursor: str | None = None,
        end: str,
        interval: str | None = None,
        start: str,
    ) -> models.PredictionHistory:
        """Get Scalar Prediction History

        Stability: stable.

        Args:
            event_id: Required path parameter. An event id, such as usa-cpi-yoy-2026-09.
            cursor: Optional query parameter.
            end: Required query parameter.
            interval: Optional query parameter.
            start: Required query parameter.

        Returns:
            PredictionHistory: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("end", end, "single", required=True, decimal=False))
        _query.extend(
            encode_query("interval", interval, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("start", start, "single", required=True, decimal=False)
        )
        return await self._transport.request(
            "GET",
            encode_path(
                "/v1/predictions/scalar/{event_id}/history", {"event_id": event_id}
            ),
            _query,
            None,
            models.decode_PredictionHistory,
        )

    def scalar_history_iter(
        self,
        event_id: str,
        *,
        cursor: str | None = None,
        end: str,
        interval: str | None = None,
        start: str,
    ) -> AsyncIterator[models.PredictionSeries]:
        """Get Scalar Prediction History

        Stability: stable.

        Args:
            event_id: Required path parameter. An event id, such as usa-cpi-yoy-2026-09.
            cursor: Optional query parameter.
            end: Required query parameter.
            interval: Optional query parameter.
            start: Required query parameter.

        Returns:
            AsyncIterator[PredictionSeries]: Items yielded lazily across pages.
        """

        async def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.PredictionSeries], str | None]:
            result = await self.scalar_history(
                event_id=event_id,
                cursor=next_cursor,
                end=end,
                interval=interval,
                start=start,
            )
            return [item for item in result.series], result.next_cursor

        return iterate_async(page, cursor)

    async def timing(
        self, event_id: str, *, at: str | None = None
    ) -> models.TimingEvent:
        """Get Timing Prediction

        Stability: stable.

        Args:
            event_id: Required path parameter. An event id, such as usa-cpi-yoy-2026-09.
            at: Optional query parameter.

        Returns:
            TimingEvent: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(encode_query("at", at, "single", required=False, decimal=False))
        return await self._transport.request(
            "GET",
            encode_path("/v1/predictions/timing/{event_id}", {"event_id": event_id}),
            _query,
            None,
            models.decode_TimingEvent,
        )

    async def timing_history(
        self,
        event_id: str,
        *,
        cursor: str | None = None,
        end: str,
        interval: str | None = None,
        start: str,
    ) -> models.PredictionHistory:
        """Get Timing Prediction History

        Stability: stable.

        Args:
            event_id: Required path parameter. An event id, such as usa-cpi-yoy-2026-09.
            cursor: Optional query parameter.
            end: Required query parameter.
            interval: Optional query parameter.
            start: Required query parameter.

        Returns:
            PredictionHistory: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("end", end, "single", required=True, decimal=False))
        _query.extend(
            encode_query("interval", interval, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("start", start, "single", required=True, decimal=False)
        )
        return await self._transport.request(
            "GET",
            encode_path(
                "/v1/predictions/timing/{event_id}/history", {"event_id": event_id}
            ),
            _query,
            None,
            models.decode_PredictionHistory,
        )

    def timing_history_iter(
        self,
        event_id: str,
        *,
        cursor: str | None = None,
        end: str,
        interval: str | None = None,
        start: str,
    ) -> AsyncIterator[models.PredictionSeries]:
        """Get Timing Prediction History

        Stability: stable.

        Args:
            event_id: Required path parameter. An event id, such as usa-cpi-yoy-2026-09.
            cursor: Optional query parameter.
            end: Required query parameter.
            interval: Optional query parameter.
            start: Required query parameter.

        Returns:
            AsyncIterator[PredictionSeries]: Items yielded lazily across pages.
        """

        async def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.PredictionSeries], str | None]:
            result = await self.timing_history(
                event_id=event_id,
                cursor=next_cursor,
                end=end,
                interval=interval,
                start=start,
            )
            return [item for item in result.series], result.next_cursor

        return iterate_async(page, cursor)

    async def get_topic(self, topic_id: str) -> models.PredictionTopicDetail:
        """Get Prediction Topic

        Stability: stable.

        Args:
            topic_id: Required path parameter. A topic id, such as usa-cpi-yoy.

        Returns:
            PredictionTopicDetail: Decoded response with header metadata.
        """
        _query: Query = []
        return await self._transport.request(
            "GET",
            encode_path("/v1/predictions/topics/{topic_id}", {"topic_id": topic_id}),
            _query,
            None,
            models.decode_PredictionTopicDetail,
        )

    async def list_accuracy(self) -> models.PredictionAccuracyList:
        """List prediction accuracy by topic

        For every prediction topic with a settled event, read 1 hour, 1 day and 7 days before the close: for a price topic how far the market's median was from the settled value, for a yes or no topic how often the favourite won. Void events are not counted. A figure is null with a reason when fewer than 20 events stand behind it.

        Stability: stable.

        Returns:
            PredictionAccuracyList: Decoded response with header metadata.
        """
        _query: Query = []
        return await self._transport.request(
            "GET",
            encode_path("/v1/predictions/accuracy", {}),
            _query,
            None,
            models.decode_PredictionAccuracyList,
        )

    async def list_events(
        self,
        *,
        cursor: str | None = None,
        from_: str | None = None,
        limit: int | None = None,
        release_id: str | None = None,
        shape: str | None = None,
        status: str | None = None,
        to: str | None = None,
        topic: str | None = None,
    ) -> models.PredictionEventsPage:
        """List Prediction Events

        Stability: stable.

        Args:
            cursor: Optional query parameter.
            from_: Optional query parameter.
            limit: Optional query parameter.
            release_id: Optional query parameter.
            shape: Optional query parameter.
            status: Optional query parameter.
            to: Optional query parameter.
            topic: Optional query parameter.

        Returns:
            PredictionEventsPage: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("from", from_, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "release_id", release_id, "single", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query("shape", shape, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("status", status, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("to", to, "single", required=False, decimal=False))
        _query.extend(
            encode_query("topic", topic, "single", required=False, decimal=False)
        )
        return await self._transport.request(
            "GET",
            encode_path("/v1/predictions/events", {}),
            _query,
            None,
            models.decode_PredictionEventsPage,
        )

    def list_events_iter(
        self,
        *,
        cursor: str | None = None,
        from_: str | None = None,
        limit: int | None = None,
        release_id: str | None = None,
        shape: str | None = None,
        status: str | None = None,
        to: str | None = None,
        topic: str | None = None,
    ) -> AsyncIterator[models.PredictionEventSummary]:
        """List Prediction Events

        Stability: stable.

        Args:
            cursor: Optional query parameter.
            from_: Optional query parameter.
            limit: Optional query parameter.
            release_id: Optional query parameter.
            shape: Optional query parameter.
            status: Optional query parameter.
            to: Optional query parameter.
            topic: Optional query parameter.

        Returns:
            AsyncIterator[PredictionEventSummary]: Items yielded lazily across pages.
        """

        async def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.PredictionEventSummary], str | None]:
            result = await self.list_events(
                cursor=next_cursor,
                from_=from_,
                limit=limit,
                release_id=release_id,
                shape=shape,
                status=status,
                to=to,
                topic=topic,
            )
            return [item for item in result.events], result.next_cursor

        return iterate_async(page, cursor)

    async def list_topics(
        self, *, group: str | None = None, include_ended: bool | None = None
    ) -> models.PredictionTopics:
        """List Prediction Topics

        Stability: stable.

        Args:
            group: Optional query parameter.
            include_ended: Optional query parameter. Also list topics that have ended. They are left out by default.

        Returns:
            PredictionTopics: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("group", group, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "include_ended", include_ended, "single", required=False, decimal=False
            )
        )
        return await self._transport.request(
            "GET",
            encode_path("/v1/predictions/topics", {}),
            _query,
            None,
            models.decode_PredictionTopics,
        )


class AsyncSanctions:
    def __init__(self, transport: AsyncTransport) -> None:
        self._transport = transport

    async def algorithms(self) -> models.SanctionsAlgorithms:
        """The matching algorithm

        The features a match scores and their weights. Free.

        Stability: stable.

        Returns:
            SanctionsAlgorithms: Decoded response with header metadata.
        """
        _query: Query = []
        return await self._transport.request(
            "GET",
            encode_path("/v1/sanctions/algorithms", {}),
            _query,
            None,
            models.decode_SanctionsAlgorithms,
        )

    async def catalog(self) -> models.SanctionsCatalog:
        """The sanctions datasets

        Each list and collection, with its counts and when we last read it. Free.

        Stability: stable.

        Returns:
            SanctionsCatalog: Decoded response with header metadata.
        """
        _query: Query = []
        return await self._transport.request(
            "GET",
            encode_path("/v1/sanctions/catalog", {}),
            _query,
            None,
            models.decode_SanctionsCatalog,
        )

    async def entity(
        self, id: str, *, nested: bool | None = None
    ) -> models.SanctionsEntity:
        """One sanctioned entity

        An entity by its id, with its addresses and sanctions. An id that was merged into another answers 308 with the new address. An entity taken off every list has `target` false. One call.

        Stability: stable.

        Args:
            id: Required path parameter. The `id` of an entity from a match or a search, such as unsc-112138.
            nested: Optional query parameter. Give addresses and sanctions as whole entities inside the answer.

        Returns:
            SanctionsEntity: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("nested", nested, "single", required=False, decimal=False)
        )
        return await self._transport.request(
            "GET",
            encode_path("/v1/sanctions/entities/{id}", {"id": id}),
            _query,
            None,
            models.decode_SanctionsEntity,
        )

    async def match(
        self,
        dataset: str,
        *,
        algorithm: str | None = None,
        changed_since: str | None = None,
        cutoff: Decimal | str | None = None,
        exclude_dataset: builtins.list[str] | None = None,
        exclude_entity_ids: builtins.list[str] | None = None,
        exclude_schema: builtins.list[str] | None = None,
        include_dataset: builtins.list[str] | None = None,
        limit: int | None = None,
        threshold: Decimal | str | None = None,
        topics: builtins.list[str] | None = None,
        queries: object,
        weights: object | None | Unset = UNSET,
    ) -> models.SanctionsMatchResponse:
        """Match people and companies against the sanctions lists

        Send 1 to 100 queries, each a FollowTheMoney schema with names and, if known, birth date and country. Each answer ranks listed entities with a score from 0 to 1, `match` at the threshold, and what each feature compared. A match is a reason to check, not proof of identity. 10 calls for each query; a refused request costs nothing.

        Stability: stable.

        Args:
            dataset: Required path parameter. The lists to look in: default or sanctions (all five), us_ofac_sdn, us_ofac_cons, eu_fsf, gb_fcdo_sanctions or un_sc_sanctions.
            algorithm: Optional query parameter. The matcher; there is one, so both name it.
            changed_since: Optional query parameter. Keep entities changed on or after this date or time, such as 2026-11-01.
            cutoff: Optional query parameter. Leave out results under this score. Default 0.7, or the threshold if lower.
            exclude_dataset: Optional query parameter. Leave these lists out. Repeat it for more than one. Each name must be a dataset, and one list must be left to search, or the answer is 400.
            exclude_entity_ids: Optional query parameter. Leave out these entity ids, up to 500.
            exclude_schema: Optional query parameter. Leave out entities of these FollowTheMoney schemas.
            include_dataset: Optional query parameter. Keep these lists of the dataset only. Repeat it for more than one. Each name must be a dataset, and one list must be left to search, or the answer is 400.
            limit: Optional query parameter. Most results per query, 1 to 500.
            threshold: Optional query parameter. A result at this score or above has match: true.
            topics: Optional query parameter. Keep entities with one of these topics. The only topic here is sanction.
            queries: Required body parameter. 1 to 100 queries, each under a key of your own. Each query is 10 calls.
            weights: Optional body parameter. Replace the weight of a feature by its name; see /v1/sanctions/algorithms.

        Returns:
            SanctionsMatchResponse: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query(
                "algorithm", algorithm, "single", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query(
                "changed_since", changed_since, "single", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query("cutoff", cutoff, "single", required=False, decimal=True)
        )
        _query.extend(
            encode_query(
                "exclude_dataset",
                exclude_dataset,
                "repeat",
                required=False,
                decimal=False,
            )
        )
        _query.extend(
            encode_query(
                "exclude_entity_ids",
                exclude_entity_ids,
                "repeat",
                required=False,
                decimal=False,
            )
        )
        _query.extend(
            encode_query(
                "exclude_schema",
                exclude_schema,
                "repeat",
                required=False,
                decimal=False,
            )
        )
        _query.extend(
            encode_query(
                "include_dataset",
                include_dataset,
                "repeat",
                required=False,
                decimal=False,
            )
        )
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("threshold", threshold, "single", required=False, decimal=True)
        )
        _query.extend(
            encode_query("topics", topics, "repeat", required=False, decimal=False)
        )
        return await self._transport.request(
            "POST",
            encode_path("/v1/sanctions/match/{dataset}", {"dataset": dataset}),
            _query,
            encode_body({"queries": queries, "weights": weights}),
            models.decode_SanctionsMatchResponse,
        )

    async def search(
        self,
        dataset: str,
        *,
        changed_since: str | None = None,
        countries: builtins.list[str] | None = None,
        datasets: builtins.list[str] | None = None,
        exclude_dataset: builtins.list[str] | None = None,
        exclude_schema: builtins.list[str] | None = None,
        facets: builtins.list[str] | None = None,
        fuzzy: bool | None = None,
        include_dataset: builtins.list[str] | None = None,
        limit: int | None = None,
        offset: int | None = None,
        q: str | None = None,
        schema: str | None = None,
        simple: bool | None = None,
        target: bool | None = None,
        topics: builtins.list[str] | None = None,
    ) -> models.SanctionsSearchResponse:
        """Search the sanctions lists

        Entities by the words of a name, with filters and facets. To screen a party, use match, which scores it. One call.

        Stability: stable.

        Args:
            dataset: Required path parameter. The lists to look in: default or sanctions (all five), us_ofac_sdn, us_ofac_cons, eu_fsf, gb_fcdo_sanctions or un_sc_sanctions.
            changed_since: Optional query parameter. Keep entities changed on or after this date or time, such as 2026-11-01.
            countries: Optional query parameter. Keep entities with this country: a two letter code, such as kp.
            datasets: Optional query parameter. The same as include_dataset.
            exclude_dataset: Optional query parameter. Leave these lists out. Repeat it for more than one. Each name must be a dataset, and one list must be left to search, or the answer is 400.
            exclude_schema: Optional query parameter. Leave out entities of these FollowTheMoney schemas.
            facets: Optional query parameter. Facets to count: countries, topics and datasets, all by default.
            fuzzy: Optional query parameter. Also find names that are only alike. Off, every word must be in one name.
            include_dataset: Optional query parameter. Keep these lists of the dataset only. Repeat it for more than one. Each name must be a dataset, and one list must be left to search, or the answer is 400.
            limit: Optional query parameter. Results per page, 0 to 500.
            offset: Optional query parameter. Results to skip, 0 to 9499.
            q: Optional query parameter. Words of a name. Empty lists every entity the filters keep.
            schema: Optional query parameter. Keep entities of this schema and the ones under it.
            simple: Optional query parameter. Accepted. q is always read as plain words.
            target: Optional query parameter. false finds nothing: every entity here is a sanctions target.
            topics: Optional query parameter. Keep entities with one of these topics. The only topic here is sanction.

        Returns:
            SanctionsSearchResponse: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query(
                "changed_since", changed_since, "single", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query(
                "countries", countries, "repeat", required=False, decimal=False
            )
        )
        _query.extend(
            encode_query("datasets", datasets, "repeat", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "exclude_dataset",
                exclude_dataset,
                "repeat",
                required=False,
                decimal=False,
            )
        )
        _query.extend(
            encode_query(
                "exclude_schema",
                exclude_schema,
                "repeat",
                required=False,
                decimal=False,
            )
        )
        _query.extend(
            encode_query("facets", facets, "repeat", required=False, decimal=False)
        )
        _query.extend(
            encode_query("fuzzy", fuzzy, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "include_dataset",
                include_dataset,
                "repeat",
                required=False,
                decimal=False,
            )
        )
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("offset", offset, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("q", q, "single", required=False, decimal=False))
        _query.extend(
            encode_query("schema", schema, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("simple", simple, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("target", target, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("topics", topics, "repeat", required=False, decimal=False)
        )
        return await self._transport.request(
            "GET",
            encode_path("/v1/sanctions/search/{dataset}", {"dataset": dataset}),
            _query,
            None,
            models.decode_SanctionsSearchResponse,
        )


class AsyncTrade:
    def __init__(self, transport: AsyncTransport) -> None:
        self._transport = transport

    async def coverage(self, *, country: str | None = None) -> models.TradeCoverage:
        """What the trade routes hold for each country

        One row per country: who answers the partners route and the products route (the country's own statistics office, other countries' reports, or UN Comtrade), how deep the partner list goes, the source that answers today (`answers_with`), every source held (`tiers_held`, the `basis` values that answer) and the months held. Free: this call is not charged.

        Stability: stable.

        Args:
            country: Optional query parameter.

        Returns:
            TradeCoverage: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("country", country, "single", required=False, decimal=False)
        )
        return await self._transport.request(
            "GET",
            encode_path("/v1/trade/coverage", {}),
            _query,
            None,
            models.decode_TradeCoverage,
        )

    async def flows(
        self,
        *,
        basis: str | None = None,
        currency: str | None = None,
        cursor: str | None = None,
        end: str | None = None,
        flow: str | None = None,
        hs: str | None = None,
        include_groups: bool | None = None,
        limit: int | None = None,
        partner: str | None = None,
        reporter: str | None = None,
        start: str | None = None,
    ) -> models.TradeFlows:
        """Open trade query over reporters, partners and products

        Exports and imports for any reporters, partners and HS chapters (comma lists of up to 10), over every tier Narwhal holds: one row per reporter, month, flow, partner and chapter, each naming its own `basis`, `source` and `currency`. Answers \"top exporters of product X\" and \"A against B\" in one call. Covers at most 12 months; without `start` and `end` each reporter's newest month. A named reporter held by no source of its own is answered from other countries' reports, labelled partner_reported. Every page is one charged call; an empty answer is free.

        Stability: stable.

        Args:
            basis: Optional query parameter.
            currency: Optional query parameter.
            cursor: Optional query parameter.
            end: Optional query parameter.
            flow: Optional query parameter.
            hs: Optional query parameter.
            include_groups: Optional query parameter.
            limit: Optional query parameter.
            partner: Optional query parameter.
            reporter: Optional query parameter.
            start: Optional query parameter.

        Returns:
            TradeFlows: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("basis", basis, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("currency", currency, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(
            encode_query("flow", flow, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("hs", hs, "single", required=False, decimal=False))
        _query.extend(
            encode_query(
                "include_groups",
                include_groups,
                "single",
                required=False,
                decimal=False,
            )
        )
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("partner", partner, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("reporter", reporter, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        return await self._transport.request(
            "GET",
            encode_path("/v1/trade/flows", {}),
            _query,
            None,
            models.decode_TradeFlows,
        )

    def flows_iter(
        self,
        *,
        basis: str | None = None,
        currency: str | None = None,
        cursor: str | None = None,
        end: str | None = None,
        flow: str | None = None,
        hs: str | None = None,
        include_groups: bool | None = None,
        limit: int | None = None,
        partner: str | None = None,
        reporter: str | None = None,
        start: str | None = None,
    ) -> AsyncIterator[models.TradeFlowRow]:
        """Open trade query over reporters, partners and products

        Exports and imports for any reporters, partners and HS chapters (comma lists of up to 10), over every tier Narwhal holds: one row per reporter, month, flow, partner and chapter, each naming its own `basis`, `source` and `currency`. Answers \"top exporters of product X\" and \"A against B\" in one call. Covers at most 12 months; without `start` and `end` each reporter's newest month. A named reporter held by no source of its own is answered from other countries' reports, labelled partner_reported. Every page is one charged call; an empty answer is free.

        Stability: stable.

        Args:
            basis: Optional query parameter.
            currency: Optional query parameter.
            cursor: Optional query parameter.
            end: Optional query parameter.
            flow: Optional query parameter.
            hs: Optional query parameter.
            include_groups: Optional query parameter.
            limit: Optional query parameter.
            partner: Optional query parameter.
            reporter: Optional query parameter.
            start: Optional query parameter.

        Returns:
            AsyncIterator[TradeFlowRow]: Items yielded lazily across pages.
        """

        async def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.TradeFlowRow], str | None]:
            result = await self.flows(
                basis=basis,
                currency=currency,
                cursor=next_cursor,
                end=end,
                flow=flow,
                hs=hs,
                include_groups=include_groups,
                limit=limit,
                partner=partner,
                reporter=reporter,
                start=start,
            )
            return [item for item in result.rows], result.next_cursor

        return iterate_async(page, cursor)

    async def get_hs_code(
        self, code: str, *, edition: str | None = None
    ) -> models.HsCodeDetail:
        """One HS code with its children

        One code of an HS edition: its name, level, parent and the codes one level down. A code that the edition does not have is not found.

        Stability: stable.

        Args:
            code: Required path parameter. An HS code of 2, 4 or 6 digits, such as `85`, `8517` or `851713`, without dots. Any other form answers 400.
            edition: Optional query parameter.

        Returns:
            HsCodeDetail: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("edition", edition, "single", required=False, decimal=False)
        )
        return await self._transport.request(
            "GET",
            encode_path("/v1/trade/hs-codes/{code}", {"code": code}),
            _query,
            None,
            models.decode_HsCodeDetail,
        )

    async def partners(
        self,
        country: str,
        *,
        basis: str | None = None,
        change: bool | None = None,
        currency: str | None = None,
        cursor: str | None = None,
        end: str | None = None,
        flow: str | None = None,
        hs: str | None = None,
        include_groups: bool | None = None,
        limit: int | None = None,
        partner: str | None = None,
        share: bool | None = None,
        start: str | None = None,
        top: int | None = None,
        ytd: bool | None = None,
    ) -> models.TradePartners:
        """A country's exports and imports by partner

        Goods trade of one reporting country from its own customs office: one row per partner, month and flow. Without `start` and `end` the answer is the latest month. `hs` (2, 4 or 6 digits) limits it to one product. `totals` sets the publisher's own total beside the sum of the rows. `currency=USD` converts each month with its average daily rate and lists the rates in `fx`. `top`, `share`, `ytd`, `change` and `include_groups` are calculated options (at most 12 months). Every page is one charged call.

        Stability: stable.

        Args:
            country: Required path parameter. ISO 3166-1 alpha-3 code of the reporting country, in capitals, such as `GBR`. A code that is not a country answers 400. A country with no figures answers 404 `country_not_covered`.
            basis: Optional query parameter.
            change: Optional query parameter.
            currency: Optional query parameter.
            cursor: Optional query parameter.
            end: Optional query parameter.
            flow: Optional query parameter.
            hs: Optional query parameter.
            include_groups: Optional query parameter.
            limit: Optional query parameter.
            partner: Optional query parameter.
            share: Optional query parameter.
            start: Optional query parameter.
            top: Optional query parameter.
            ytd: Optional query parameter.

        Returns:
            TradePartners: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("basis", basis, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("change", change, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("currency", currency, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(
            encode_query("flow", flow, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("hs", hs, "single", required=False, decimal=False))
        _query.extend(
            encode_query(
                "include_groups",
                include_groups,
                "single",
                required=False,
                decimal=False,
            )
        )
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("partner", partner, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("share", share, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("top", top, "single", required=False, decimal=False))
        _query.extend(encode_query("ytd", ytd, "single", required=False, decimal=False))
        return await self._transport.request(
            "GET",
            encode_path("/v1/trade/{country}/partners", {"country": country}),
            _query,
            None,
            models.decode_TradePartners,
        )

    def partners_iter(
        self,
        country: str,
        *,
        basis: str | None = None,
        change: bool | None = None,
        currency: str | None = None,
        cursor: str | None = None,
        end: str | None = None,
        flow: str | None = None,
        hs: str | None = None,
        include_groups: bool | None = None,
        limit: int | None = None,
        partner: str | None = None,
        share: bool | None = None,
        start: str | None = None,
        top: int | None = None,
        ytd: bool | None = None,
    ) -> AsyncIterator[models.TradePartnerRow]:
        """A country's exports and imports by partner

        Goods trade of one reporting country from its own customs office: one row per partner, month and flow. Without `start` and `end` the answer is the latest month. `hs` (2, 4 or 6 digits) limits it to one product. `totals` sets the publisher's own total beside the sum of the rows. `currency=USD` converts each month with its average daily rate and lists the rates in `fx`. `top`, `share`, `ytd`, `change` and `include_groups` are calculated options (at most 12 months). Every page is one charged call.

        Stability: stable.

        Args:
            country: Required path parameter. ISO 3166-1 alpha-3 code of the reporting country, in capitals, such as `GBR`. A code that is not a country answers 400. A country with no figures answers 404 `country_not_covered`.
            basis: Optional query parameter.
            change: Optional query parameter.
            currency: Optional query parameter.
            cursor: Optional query parameter.
            end: Optional query parameter.
            flow: Optional query parameter.
            hs: Optional query parameter.
            include_groups: Optional query parameter.
            limit: Optional query parameter.
            partner: Optional query parameter.
            share: Optional query parameter.
            start: Optional query parameter.
            top: Optional query parameter.
            ytd: Optional query parameter.

        Returns:
            AsyncIterator[TradePartnerRow]: Items yielded lazily across pages.
        """

        async def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.TradePartnerRow], str | None]:
            result = await self.partners(
                country=country,
                basis=basis,
                change=change,
                currency=currency,
                cursor=next_cursor,
                end=end,
                flow=flow,
                hs=hs,
                include_groups=include_groups,
                limit=limit,
                partner=partner,
                share=share,
                start=start,
                top=top,
                ytd=ytd,
            )
            return [item for item in result.rows], result.next_cursor

        return iterate_async(page, cursor)

    async def product(
        self,
        country: str,
        hs: str,
        *,
        basis: str | None = None,
        change: bool | None = None,
        currency: str | None = None,
        cursor: str | None = None,
        end: str | None = None,
        flow: str | None = None,
        include_groups: bool | None = None,
        limit: int | None = None,
        partner: str | None = None,
        share: bool | None = None,
        start: str | None = None,
        top: int | None = None,
        ytd: bool | None = None,
    ) -> models.TradeProductPartners:
        """One product's trade with every partner

        One HS code (2, 4 or 6 digits) of one reporting country: one row per partner, month and flow, with the code's name. Same options as the partners route. A code the HS edition does not name and the files hold no rows for is not found; a residual line of the publisher (Chile 999999) answers with `product_label` null. Every page is one charged call.

        Stability: stable.

        Args:
            country: Required path parameter. ISO 3166-1 alpha-3 code of the reporting country, in capitals, such as `GBR`. A code that is not a country answers 400. A country with no figures answers 404 `country_not_covered`.
            hs: Required path parameter. An HS code of 2, 4 or 6 digits, such as `85`, `8517` or `851713`. Any other length answers 400. A code that has no name in the HS edition and no rows for the country answers 404 `hs_code_not_found`. Thailand is held at 4 digits, so for Thailand a code of 6 digits answers 404 `basis_not_available`.
            basis: Optional query parameter.
            change: Optional query parameter.
            currency: Optional query parameter.
            cursor: Optional query parameter.
            end: Optional query parameter.
            flow: Optional query parameter.
            include_groups: Optional query parameter.
            limit: Optional query parameter.
            partner: Optional query parameter.
            share: Optional query parameter.
            start: Optional query parameter.
            top: Optional query parameter.
            ytd: Optional query parameter.

        Returns:
            TradeProductPartners: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("basis", basis, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("change", change, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("currency", currency, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(
            encode_query("flow", flow, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query(
                "include_groups",
                include_groups,
                "single",
                required=False,
                decimal=False,
            )
        )
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("partner", partner, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("share", share, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("top", top, "single", required=False, decimal=False))
        _query.extend(encode_query("ytd", ytd, "single", required=False, decimal=False))
        return await self._transport.request(
            "GET",
            encode_path(
                "/v1/trade/{country}/products/{hs}", {"country": country, "hs": hs}
            ),
            _query,
            None,
            models.decode_TradeProductPartners,
        )

    def product_iter(
        self,
        country: str,
        hs: str,
        *,
        basis: str | None = None,
        change: bool | None = None,
        currency: str | None = None,
        cursor: str | None = None,
        end: str | None = None,
        flow: str | None = None,
        include_groups: bool | None = None,
        limit: int | None = None,
        partner: str | None = None,
        share: bool | None = None,
        start: str | None = None,
        top: int | None = None,
        ytd: bool | None = None,
    ) -> AsyncIterator[models.TradePartnerRow]:
        """One product's trade with every partner

        One HS code (2, 4 or 6 digits) of one reporting country: one row per partner, month and flow, with the code's name. Same options as the partners route. A code the HS edition does not name and the files hold no rows for is not found; a residual line of the publisher (Chile 999999) answers with `product_label` null. Every page is one charged call.

        Stability: stable.

        Args:
            country: Required path parameter. ISO 3166-1 alpha-3 code of the reporting country, in capitals, such as `GBR`. A code that is not a country answers 400. A country with no figures answers 404 `country_not_covered`.
            hs: Required path parameter. An HS code of 2, 4 or 6 digits, such as `85`, `8517` or `851713`. Any other length answers 400. A code that has no name in the HS edition and no rows for the country answers 404 `hs_code_not_found`. Thailand is held at 4 digits, so for Thailand a code of 6 digits answers 404 `basis_not_available`.
            basis: Optional query parameter.
            change: Optional query parameter.
            currency: Optional query parameter.
            cursor: Optional query parameter.
            end: Optional query parameter.
            flow: Optional query parameter.
            include_groups: Optional query parameter.
            limit: Optional query parameter.
            partner: Optional query parameter.
            share: Optional query parameter.
            start: Optional query parameter.
            top: Optional query parameter.
            ytd: Optional query parameter.

        Returns:
            AsyncIterator[TradePartnerRow]: Items yielded lazily across pages.
        """

        async def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.TradePartnerRow], str | None]:
            result = await self.product(
                country=country,
                hs=hs,
                basis=basis,
                change=change,
                currency=currency,
                cursor=next_cursor,
                end=end,
                flow=flow,
                include_groups=include_groups,
                limit=limit,
                partner=partner,
                share=share,
                start=start,
                top=top,
                ytd=ytd,
            )
            return [item for item in result.rows], result.next_cursor

        return iterate_async(page, cursor)

    async def products(
        self,
        country: str,
        *,
        basis: str | None = None,
        change: bool | None = None,
        currency: str | None = None,
        cursor: str | None = None,
        end: str | None = None,
        flow: str | None = None,
        hs: str | None = None,
        level: int | None = None,
        limit: int | None = None,
        partner: str | None = None,
        share: bool | None = None,
        start: str | None = None,
        top: int | None = None,
        ytd: bool | None = None,
    ) -> models.TradeProducts:
        """A country's exports and imports by product

        Goods trade of one reporting country from its own customs office, by HS product: `level` 2 (chapters), 4 (headings) or 6 (subheadings). `partner` limits it to one partner and `hs` to codes that start with those digits. Without `start` and `end` the answer is the latest month. At any level a window of more than 12 months held is refused (400 `range_too_large`) unless `hs` or `partner` is given. Every page is one charged call.

        Stability: stable.

        Args:
            country: Required path parameter. ISO 3166-1 alpha-3 code of the reporting country, in capitals, such as `GBR`. A code that is not a country answers 400. A country with no figures answers 404 `country_not_covered`.
            basis: Optional query parameter.
            change: Optional query parameter.
            currency: Optional query parameter.
            cursor: Optional query parameter.
            end: Optional query parameter.
            flow: Optional query parameter.
            hs: Optional query parameter.
            level: Optional query parameter.
            limit: Optional query parameter.
            partner: Optional query parameter.
            share: Optional query parameter.
            start: Optional query parameter.
            top: Optional query parameter.
            ytd: Optional query parameter.

        Returns:
            TradeProducts: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("basis", basis, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("change", change, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("currency", currency, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("end", end, "single", required=False, decimal=False))
        _query.extend(
            encode_query("flow", flow, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("hs", hs, "single", required=False, decimal=False))
        _query.extend(
            encode_query("level", level, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("partner", partner, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("share", share, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("start", start, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("top", top, "single", required=False, decimal=False))
        _query.extend(encode_query("ytd", ytd, "single", required=False, decimal=False))
        return await self._transport.request(
            "GET",
            encode_path("/v1/trade/{country}/products", {"country": country}),
            _query,
            None,
            models.decode_TradeProducts,
        )

    def products_iter(
        self,
        country: str,
        *,
        basis: str | None = None,
        change: bool | None = None,
        currency: str | None = None,
        cursor: str | None = None,
        end: str | None = None,
        flow: str | None = None,
        hs: str | None = None,
        level: int | None = None,
        limit: int | None = None,
        partner: str | None = None,
        share: bool | None = None,
        start: str | None = None,
        top: int | None = None,
        ytd: bool | None = None,
    ) -> AsyncIterator[models.TradeProductRow]:
        """A country's exports and imports by product

        Goods trade of one reporting country from its own customs office, by HS product: `level` 2 (chapters), 4 (headings) or 6 (subheadings). `partner` limits it to one partner and `hs` to codes that start with those digits. Without `start` and `end` the answer is the latest month. At any level a window of more than 12 months held is refused (400 `range_too_large`) unless `hs` or `partner` is given. Every page is one charged call.

        Stability: stable.

        Args:
            country: Required path parameter. ISO 3166-1 alpha-3 code of the reporting country, in capitals, such as `GBR`. A code that is not a country answers 400. A country with no figures answers 404 `country_not_covered`.
            basis: Optional query parameter.
            change: Optional query parameter.
            currency: Optional query parameter.
            cursor: Optional query parameter.
            end: Optional query parameter.
            flow: Optional query parameter.
            hs: Optional query parameter.
            level: Optional query parameter.
            limit: Optional query parameter.
            partner: Optional query parameter.
            share: Optional query parameter.
            start: Optional query parameter.
            top: Optional query parameter.
            ytd: Optional query parameter.

        Returns:
            AsyncIterator[TradeProductRow]: Items yielded lazily across pages.
        """

        async def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.TradeProductRow], str | None]:
            result = await self.products(
                country=country,
                basis=basis,
                change=change,
                currency=currency,
                cursor=next_cursor,
                end=end,
                flow=flow,
                hs=hs,
                level=level,
                limit=limit,
                partner=partner,
                share=share,
                start=start,
                top=top,
                ytd=ytd,
            )
            return [item for item in result.rows], result.next_cursor

        return iterate_async(page, cursor)

    async def list_hs_codes(
        self,
        *,
        cursor: str | None = None,
        edition: str | None = None,
        level: int | None = None,
        limit: int | None = None,
        parent: str | None = None,
        q: str | None = None,
    ) -> models.HsCodeList:
        """Search or list HS codes

        The Harmonized System codes of one edition (2007, 2012, 2017 or 2022) at 2, 4 and 6 digits. `q` searches the names: chapters come first, then headings, then subheadings. `parent` lists the children of a code and `level` keeps one length. Editions are never converted into each other. Every page is one charged call.

        Stability: stable.

        Args:
            cursor: Optional query parameter.
            edition: Optional query parameter.
            level: Optional query parameter.
            limit: Optional query parameter.
            parent: Optional query parameter.
            q: Optional query parameter.

        Returns:
            HsCodeList: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("edition", edition, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("level", level, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("parent", parent, "single", required=False, decimal=False)
        )
        _query.extend(encode_query("q", q, "single", required=False, decimal=False))
        return await self._transport.request(
            "GET",
            encode_path("/v1/trade/hs-codes", {}),
            _query,
            None,
            models.decode_HsCodeList,
        )

    def list_hs_codes_iter(
        self,
        *,
        cursor: str | None = None,
        edition: str | None = None,
        level: int | None = None,
        limit: int | None = None,
        parent: str | None = None,
        q: str | None = None,
    ) -> AsyncIterator[models.HsCode]:
        """Search or list HS codes

        The Harmonized System codes of one edition (2007, 2012, 2017 or 2022) at 2, 4 and 6 digits. `q` searches the names: chapters come first, then headings, then subheadings. `parent` lists the children of a code and `level` keeps one length. Editions are never converted into each other. Every page is one charged call.

        Stability: stable.

        Args:
            cursor: Optional query parameter.
            edition: Optional query parameter.
            level: Optional query parameter.
            limit: Optional query parameter.
            parent: Optional query parameter.
            q: Optional query parameter.

        Returns:
            AsyncIterator[HsCode]: Items yielded lazily across pages.
        """

        async def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.HsCode], str | None]:
            result = await self.list_hs_codes(
                cursor=next_cursor,
                edition=edition,
                level=level,
                limit=limit,
                parent=parent,
                q=q,
            )
            return [item for item in result.codes], result.next_cursor

        return iterate_async(page, cursor)


class AsyncWebhooks:
    def __init__(self, transport: AsyncTransport) -> None:
        self._transport = transport

    async def configuration_history(
        self, destination_id: str
    ) -> models.WebhookHistoryResponse:
        """Configuration History

        Stability: stable.

        Args:
            destination_id: Required path parameter. Webhook destination ID (UUID).

        Returns:
            WebhookHistoryResponse: Decoded response with header metadata.
        """
        _query: Query = []
        return await self._transport.request(
            "GET",
            encode_path(
                "/v1/webhooks/destinations/{destination_id}/history",
                {"destination_id": destination_id},
            ),
            _query,
            None,
            models.decode_WebhookHistoryResponse,
        )

    async def create_destination(
        self,
        *,
        countries: builtins.list[str],
        enabled: bool | None | Unset = UNSET,
        families: builtins.list[str],
        url: str,
    ) -> models.WebhookDestinationCreated:
        """Create Destination

        Stability: stable.

        Args:
            countries: Required body parameter. Countries from the active profile's catalogue.
            enabled: Optional body parameter.
            families: Required body parameter.
            url: Required body parameter.

        Returns:
            WebhookDestinationCreated: Decoded response with header metadata.
        """
        _query: Query = []
        return await self._transport.request(
            "POST",
            encode_path("/v1/webhooks/destinations", {}),
            _query,
            encode_body(
                {
                    "countries": countries,
                    "enabled": enabled,
                    "families": families,
                    "url": url,
                }
            ),
            models.decode_WebhookDestinationCreated,
        )

    async def delete_destination(self, destination_id: str) -> models.NoContent:
        """Delete Destination

        Stability: stable.

        Args:
            destination_id: Required path parameter. Webhook destination ID (UUID).

        Returns:
            NoContent: Decoded response with header metadata.
        """
        _query: Query = []
        return await self._transport.request(
            "DELETE",
            encode_path(
                "/v1/webhooks/destinations/{destination_id}",
                {"destination_id": destination_id},
            ),
            _query,
            None,
            models.decode_NoContent,
        )

    async def delivery_history(
        self,
        destination_id: str,
        *,
        cursor: str | None = None,
        limit: int | None = None,
    ) -> models.WebhookDeliveriesResponse:
        """Delivery History

        Stability: stable.

        Args:
            destination_id: Required path parameter. Webhook destination ID (UUID).
            cursor: Optional query parameter.
            limit: Optional query parameter.

        Returns:
            WebhookDeliveriesResponse: Decoded response with header metadata.
        """
        _query: Query = []
        _query.extend(
            encode_query("cursor", cursor, "single", required=False, decimal=False)
        )
        _query.extend(
            encode_query("limit", limit, "single", required=False, decimal=False)
        )
        return await self._transport.request(
            "GET",
            encode_path(
                "/v1/webhooks/destinations/{destination_id}/deliveries",
                {"destination_id": destination_id},
            ),
            _query,
            None,
            models.decode_WebhookDeliveriesResponse,
        )

    def delivery_history_iter(
        self,
        destination_id: str,
        *,
        cursor: str | None = None,
        limit: int | None = None,
    ) -> AsyncIterator[models.WebhookDelivery]:
        """Delivery History

        Stability: stable.

        Args:
            destination_id: Required path parameter. Webhook destination ID (UUID).
            cursor: Optional query parameter.
            limit: Optional query parameter.

        Returns:
            AsyncIterator[WebhookDelivery]: Items yielded lazily across pages.
        """

        async def page(
            next_cursor: str | None,
        ) -> tuple[builtins.list[models.WebhookDelivery], str | None]:
            result = await self.delivery_history(
                destination_id=destination_id, cursor=next_cursor, limit=limit
            )
            return [item for item in result.deliveries], result.next_cursor

        return iterate_async(page, cursor)

    async def get_destination(
        self, destination_id: str
    ) -> models.WebhookDestinationResponse:
        """Get Destination

        Stability: stable.

        Args:
            destination_id: Required path parameter. Webhook destination ID (UUID).

        Returns:
            WebhookDestinationResponse: Decoded response with header metadata.
        """
        _query: Query = []
        return await self._transport.request(
            "GET",
            encode_path(
                "/v1/webhooks/destinations/{destination_id}",
                {"destination_id": destination_id},
            ),
            _query,
            None,
            models.decode_WebhookDestinationResponse,
        )

    async def list_destinations(self) -> models.WebhookDestinationList:
        """List Destinations

        Stability: stable.

        Returns:
            WebhookDestinationList: Decoded response with header metadata.
        """
        _query: Query = []
        return await self._transport.request(
            "GET",
            encode_path("/v1/webhooks/destinations", {}),
            _query,
            None,
            models.decode_WebhookDestinationList,
        )

    async def replay_delivery(
        self, delivery_id: str, destination_id: str
    ) -> models.NoContent:
        """Replay Delivery

        Stability: stable.

        Args:
            delivery_id: Required path parameter. Delivery ID (UUID).
            destination_id: Required path parameter. Webhook destination ID (UUID).

        Returns:
            NoContent: Decoded response with header metadata.
        """
        _query: Query = []
        return await self._transport.request(
            "POST",
            encode_path(
                "/v1/webhooks/destinations/{destination_id}/deliveries/{delivery_id}/replay",
                {"delivery_id": delivery_id, "destination_id": destination_id},
            ),
            _query,
            None,
            models.decode_NoContent,
        )

    async def rotate_secret(
        self, destination_id: str
    ) -> models.WebhookDestinationCreated:
        """Rotate Secret

        Stability: stable.

        Args:
            destination_id: Required path parameter. Webhook destination ID (UUID).

        Returns:
            WebhookDestinationCreated: Decoded response with header metadata.
        """
        _query: Query = []
        return await self._transport.request(
            "POST",
            encode_path(
                "/v1/webhooks/destinations/{destination_id}/rotate-secret",
                {"destination_id": destination_id},
            ),
            _query,
            None,
            models.decode_WebhookDestinationCreated,
        )

    async def test_destination(self, destination_id: str) -> models.WebhookTestResponse:
        """Test Destination

        Stability: stable.

        Args:
            destination_id: Required path parameter. Webhook destination ID (UUID).

        Returns:
            WebhookTestResponse: Decoded response with header metadata.
        """
        _query: Query = []
        return await self._transport.request(
            "POST",
            encode_path(
                "/v1/webhooks/destinations/{destination_id}/test",
                {"destination_id": destination_id},
            ),
            _query,
            None,
            models.decode_WebhookTestResponse,
        )

    async def update_destination(
        self,
        destination_id: str,
        *,
        countries: builtins.list[str],
        enabled: bool | None,
        families: builtins.list[str],
        url: str,
    ) -> models.WebhookDestinationResponse:
        """Update Destination

        Stability: stable.

        Args:
            destination_id: Required path parameter. Webhook destination ID (UUID).
            countries: Required body parameter. Countries from the active profile's catalogue.
            enabled: Required body parameter.
            families: Required body parameter.
            url: Required body parameter.

        Returns:
            WebhookDestinationResponse: Decoded response with header metadata.
        """
        _query: Query = []
        return await self._transport.request(
            "PATCH",
            encode_path(
                "/v1/webhooks/destinations/{destination_id}",
                {"destination_id": destination_id},
            ),
            _query,
            encode_body(
                {
                    "countries": countries,
                    "enabled": enabled,
                    "families": families,
                    "url": url,
                }
            ),
            models.decode_WebhookDestinationResponse,
        )


class AsyncStableOperations:
    def __init__(self, transport: AsyncTransport) -> None:
        self.agent_signup = AsyncAgentSignup(transport)
        self.calendar_subscriptions = AsyncCalendarSubscriptions(transport)
        self.calendars = AsyncCalendars(transport)
        self.commodities = AsyncCommodities(transport)
        self.company_calendars = AsyncCompanyCalendars(transport)
        self.economics = AsyncEconomics(transport)
        self.equities = AsyncEquities(transport)
        self.events = AsyncEvents(transport)
        self.filings = AsyncFilings(transport)
        self.funds = AsyncFunds(transport)
        self.fx = AsyncFx(transport)
        self.positions = AsyncPositions(transport)
        self.predictions = AsyncPredictions(transport)
        self.sanctions = AsyncSanctions(transport)
        self.trade = AsyncTrade(transport)
        self.webhooks = AsyncWebhooks(transport)
        self.unstable = AsyncUnstableOperations(transport)


class AsyncUnstableOperations:
    def __init__(self, transport: AsyncTransport) -> None:
        pass
