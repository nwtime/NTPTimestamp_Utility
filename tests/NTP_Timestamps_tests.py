
import numpy as np
import time
from datetime import datetime, timezone

import NtpMappers
from NtpTimestamp import NtpTimestamp

#maximum value for a 32-bit unsigned integer
UINT32_MAX = 2 ** 32

def display_time_info(iso_str: str, str_era = ""):
    """
    Displays the Unix time, corresponding NTP time, and the era.

    Args:
        iso_str (str): ISO format timestamp
    """
    unix_timestamp = datetime.fromisoformat(iso_str).timestamp()

    ntp_time = NtpMappers.unix_to_ntp_time(unix_timestamp)
    era = NtpMappers.get_NTP_era(unix_timestamp)
    print(f"ISO Time {iso_str} Unix Time: {unix_timestamp}, NTP: {ntp_time}, Era: {era}, should be {str_era}")
    secs = NtpMappers.ntp_to_unix_time(ntp_time, era)
    print(f"Converted back to Unix Time: {secs}")

display_time_info("2026-12-06T14:08:00.12Z", "era 0")
display_time_info("2036-01-06T14:08:00Z", "era 0")
display_time_info("2036-12-06T14:08:00Z", "era 1")
display_time_info("2037-12-06T14:08:00Z", "era 1")
display_time_info("2106-01-06T14:08:00Z", "era 1")
display_time_info("2036-02-07T06:28:16Z", "era 1")
display_time_info("2173-02-07T06:28:16Z", "era 2")
display_time_info("2172-03-15T12:56:32Z", "era 2")

rl =2**32 - 1
print(f"rl -1 = {rl:X} {rl:b}")
print(f"rl 0 = {np.uint32(rl):X}")
rl =2**32
print(f"rl = {rl:X} {rl:b}")
# print(f"rl 0 = {np.uint32(rl):X} {rl:b}")
era = NtpMappers.get_NTP_era(rl)
print(f"{era = }")

offset, delay  = NtpMappers.calculate_offset_and_delay(NtpTimestamp(1, 0), NtpTimestamp(1003, 0), NtpTimestamp(1004, 0), NtpTimestamp(5, 0))
print(f"offset = {offset} delay = {delay}")

offset, delay  = NtpMappers.calculate_offset_and_delay(NtpTimestamp(1, 0), NtpTimestamp(3, 0), NtpTimestamp(4, 0), NtpTimestamp(5, 0))
print(f"offset = {offset} delay = {delay}")

offset, delay  = NtpMappers.calculate_offset_and_delay(NtpTimestamp(1001, 0), NtpTimestamp(3, 0), NtpTimestamp(4, 0), NtpTimestamp(1005, 0))
print(f"offset = {offset} delay = {delay}")

offset, delay  = NtpMappers.calculate_offset_and_delay(NtpTimestamp(1, 0), NtpTimestamp(-1003, 0), NtpTimestamp(-1002, 0), NtpTimestamp(5, 0))
print(f"offset = {offset} delay = {delay}")

Tx1 = UINT32_MAX - 5
Tx2 =  10

diff = NtpMappers.subtract_ntp_times(NtpTimestamp(5, 0), NtpTimestamp(7, 0))
print(f"diff = {diff}")

offset, delay = NtpMappers.calculate_NTP_offset_and_delay("2036-02-07T06:28:12Z", "2036-02-07T06:28:17Z", "2036-02-07T06:28:18Z", "2036-02-07T06:28:15Z")
print(f"offset = {offset} delay = {delay}")

offset, delay = NtpMappers.calculate_NTP_offset_and_delay("2036-02-07T06:28:17Z", "2036-02-07T06:28:12Z", "2036-02-07T06:28:13Z", "2036-02-07T06:28:19Z")
print(f"offset = {offset} delay = {delay}")

offset, delay = NtpMappers.calculate_NTP_offset_and_delay("2036-02-07T06:28:11Z", "2036-02-07T06:28:15Z", "2036-02-07T06:28:18Z", "2036-02-07T06:28:15Z")
print(f"offset = {offset} delay = {delay}")

offset, delay = NtpMappers.calculate_NTP_offset_and_delay("2104-02-26T09:42:21Z", "2104-02-26T09:42:26Z", "2104-02-26T09:42:27Z", "2104-02-26T09:42:23Z")
print(f"offset = {offset} delay = {delay}")

offset, delay = NtpMappers.calculate_NTP_offset_and_delay("2104-02-26T09:42:26Z", "2104-02-26T09:42:22Z", "2104-02-26T09:42:23Z", "2104-02-26T09:42:29Z")
print(f"offset = {offset} delay = {delay}")


offset, delay = NtpMappers.calculate_NTP_offset_and_delay("2104-02-26T09:42:21Z", "2104-02-26T09:42:26Z", "2104-02-26T09:42:27Z", "2104-02-26T09:42:29Z")
print(f"offset = {offset} delay = {delay}")

offset, delay = NtpMappers.calculate_NTP_offset_and_delay("2104-02-26T09:42:20Z", "2104-02-26T09:42:22Z", "2104-02-26T09:42:26Z", "2104-02-26T09:42:29Z")
print(f"offset = {offset} delay = {delay}")

offset, delay = NtpMappers.calculate_NTP_offset_and_delay("2104-02-26T09:42:26Z", "2104-02-26T09:42:22Z", "2104-02-26T09:42:23Z", "2104-02-26T09:42:29Z")
print(f"offset = {offset} delay = {delay}")
ux = 3.14
nt = NtpMappers.unix_to_ntp_time(ux)
print(f"{ux = } {nt.seconds = } {nt.fraction = }")
ux2 = NtpMappers.ntp_to_unix_time(nt)
print(f"{ux2 = }")

ntptime = 2**31
print(f"ntptime = {ntptime:X} {ntptime:b}")
uxtime = NtpMappers.ntp_to_unix_time(NtpTimestamp(ntptime, 0))
print(f"uxtime = {uxtime} {datetime.fromtimestamp(uxtime, tz=timezone.utc)}")

ntptime2 = 2**31 + 2**32
print(f"ntptime2 = {ntptime2:X} {ntptime2:b}")
uxtime2 = NtpMappers.ntp_to_unix_time(NtpTimestamp(ntptime2, 0))
print(f"uxtime2 = {uxtime2} {datetime.fromtimestamp(uxtime2, tz=timezone.utc)}")
