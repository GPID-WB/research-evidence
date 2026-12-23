"""Created 2026-08-12. The names of the secure filesystem layer that this package uses."""
from __future__ import annotations

from typing import Any

from . import secure_fs as _shared

ExpectedFileState: Any = _shared.ExpectedFileState
SecureMutationError: Any = _shared.SecureMutationError
supports_secure_dir_fd: Any = _shared.supports_secure_dir_fd
secure_read_bytes: Any = _shared.secure_read_bytes
secure_write_bytes: Any = _shared.secure_write_bytes
open_relative_parent: Any = _shared.open_relative_parent
validate_path_components: Any = _shared.validate_path_components
