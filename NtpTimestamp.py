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


class NtpTimestamp:
    def __init__(self, seconds: np.uint32, fraction: np.uint32):
        """Initialize an NTP timestamp.
        NTP timestamps are represented as a 64-bit value,
        with the first 32 bits representing the integer seconds since 1900-01-01 00:00:00 UTC,
        and the last 32 bits representing the fractional part of the second.
        See RFC5905 Section 6 and Figure 3 for more details.

        Args:
            seconds (np.uint32): Integer seconds portion of the NTP timestamp.
            fraction (np.uint32): Fractional seconds portion of the NTP timestamp.
        """
        self.seconds = seconds
        self.fraction = fraction

    def __repr__(self):
        return f"NtpTimestamp(seconds={self.seconds}, fraction={self.fraction})"

    # def to_bytes(self) -> bytes:
    #     """Convert the NTP timestamp to a 64-bit binary representation."""
    #     return self.seconds.to_bytes(4, 'big') + self.fraction.to_bytes(4, 'big')
    #
    # @classmethod
    # def from_bytes(cls, data: bytes):
    #     """Create an NtpTimestamp from a 64-bit binary representation."""
    #     if len(data) != 8:
    #         raise ValueError("Data must be exactly 8 bytes long.")
    #     seconds = np.uint32(int.from_bytes(data[:4], 'big'))
    #     fraction = np.uint32(int.from_bytes(data[4:], 'big'))
    #     return cls(seconds, fraction)