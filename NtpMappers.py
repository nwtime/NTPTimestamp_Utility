"""********************************************************************
*                                                                     *
* Copyright (c) Network Time Foundation 2026                          *
*                                                                     *
* All Rights Reserved                                                 *
*                                                                     *
* Redistribution and use in source and binary forms, with or without  *
* modification, are permitted provided that the following conditions  *
* are met:                                                            *
* 1. Redistributions of source code must retain the above copyright   *
*    notice, this list of conditions and the following disclaimer.    *
* 2. Redistributions in binary form must reproduce the above          *
*    copyright notice, this list of conditions and the following      *
*    disclaimer in the documentation and/or other materials provided  *
*    with the distribution.                                           *
*                                                                     *
* THIS SOFTWARE IS PROVIDED BY THE AUTHORS ``AS IS'' AND ANY EXPRESS  *
* OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED   *
* WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE  *
* ARE DISCLAIMED. IN NO EVENT SHALL THE AUTHORS OR CONTRIBUTORS BE    *
* LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR *
* CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT   *
* OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR  *
* BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF          *
* LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT           *
* (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE   *
* USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH    *
* DAMAGE.                                                             *
***********************************************************************
"""

import numpy as np

import UnixTimeMappers
from NtpTimestamp import NtpTimestamp

# seconds between 01-01-1900 and 01-01-1970
NTP_DELTA = np.uint64(2208988800)
#maximum value for a 32-bit unsigned integer
UINT32_MAX = np.uint64(2 ** 32)

def check_high_bit_set(ntp_seconds:np.uint32) -> bool:
    """
    Checks if the high bit (most significant bit) of the NTP time is set.

    Args:
        ntp_seconds (int): NTP time in seconds since 1900-01-01 00:00:00

    Returns:
        bool: True if the high bit is set, False otherwise.
    """
    return bool(ntp_seconds & 0x80000000)

def subtract_ntp_seconds(TB:np.uint32, TA:np.uint32) -> np.int64:
    """
    Subtracts two NTP times, handling wrap-around.

    Args:
        TB (int): First NTP time in seconds since 1900-01-01 00:00:00
        TA (int): Second NTP time in seconds since 1900-01-01 00:00:00

    Returns:
        int: The difference between the two NTP times, accounting for wrap-around.
    """
    TB_bit = check_high_bit_set(TB)
    TA_bit = check_high_bit_set(TA)
    diff = np.int64(TB) - np.int64(TA)

    # If the difference is less than 2**31, return it directly
    # This is the mid-era case where the difference is small enough that there is no ambiguity about the era.
    if abs(diff) < 2**31:
        return diff

    if TB_bit and not TA_bit:
        diff -= UINT32_MAX
    elif not TB_bit and TA_bit:
        diff += UINT32_MAX
    return diff

def subtract_ntp_times(TB:NtpTimestamp, TA:NtpTimestamp) -> float:
    """
    Subtracts two NTP times, handling wrap-around.

    Args:
        TB (NtpTimestamp): First NTP time
        TA (NtpTimestamp): Second NTP time

    Returns:
        float: The difference between the two NTP times, accounting for wrap-around.
    """
    seconds_diff = subtract_ntp_seconds(TB.seconds, TA.seconds)
    fraction_diff = np.int64(TB.fraction) - np.int64(TA.fraction)

    return float(seconds_diff) + float(fraction_diff) / float(UINT32_MAX)

def unix_to_ntp_time(unix_time:float) -> NtpTimestamp:
    """
    Converts system time (seconds since Unix epoch) to NTP time.

    Args:
        unix_time (float): System time in seconds since 1970-01-01 00:00:00.0000

    Returns:
        NtpTimestamp: NTP time in seconds since 1900-01-01 00:00:00.0000
    """
    frac, whole = np.modf(unix_time)
    ntp_time = np.uint32((whole + NTP_DELTA) % UINT32_MAX)
    fraction = np.uint32(frac * UINT32_MAX)
    return NtpTimestamp(ntp_time, fraction)

def ntp_to_unix_time(ntp_time:NtpTimestamp, era:int = 0) -> float:
    """
    Converts NTP time to system time (seconds since Unix epoch).
    This function takes into account the era of the NTP time to handle wrap-around
    but requires the era to be provided as an argument.

    NOTE: The era is found by calculating the era of the unix time,
    which is the number of times the NTP time has wrapped around since 1900-01-01 00:00:00.0000.
    However since you get the NTP era from the UNIX time, it is not clear that this conversion is useful,
    since the era is not known when you only have the NTP time.

    Args:
        ntp_time (NtpTimestamp): NTP time in seconds since 1900-01-01 00:00:00.0000
        era (int): The era number to use for the conversion.

    Returns:
        float: System time in seconds since 1970-01-01 00:00:00.0000
    """
    unix_seconds = np.int64(np.int64(ntp_time.seconds) - NTP_DELTA)
    unix_seconds += era * UINT32_MAX
    unix_fraction = ntp_time.fraction / UINT32_MAX
    return float(unix_seconds + unix_fraction)

def get_NTP_era(unix_time:float) -> int:
    """
    Determines the era of a given NTP time.

    Args:
        unix_time (int): System time in seconds since 1970-01-01 00:00:00

    Returns:
        int: Era number (0 for 1900-2036, 1 for 2036-2104, etc.)
    """
    return int((unix_time + NTP_DELTA) // UINT32_MAX)

def calculate_offset_and_delay(T1:NtpTimestamp, T2:NtpTimestamp, T3:NtpTimestamp, T4:NtpTimestamp):
    """
    Calculates the clock offset and round-trip delay based on NTP timestamps.

    Args:
        T1 (NtpTimestamp): Client's timestamp when the request was sent.
        T2 (NtpTimestamp): Server's timestamp when the request was received.
        T3 (NtpTimestamp): Server's timestamp when the response was sent.
        T4 (NtpTimestamp): Client's timestamp when the response was received.

    Returns:
        tuple: A tuple containing the clock offset and round-trip delay.
    """

    T41 = subtract_ntp_times(T4, T1)
    T32 = subtract_ntp_times(T3, T2)
    T21 = subtract_ntp_times(T2, T1)
    T34 = subtract_ntp_times(T3, T4)

    offset = (T21 + T34) / 2.0
    delay = (T41 - T32)

    return offset, delay

def calculate_NTP_offset_and_delay(T1:str, T2:str, T3:str, T4:str):
    """
    Calculates the clock offset and round-trip delay based on NTP timestamps.

    Args:
        T1 (UTC): Client's timestamp when the request was sent.
        T2 (UTC): Server's timestamp when the request was received.
        T3 (UTC): Server's timestamp when the response was sent.
        T4 (UTC): Client's timestamp when the response was received.
    Returns:
        tuple: A tuple containing the clock offset and round-trip delay.
    """
    print(f"{T1 = } {T2 = } {T3 = } {T4 = }")
    T1_time = UnixTimeMappers.isotime_to_unixtime(T1)
    T2_time = UnixTimeMappers.isotime_to_unixtime(T2)
    T3_time = UnixTimeMappers.isotime_to_unixtime(T3)
    T4_time = UnixTimeMappers.isotime_to_unixtime(T4)
    T1_NTP = unix_to_ntp_time(T1_time)
    T2_NTP = unix_to_ntp_time(T2_time)
    T3_NTP = unix_to_ntp_time(T3_time)
    T4_NTP = unix_to_ntp_time(T4_time)

    return calculate_offset_and_delay(T1_NTP, T2_NTP, T3_NTP, T4_NTP)
