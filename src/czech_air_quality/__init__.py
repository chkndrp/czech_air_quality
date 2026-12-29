#  Python library for processing AQI data from the CHMI OpenData portal.
#  Copyright (C) 2026 chkndrp

#  This library is free software; you can redistribute it and/or modify it
#  under the terms of the GNU Lesser General Public License as published by
#  the Free Software Foundation; either version 3 of the License, or
#  (at your option) any later version.

#  This library is distributed in the hope that it will be useful,
#  but WITHOUT ANY WARRANTY; without even the implied warranty of
#  MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
#  GNU Lesser General Public License for more details.

"""
Provides a python client for retrieving and processing 
current air quality data from the CHMI OpenData portal.
"""

from .const import __version__
from .exceptions import (
    AirQualityError,
    DataDownloadError,
    StationNotFoundError,
    PollutantNotReportedError,
    CacheError,
    _warn
)

from .api import (
    AirQuality
)

__all__ = [
    "AirQuality",
    "AirQualityError",
    "DataDownloadError",
    "StationNotFoundError",
    "PollutantNotReportedError",
    "CacheError",
    "__version__",
]
