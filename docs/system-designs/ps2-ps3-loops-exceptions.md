# System Designs — PS2 & PS3: Loops & Exception Handling (`#12`–`#20`)

[<- Back to Master System Design](../SYSTEM_DESIGN.md) | [<- Back to README](../../README.md)

Covers **9 iterative, stateful, and exception-resilient modules**: string rewriters, a stateful coin vending machine, vanity plate rule checks, lookup tables, interactive accumulators, and middle-endian date conversion.

```mermaid
stateDiagram-v2
    [*] --> Idle : CokeMachine(price=50)
    Idle --> Partial : insert_coin(25/10/5), due > 0
    Partial --> Partial : insert_coin(c), due > 0
    Partial --> Paid : amount_due <= 0
    Idle --> Paid : price fulfilled
    Paid --> [*] : change_owed
```

## Module Index

| # | Module | Core Technique | Time Complexity | Space Complexity | Source |
|---|--------|----------------|-----------------|------------------|--------|
| 12 | [`camel`](#12-camel) | Uppercase boundary scan | `O(n)` | `O(n)` | [`camel.py`](../../psets/ps2_loops/camel.py) |
| 13 | [`coke`](#13-coke) | Stateful coin balance FSM | `O(1)` per coin | `O(1)` | [`coke.py`](../../psets/ps2_loops/coke.py) |
| 14 | [`twttr`](#14-twttr) | Character `frozenset` filter | `O(n)` | `O(n)` | [`twttr.py`](../../psets/ps2_loops/twttr.py) |
| 15 | [`plates`](#15-plates) | Sequential invariant scanner | `O(n)` (`<= 6`) | `O(1)` | [`plates.py`](../../psets/ps2_loops/plates.py) |
| 16 | [`nutrition`](#16-nutrition) | Case-folded FDA dict lookup | `O(n)` | `O(1)` | [`nutrition.py`](../../psets/ps2_loops/nutrition.py) |
| 17 | [`fuel`](#17-fuel) | Integer ratio + threshold map | `O(n)` | `O(1)` | [`fuel.py`](../../psets/ps3_exceptions/fuel.py) |
| 18 | [`taqueria`](#18-taqueria) | Case-folded menu + running sum | `O(k)` per item | `O(items)` | [`taqueria.py`](../../psets/ps3_exceptions/taqueria.py) |
| 19 | [`grocery`](#19-grocery) | `Counter` tally + `sorted()` keys | `O(m log m)` | `O(m)` | [`grocery.py`](../../psets/ps3_exceptions/grocery.py) |
| 20 | [`outdated`](#20-outdated) | Regex dual-format + `date()` check | `O(1)` | `O(1)` | [`outdated.py`](../../psets/ps3_exceptions/outdated.py) |

---

### 12. camel

- **Source**: [`camel.py`](../../psets/ps2_loops/camel.py)
- **API Contract**: `camel_to_snake(name: str) -> str`
- **Design**: Builds list tokens and inserts `_` strictly before interior uppercase letters when previous token isn't already `_`, cleanly supporting both camelCase and PascalCase.
- **Complexity & Guards**: `O(n)` single pass; raises `TypeError` on non-`str`.

### 13. coke

- **Source**: [`coke.py`](../../psets/ps2_loops/coke.py)
- **API Contract**: `COIN_VALUES = {25, 10, 5}`, `CokeMachine(price_cents=50)`, `simulate_coins(coins, price_cents=50)`
- **Design**: Encapsulates due/change properties and coin gating inside `CokeMachine`, cleanly isolating vending state from interactive CLI looping or batch testing.
- **Complexity & Guards**: `O(1)` per coin insertion; validates integer coin values and positive target prices; silently skips unsupported coin denominations per CS50P spec.

### 14. twttr

- **Source**: [`twttr.py`](../../psets/ps2_loops/twttr.py)
- **API Contract**: `VOWELS: frozenset[str]`, `shorten(word: str) -> str`
- **Design**: Filters string characters against `frozenset("AEIOUaeiou")` via comprehension, leaving numbers, symbols, and whitespace untouched.
- **Complexity & Guards**: `O(n)` time and output space; raises `TypeError` on non-`str`.

### 15. plates

- **Source**: [`plates.py`](../../psets/ps2_loops/plates.py)
- **API Contract**: `is_valid(plate: str) -> bool`
- **Design**: Enforces all Massachusetts CS50 plate rules cleanly in one scan: length `2..6`, ASCII alpha two-char prefix, ASCII alphanumeric characters only, first digit cannot be `'0'`, and no letters allowed once digits begin.
- **Complexity & Guards**: `O(n)` bounded (`n <= 6`), `O(1)` space; returns `False` safely for invalid inputs without raising.

### 16. nutrition

- **Source**: [`nutrition.py`](../../psets/ps2_loops/nutrition.py)
- **API Contract**: `FRUIT_CALORIES: dict[str, int]`, `get_calories(fruit: str) -> int | None`
- **Design**: Stores all 20 official FDA Raw Fruits calories in a constant hash map indexed lowercase (`apple: 130` through `watermelon: 80`), enabling `O(1)` lookup without conditionals.
- **Complexity & Guards**: `O(L)` string normalization; unknown fruits safely yield `None` (no CLI output per CS50P spec).

### 17. fuel

- **Source**: [`fuel.py`](../../psets/ps3_exceptions/fuel.py)
- **API Contract**: `convert(fraction: str) -> int`, `gauge(percentage: int) -> str`
- **Design**: Separates fraction parsing/error-raising (`convert`) from percentage presentation (`gauge`) so PS5-style unit tests and CLI reprompt loops compose cleanly.
- **Complexity & Guards**: `O(L)` fraction parse, `O(1)` gauge check; raises `ZeroDivisionError` for `Y == 0` and `ValueError` for non-integers, negative numbers, or `X > Y`.

### 18. taqueria

- **Source**: [`taqueria.py`](../../psets/ps3_exceptions/taqueria.py)
- **API Contract**: `MENU: dict[str, float]`, `lookup_price(item: str) -> float | None`, `process_order(items: Iterable[str]) -> list[float]`
- **Design**: Precomputes `_NORMALIZED_MENU` once at module load for O(1) case-insensitive lookups across Felipe's Taqueria items, ignoring unknown entries cleanly and stopping gracefully on `EOFError`.
- **Complexity & Guards**: `O(L)` per item lookup; ignores invalid items safely; raises `TypeError` if non-`str` is passed directly.

### 19. grocery

- **Source**: [`grocery.py`](../../psets/ps3_exceptions/grocery.py)
- **API Contract**: `summarize_items(items: Iterable[str]) -> list[tuple[int, str]]`
- **Design**: Accumulates stripped uppercase keys into `collections.Counter` and sorts distinct item names alphabetically.
- **Complexity & Guards**: `O(N + m log m)` where `N` is input lines and `m` is unique items; skips empty lines safely.

### 20. outdated

- **Source**: [`outdated.py`](../../psets/ps3_exceptions/outdated.py)
- **API Contract**: `MONTHS: tuple[str, ...]`, `to_iso_date(raw: str) -> str`
- **Design**: Enforces either numeric `"M/D/YYYY"` or comma-delimited `"Month D, YYYY"` via strict anchored regexes `_NUMERIC_RE` / `_TEXTUAL_RE`, then constructs `datetime.date(year, month, day)` to enforce valid Gregorian leap-year/month bounds before formatting ISO-8601.
- **Complexity & Guards**: `O(1)` parse & date validation; raises `ValueError` on missing commas (`"September 8 1636"`), invalid months (`13`), or impossible calendar days (`2/30/2020`).
