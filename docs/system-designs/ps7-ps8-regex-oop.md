# System Designs — PS7 & PS8: Regular Expressions & OOP (`#35`–`#42`)

[<- Back to Master System Design](../SYSTEM_DESIGN.md) | [<- Back to README](../../README.md)

Covers the **5 regex parsing/validation modules** (`ps7_regex/`) and **3 OOP / PDF / calendar systems** (`ps8_oop/`), featuring strict octal-safe IPv4 regexes, 12h/24h time validation, word-boundary matching, bounded `Jar` encapsulation, pure-Python cardinal number words, and a dependency-free PDF 1.4 generator.

```mermaid
classDiagram
    class Jar {
        -int _capacity
        -int _size
        +capacity int
        +size int
        +deposit(int n) void
        +withdraw(int n) void
        +__str__() str
    }
    class Shirtificate {
        +PAGE_WIDTH float
        +PAGE_HEIGHT float
        +str recipient_name
        +render_pdf_bytes() bytes
        +save(output_path) Path
    }
```

## Module Index

| # | Module | Core Technique | Time Complexity | Space Complexity | Source |
|---|--------|----------------|-----------------|------------------|--------|
| 35 | [`numb3rs`](#35-numb3rs) | Anchored octet regex (`0..255`) | `O(n)` | `O(1)` | [`numb3rs.py`](../../psets/ps7_regex/numb3rs.py) |
| 36 | [`watch`](#36-watch) | Case-insensitive `<iframe>` regex | `O(n)` | `O(1)` | [`watch.py`](../../psets/ps7_regex/watch.py) |
| 37 | [`working`](#37-working) | Group regex + 12h->24h helper | `O(1)` | `O(1)` | [`working.py`](../../psets/ps7_regex/working.py) |
| 38 | [`um`](#38-um) | Whole-word `\bum\b` counter | `O(n)` | `O(m)` matches | [`um.py`](../../psets/ps7_regex/um.py) |
| 39 | [`response`](#39-response) | Length + structural + domain email check | `O(n)` | `O(n)` | [`response.py`](../../psets/ps7_regex/response.py) |
| 40 | [`seasons`](#40-seasons) | `date.fromisoformat` + recursive chunk words | `O(log10 mins)` | `O(log10 mins)` | [`seasons.py`](../../psets/ps8_oop/seasons.py) |
| 41 | [`jar`](#41-jar) | Property-guarded OOP inventory | `O(1)` ops / `O(n)` str | `O(1)` state | [`jar.py`](../../psets/ps8_oop/jar.py) |
| 42 | [`shirtificate`](#42-shirtificate) | Raw PDF 1.4 object/xref generator | `O(1)` | `O(1)` | [`shirtificate.py`](../../psets/ps8_oop/shirtificate.py) |

---

### 35. numb3rs

- **Source**: [`numb3rs.py`](../../psets/ps7_regex/numb3rs.py)
- **API Contract**: `validate(ip: str) -> bool`
- **Design**: Matches exact anchored quad pattern using octet group `(?:25[0-5]|2[0-4]\d|1\d\d|[1-9]\d|\d)`, rejecting both values `> 255` and multi-digit leading zeros (`"192.168.001.1"`).
- **Complexity & Guards**: `O(n)` compiled regex match; non-`str` inputs safely return `False`.

### 36. watch

- **Source**: [`watch.py`](../../psets/ps7_regex/watch.py)
- **API Contract**: `parse(html: str) -> str | None`
- **Design**: Searches `<iframe ... src="...">` attributes supporting optional `www.` and `http://`/`https://` embed schemes, normalizing matched video IDs to `https://youtu.be/<id>`.
- **Complexity & Guards**: `O(n)` HTML scan; ignores non-YouTube domains and returns `None` cleanly on non-`str` or absent iframe tags.

### 37. working

- **Source**: [`working.py`](../../psets/ps7_regex/working.py)
- **API Contract**: `convert(schedule: str) -> str`
- **Design**: Parses `H[:MM] AM|PM to H[:MM] AM|PM` via `_RANGE_RE`, shares `_to_24h` conversion helper mapping `12 AM -> 00` and `12 PM -> 12`, and validates `1 <= hour <= 12` & `0 <= minute < 60`.
- **Complexity & Guards**: `O(1)` time/space; raises `TypeError` on non-`str` and `ValueError` on out-of-range minutes (`:60`), missing `" to "`, or malformed ranges.

### 38. um

- **Source**: [`um.py`](../../psets/ps7_regex/um.py)
- **API Contract**: `count(text: str) -> int`
- **Design**: Uses compiled `\bum\b` word-boundary regex with `re.IGNORECASE` so substrings like `"yummy"` or `"album"` are never miscounted.
- **Complexity & Guards**: `O(n)` scan; raises `TypeError` on non-`str`.

### 39. response

- **Source**: [`response.py`](../../psets/ps7_regex/response.py)
- **API Contract**: `is_valid_email(email: str) -> bool`, `classify(email: str) -> str`
- **Design**: Combines RFC length bounds (`<= 254` total, `<= 64` local part), consecutive-dot / edge-dot rejections, alphabetic `>= 2`-char TLD verification, and `_EMAIL_RE` full match without requiring third-party packages.
- **Complexity & Guards**: `O(n)` linear verification; gracefully returns `False` / `"Invalid"` on malformed or non-`str` inputs.

### 40. seasons

- **Source**: [`seasons.py`](../../psets/ps8_oop/seasons.py)
- **API Contract**: `minutes_since_birth(birth_iso, reference_date=None) -> int`, `number_to_words(n: int) -> str`, `format_age_minutes(birth_iso, reference_date=None) -> str`
- **Design**: Computes whole-day minutes cleanly using `datetime.date` (`delta.days * 1440`) alongside an injectable `reference_date` for deterministic time testing, and implements an offline 1000-scale English cardinal engine matching CS50's comma-separated word formatting (omitting `"and"`).
- **Complexity & Guards**: `O(log10 minutes)` word assembly; raises `ValueError` on non-ISO dates or future birth dates.

### 41. jar

- **Source**: [`jar.py`](../../psets/ps8_oop/jar.py)
- **API Contract**: `Jar(capacity: int = 12)` with read-only `@property` `capacity`/`size`, `deposit(n)`, `withdraw(n)`, `__str__()`
- **Design**: Protects internal state `_capacity` and `_size` behind read-only properties and validates invariants before mutating balance (`0 <= size <= capacity`), visualizing capacity via `"\U0001F36A" * size`.
- **Complexity & Guards**: `O(1)` deposit/withdraw/properties, `O(size)` `__str__()`; rejects negative numbers and `bool` arguments with `ValueError`.

### 42. shirtificate

- **Source**: [`shirtificate.py`](../../psets/ps8_oop/shirtificate.py)
- **API Contract**: `Shirtificate(recipient_name: str)` with `render_pdf_bytes() -> bytes` and `save(output_path="shirtificate.pdf") -> Path`
- **Design**: Pure-Python PDF 1.4 object/stream builder emitting an A4 portrait (`595 x 842` pt) page containing Helvetica-Bold title text, a vector crimson t-shirt polygon path, and escaped recipient banner (`"<Name> took CS50"`) centered across the chest with byte-accurate `xref` offsets readable by `PyPDF2` and desktop viewers alike.
- **Complexity & Guards**: `O(1)` PDF generation; rejects empty/blank names (`ValueError`) and escapes PDF string delimiters `(`, `)`, `\`.
