#!/usr/bin/env python3
"""Regression tests for explicit MIPS relocation identity resolution."""

import json
from pathlib import Path

from psx_raw import relocated_word, symbol_address


def main():
    cases = {
        "DAT_801b29a1": 0x801B29A1,
        "FUN_0x8010488c": 0x8010488C,
        "func_0x80104a68": 0x80104A68,
        "PTR_FUN_801e6c5c": 0x801E6C5C,
    }
    resolved = {}
    for name, expected in cases.items():
        address, source = symbol_address(name)
        assert address == expected, (name, address, expected)
        assert source == "symbol-address-suffix", (name, source)
        resolved[name] = hex(address)
    unknown, source = symbol_address("ChangeTh")
    assert unknown is None and source == ""
    mapped, source = symbol_address("ChangeTh", {"ChangeTh": "0x800d66d4"})
    assert mapped == 0x800D66D4 and source == "manifest-symbol-map"
    assert relocated_word(0x0C000000, {"type": 4, "resolved_address": "0x8010488c"}) == 0x0C041223
    assert relocated_word(0x3C010000, {"type": 5, "resolved_address": "0x801b29a1"}) == 0x3C01801B
    assert relocated_word(0x34210000, {"type": 6, "resolved_address": "0x801b29a1"}) == 0x342129A1
    assert relocated_word(0x0C000000, {"type": 4, "resolved_address": ""}) is None
    result = {"status": "passed", "address_suffix_cases": resolved, "unknown_symbol": "ChangeTh", "hi16_lo16_addend_policy": "zero-addend-only"}
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
