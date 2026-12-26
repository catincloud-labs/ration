"""Edge cases of `test_postgres_failed_connect.py`: more addresses, the same branches.

Run on the branch and recorded there, not merged: `AGENTS.md`, *Tests merged to
main*. Each is another spelling of an address the store already refuses.
"""

from __future__ import annotations

import traceback

import pytest

from ration.contract import Unreachable
from ration.postgres import PostgresStore
from tests.test_postgres_failed_connect import _address, _chained, _quoted


@pytest.mark.parametrize(
    "address",
    [
        pytest.param(_address("zebra fish"), id="space"),
        pytest.param(_address("zebra@fish"), id="at"),
        pytest.param(_address("zebra%00fish"), id="percent-zero"),
        pytest.param(_address("zebra@[fish"), id="open-bracket"),
        pytest.param(_address("zebra@[fish]quagga"), id="closed-bracket"),
        pytest.param(_address("zebra@fish,quagga"), id="comma-makes-two-hosts"),
        pytest.param(_address("zebra\udcfffish"), id="lone-surrogate"),
        pytest.param(_address("zebra@" + "fish" * 20), id="label-too-long"),
        pytest.param(
            "host=127.0.0.1 port=1 user=someone password=zebra fish",
            id="key-value-space",
        ),
        pytest.param(
            "postgre://someone:zebrafish@127.0.0.1:1/none", id="whole-address-quoted"
        ),
        pytest.param(_address("zebrafish") + "?sslmode=quagga", id="bad-sslmode"),
    ],
)
def test_no_other_address_is_quoted(address: str) -> None:
    with pytest.raises(Unreachable) as caught:
        PostgresStore(address).read("key")

    assert _quoted(str(caught.value)) == []
    assert _quoted("".join(traceback.format_exception(caught.value))) == []
    assert list(_chained(caught.value)) == []
