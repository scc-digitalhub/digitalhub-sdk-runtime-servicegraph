# SPDX-FileCopyrightText: © 2025 DSLab - Fondazione Bruno Kessler
#
# SPDX-License-Identifier: Apache-2.0

from digitalhub_runtime_servicegraph.entities import entity_plugins
from digitalhub_runtime_servicegraph.entities.function.servicegraph.crud import new_function_servicegraph

__all__ = [
    "entity_plugins",
    "new_function_servicegraph",
]
