NETLOC = 'https://tacc.utexas.edu/'

# Seconds to wait for the remote server before giving up
TIMEOUT = 10

# Seconds to cache a page whose remote content failed to load
FAILURE_CACHE_TTL = 60

# Whether to keep relative paths as-is (True) or not (False)
USE_RELATIVE_PATHS = False
# To keep relative paths as-is for specific elements via CSS selectors
# USE_RELATIVE_PATHS = [
#     'img.local-asset',                     # Class-based
#     'a[href^="/docs/"]',                   # Attribute starts with
#     '.docs-section img[src*="local"]',     # Combined class and attribute contains
#     '[data-keep-relative]'                 # Custom data attribute
# ]
