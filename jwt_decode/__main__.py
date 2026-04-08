"""Allow `python -m jwt_decode <token>` invocation."""

import sys
from .cli import main

sys.exit(main())
