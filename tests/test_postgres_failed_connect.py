"""A connection that does not open: what the refusal says, and what it withholds.

Not a conformance test, for the reason `test_postgres_killed_connection.py`
gives: property 3 asks that a store which cannot be reached raises
`Unreachable`, and asks nothing of the words. An address that carries a password
is this backend's plumbing, and a store with no such address has nothing here to
be judged on.

**The driver can quote part or all of an address it could not use.** A password
holding a `%`, a space or an `@` that was not percent-encoded makes an address
the driver refuses, and its message repeats the part it refused, which is part
of the password. A caller that logs the refusal, or ends in a traceback, would
write that down. So a failed connect says the driver's error type and none of
its words, and holds the driver's exception nowhere a traceback or a logger
would find it: not as `__cause__`, and not as `__context__`, where `raise ...
from None` leaves it.

No server is needed for that half: these addresses fail before anything is
dialled. Where a connection has to open first, one is scripted.

**Every test here also runs against the stores built wrong on purpose that
break its rule**, `xfail(strict=True)`, by the mechanism
`test_postgres_killed_connection.py` describes. That is also what shows the
driver still quotes: were it to stop, the store that copies its message would
pass, and the run would be red.
"""

from __future__ import annotations

import traceback
from collections.abc import Iterator
from dataclasses import dataclass
from typing import Any

import psycopg
import pytest

from ration.contract import Unreachable
from ration.postgres import PostgresStore

#: Made up, and the password is always built from these pieces, so a message
#: that quotes part of one is caught as surely as one that quotes the whole.
_PIECES = ("zebra", "fish", "quagga")


def _address(password: str) -> str:
    return f"postgresql://someone:{password}@127.0.0.1:1/none"


#: The driver refuses it and repeats it: `invalid percent-encoded token`.
_QUOTED = _address("zebra%fish")


# -- the stores, one right and the rest wrong ------------------------------

#: What this file holds the store to. A test declares exactly one.
_RULES = frozenset(
    {
        "the-message-withholds",
        "nothing-is-chained",
        "the-type-is-named",
        "an-unusable-address-is-refused",
        "an-opened-connection-keeps-its-words",
        "the-callable-is-the-callers",
    }
)


class _QuotesTheDriver(PostgresStore):
    """Copies the driver's message, which is the natural way to be helpful."""

    def _connect(self) -> tuple[Any, bool]:
        dsn = self._dsn()
        try:
            return psycopg.connect(dsn), False
        except (psycopg.Error, UnicodeError) as exc:
            said = f"{type(exc).__name__}: {exc}"
        raise Unreachable(said)


class _HidesItFromTheTraceback(PostgresStore):
    """`from None` stops the traceback printing it, and leaves it on `__context__`."""

    def _connect(self) -> tuple[Any, bool]:
        dsn = self._dsn()
        try:
            return psycopg.connect(dsn), False
        except (psycopg.Error, UnicodeError) as exc:
            raise Unreachable(type(exc).__name__) from None


class _NamesItAsTheCause(PostgresStore):
    """Raised clear of the `except` block, so `__cause__` is the only place it is held."""

    def _connect(self) -> tuple[Any, bool]:
        dsn = self._dsn()
        try:
            return psycopg.connect(dsn), False
        except (psycopg.Error, UnicodeError) as exc:
            cause = exc
        raise Unreachable(type(cause).__name__) from cause


class _SaysOnlyThatItFailed(PostgresStore):
    """Withholds the type with the words, and leaves a caller nothing to act on."""

    def _connect(self) -> tuple[Any, bool]:
        try:
            return super()._connect()
        except Unreachable:
            pass
        raise Unreachable("the connection did not open")


class _CatchesTheDriversErrorsAlone(PostgresStore):
    """Takes `psycopg.Error` for every way a connect can fail."""

    def _connect(self) -> tuple[Any, bool]:
        dsn = self._dsn()
        try:
            return psycopg.connect(dsn), False
        except psycopg.Error as exc:
            said = type(exc).__name__
        raise Unreachable(said)


class _WithholdsEverywhere(PostgresStore):
    """The generalisation: a lost connection loses its reason too."""

    def _execute(self, sql: str, params: dict[str, Any] | None) -> Any:
        self._connect()  # a connect that fails is refused here, as it should be
        try:
            return super()._execute(sql, params)
        except Unreachable:
            pass
        raise Unreachable("the driver's own words are withheld")


class _AnswersForTheCallable(PostgresStore):
    """Resolves the address inside the `try`, so the caller's own bug reads as an outage."""

    def _connect(self) -> tuple[Any, bool]:
        try:
            return super()._connect()
        except UnicodeError as exc:
            said = type(exc).__name__
        raise Unreachable(said)


@dataclass(frozen=True)
class _Build:
    name: str
    store: type[PostgresStore]
    violates: str = ""


_BUILDS = [
    _Build("correct", PostgresStore),
    _Build("quotes-the-driver", _QuotesTheDriver, "the-message-withholds"),
    _Build("hides-it-from-the-traceback", _HidesItFromTheTraceback, "nothing-is-chained"),
    _Build("names-it-as-the-cause", _NamesItAsTheCause, "nothing-is-chained"),
    _Build("says-only-that-it-failed", _SaysOnlyThatItFailed, "the-type-is-named"),
    _Build(
        "catches-the-drivers-errors-alone",
        _CatchesTheDriversErrorsAlone,
        "an-unusable-address-is-refused",
    ),
    _Build(
        "withholds-everywhere",
        _WithholdsEverywhere,
        "an-opened-connection-keeps-its-words",
    ),
    _Build(
        "answers-for-the-callable",
        _AnswersForTheCallable,
        "the-callable-is-the-callers",
    ),
]


def _holds(rule: str) -> pytest.MarkDecorator:
    """Run the test against the correct build and each that breaks `rule`, expecting those to fail."""
    assert rule in _RULES, rule
    broken = pytest.mark.xfail(
        strict=True,
        reason=f"breaks {rule} on purpose; if this passes, the rule is not being tested",
    )
    return pytest.mark.parametrize(
        "build",
        [
            pytest.param(build, id=build.name, marks=[broken] if build.violates else [])
            for build in _BUILDS
            if build.violates in ("", rule)
        ],
    )


def test_every_rule_has_a_store_that_breaks_it() -> None:
    """A rule no build violates is a rule only ever seen to pass."""
    assert _RULES == {build.violates for build in _BUILDS if build.violates}


# -- the connection that does not open -------------------------------------


def _refusal(build: _Build, address: str) -> Unreachable:
    with pytest.raises(Unreachable) as caught:
        build.store(address).read("key")
    return caught.value


def _chained(error: BaseException) -> Iterator[BaseException]:
    """Every exception reachable from `error`, suppressed or not, without `error`."""
    for linked in (error.__cause__, error.__context__):
        if linked is not None:
            yield linked
            yield from _chained(linked)


def _quoted(refusal: Unreachable) -> list[str]:
    """The pieces of the password in what the refusal itself prints: its message and its notes.

    `chain=False` because what is chained to it is `nothing-is-chained`'s
    question. A traceback prints this and the chain, and nothing else.
    """
    printed = "".join(traceback.format_exception(refusal, chain=False))
    return [piece for piece in _PIECES if piece in printed]


@_holds("the-message-withholds")
@pytest.mark.parametrize(
    "address",
    [
        # A `ProgrammingError`, raised where the address is parsed.
        pytest.param(_QUOTED, id="percent"),
        # An `OperationalError`, raised where the rest of the password is taken
        # for a host name: `failed to resolve host 'fish@127.0.0.1'`.
        pytest.param(_address("zebra@fish"), id="at"),
    ],
)
def test_the_message_holds_no_piece_of_the_password(build: _Build, address: str) -> None:
    assert _quoted(_refusal(build, address)) == []


@_holds("nothing-is-chained")
def test_the_drivers_exception_is_not_reachable_from_the_refusal(build: _Build) -> None:
    assert [type(error).__name__ for error in _chained(_refusal(build, _QUOTED))] == []


@_holds("the-type-is-named")
def test_the_message_names_the_drivers_error_type(build: _Build) -> None:
    # What is left for a caller to act on: `ProgrammingError` is an address to
    # correct, where `ConnectionTimeout` is a server to look for.
    assert "ProgrammingError" in str(_refusal(build, _QUOTED))


@_holds("an-unusable-address-is-refused")
@pytest.mark.parametrize(
    "password",
    [
        # Percent-decodes to a byte that is not UTF-8: `UnicodeDecodeError`.
        pytest.param("zebra%fffish", id="undecodable"),
        # The `@` ends the password early, and the rest is a host name with an
        # empty label. Encoding it for the lookup raises a `UnicodeError` that
        # is not a `UnicodeDecodeError`, and nothing is looked up.
        pytest.param("zebra@fish..quagga", id="unencodable-host"),
    ],
)
def test_an_address_the_driver_cannot_encode_or_decode_is_refused(
    build: _Build, password: str
) -> None:
    # A `UnicodeError` can keep the address out of its message and still hold it
    # in its `repr`, and on `object`, so the refusal is searched here too.
    assert _quoted(_refusal(build, _address(password))) == []


# -- what is left alone ----------------------------------------------------


class _DiesOnTheFirstStatement:
    """A connection that opened, and that the server then ended."""

    closed = False

    def execute(self, sql: str, params: dict[str, Any] | None = None) -> None:
        raise psycopg.errors.AdminShutdown(
            "terminating connection due to administrator command"
        )

    def close(self) -> None:
        self.closed = True


@_holds("an-opened-connection-keeps-its-words")
def test_an_error_from_a_connection_that_opened_keeps_its_words(
    build: _Build, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr(psycopg, "connect", lambda *_, **__: _DiesOnTheFirstStatement())

    with pytest.raises(Unreachable, match="due to administrator command"):
        build.store(_address("zebrafish")).read("key")


@_holds("the-callable-is-the-callers")
def test_an_error_the_callers_own_callable_raises_is_left_alone(build: _Build) -> None:
    """The one error here that could be mistaken for the driver's, by its type."""

    def address() -> str:
        return b"\xff".decode()

    with pytest.raises(UnicodeDecodeError):
        build.store(address).read("key")
