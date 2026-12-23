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
from datetime import timezone, datetime


def unixtime_to_isodatetime(unix_time:float) -> str:
    """
    Converts system time (seconds since Unix epoch) to ISO 8601 datetime string.

    Args:
        unix_time (float): System time in seconds since 1970-01-01 00:00:00

    Returns:
        str: ISO 8601 formatted datetime string
    """
    # Convert to timezone-aware UTC datetime, then format as ISO 8601
    iso_str = datetime.fromtimestamp(unix_time, tz=timezone.utc).isoformat()
    return iso_str

def isotime_to_unixtime(isotime:str) -> float:
    """
    Converts ISO 8601 datetime string to system time (seconds since Unix epoch).

    Args:
        isotime (str): ISO 8601 formatted datetime string

    Returns:
        float: System time in seconds since 1970-01-01 00:00:00
    """
    # Parse the ISO 8601 string to a timezone-aware UTC datetime, then convert to Unix timestamp
    dt = datetime.fromisoformat(isotime)
    if dt.tzinfo is None:
        raise ValueError("Input ISO time must be timezone-aware (UTC)")
    unix_time = dt.timestamp()
    return unix_time