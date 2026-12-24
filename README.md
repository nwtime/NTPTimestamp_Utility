# NTP Timestamp Utilities

This repository contains utilities for mapping Network Time Protocol (NTP) timestamps, offsets and delays.

## Overview

The 32-bit NTP timestamp format wraps after approximately 136 years. The first
wrap from era 0 to era 1 occurs on **February 7, 2036**, and the next occurs
on **March 15, 2172**.

These utilities help developers test and understand timestamp rollover behavior
by converting timestamps, calculating eras, handling wrap-around differences,
and calculating NTP clock offset and round-trip delay.

The offset should be applied to the local clocks to synchronize them with the NTP server. The round-trip delay is used to estimate the network latency between the client and server. While the delay in these calculations are assumed to be symmetric, in practice, the delay may vary due to network conditions. These utilities provide a way to calculate and analyze these values for better time synchronization but to not change the calculated offset to be applied.

These utilities are intended for handling the NTP timestamps as documented in [RFC 5905#section-6](https://datatracker.ietf.org/doc/html/rfc5905#section-6) and correctly handling the offset and delay calculations as described in [RFC 5905 Section 4](https://datatracker.ietf.org/doc/html/rfc5905#section-4).

These utilities are useful for developers working with NTP servers, clients, or any system that relies on accurate time synchronization. They do not implement the full NTP protocol but provide essential tools for timestamp manipulation and analysis. Nor can they be used to perform general calculations between two timestamps, as the era must be known for each timestamp to perform the calculations correctly.

All NTP era calculations use the NTP epoch:

```text
January 1, 1900 00:00:00 UTC
```

## Features

- Convert Unix timestamps to NTP timestamps
- Convert NTP timestamps back to Unix timestamps
- Convert Unix timestamps to ISO 8601 date strings
- Determine the NTP era for a given time
- Subtract NTP timestamps across rollover boundaries
- Calculate NTP clock offset and round-trip delay
- Demonstrate rollover behavior around 2036 and 2172

## Project Files

| File | Purpose |
| --- | --- |
| `NtpTimestamp.py` | Defines the 64-bit NTP timestamp container |
| `NtpMappers.py` | Converts timestamps and calculates eras, offsets, and delays |
| `UnixTimeMappers.py` | Converts between Unix timestamps and ISO 8601 strings |

## Test Files

| File | Purpose |
| --- | --- |
| `tests/NTP_Timestamps_tests.py` | Contains timestamp and offset test scenarios |


## Requirements

- Python 3
- NumPy

Install NumPy with:

```shell
python3 -m pip install numpy
```

## Usage

Run the timestamp test scenarios:

```shell
python3 tests/NTP_Timestamps_tests.py
```

Example conversion:

```python
import NtpMappers

unix_time = 2085978480  # 2036-02-07 06:28:00 UTC

ntp_time = NtpMappers.unix_to_ntp_time(unix_time)
print(ntp_time)

era = NtpMappers.get_NTP_era(unix_time)
print(era)
```