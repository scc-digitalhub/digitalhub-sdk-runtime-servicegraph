# SPDX-FileCopyrightText: © 2025 DSLab - Fondazione Bruno Kessler
#
# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

from typing import ClassVar

from digitalhub.plugins import SourceCode


class ServicegraphSourceCode(SourceCode):
    """Source code model for Servicegraph functions."""

    DEFAULT_LANG: ClassVar[str | None] = "yaml"
    LANGS: ClassVar[tuple[str, ...] | None] = ("yaml",)
