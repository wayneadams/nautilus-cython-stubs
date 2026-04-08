#!/usr/bin/env python3
"""
Deterministic stub generator for NautilusTrader Cython modules.

Parses .pxd (interface) and .pyx (implementation) files to produce .pyi type
stubs suitable for IDE autocompletion, static analysis, and type checking.

Usage:
    python scripts/generate_stubs.py [--output-dir stubs/] [--module nautilus_trader/model/identifiers]
    python scripts/generate_stubs.py                         # generate all stubs
"""

from __future__ import annotations

import argparse
import re
from dataclasses import dataclass, field
from pathlib import Path

# ---------------------------------------------------------------------------
# Type mapping: Cython -> Python
# ---------------------------------------------------------------------------

CYTHON_TYPE_MAP: dict[str, str] = {
    # Integer types
    "bint": "bool",
    "int": "int",
    "int32_t": "int",
    "int64_t": "int",
    "int128_t": "int",
    "uint8_t": "int",
    "uint16_t": "int",
    "uint32_t": "int",
    "uint64_t": "int",
    "uint128_t": "int",
    "uintptr_t": "int",
    "PriceRaw": "int",
    "QuantityRaw": "int",
    "MoneyRaw": "int",
    # Float
    "double": "float",
    "float": "float",
    # String
    "str": "str",
    "char*": "str",
    "const char*": "str",
    # Void
    "void": "None",
    # Python builtins
    "object": "Any",
    "list": "list",
    "dict": "dict",
    "set": "set",
    "tuple": "tuple",
    "type": "type",
    "bytes": "bytes",
    "bool": "bool",
    # datetime (from cpython.datetime cimport)
    "datetime": "datetime",
    "timedelta": "timedelta",
    "tzinfo": "tzinfo",
}

# cimport paths that should be skipped (C-level only, types mapped above)
SKIP_CIMPORT_MODULES = {
    "libc.stdint",
    "libc.string",
    "libc.math",
    "cpython.object",
    "cpython.mem",
    "cpython.pycapsule",
    "cpython.exc",
    "cpython.ref",
    "cpython.datetime",  # handled via CYTHON_TYPE_MAP → datetime imports
}

# Types ending with _t are Rust FFI struct wrappers — internal only
_T_SUFFIX_RE = re.compile(r"^[A-Z]\w+_t$")

# Types from core.rust modules that are Cython-level enum wrappers
# (they re-export to Python-accessible locations)
RUST_ENUM_REEXPORTS: dict[str, str] = {
    "ComponentState": "nautilus_trader.common.component",
    "ComponentTrigger": "nautilus_trader.common.component",
    "LogColor": "nautilus_trader.common.component",
    "LogLevel": "nautilus_trader.common.component",
    "TradingState": "nautilus_trader.model.enums",
    "OrderSide": "nautilus_trader.model.enums",
    "OrderType": "nautilus_trader.model.enums",
    "OrderStatus": "nautilus_trader.model.enums",
    "TimeInForce": "nautilus_trader.model.enums",
    "BookAction": "nautilus_trader.model.enums",
    "BookType": "nautilus_trader.model.enums",
    "AggressorSide": "nautilus_trader.model.enums",
    "PriceType": "nautilus_trader.model.enums",
    "AggregationSource": "nautilus_trader.model.enums",
    "InstrumentCloseType": "nautilus_trader.model.enums",
    "AccountType": "nautilus_trader.model.enums",
    "AssetClass": "nautilus_trader.model.enums",
    "InstrumentClass": "nautilus_trader.model.enums",
    "ContingencyType": "nautilus_trader.model.enums",
    "CurrencyType": "nautilus_trader.model.enums",
    "LiquiditySide": "nautilus_trader.model.enums",
    "PositionSide": "nautilus_trader.model.enums",
    "TrailingOffsetType": "nautilus_trader.model.enums",
    "TriggerType": "nautilus_trader.model.enums",
    "MarketStatus": "nautilus_trader.model.enums",
    "MarketStatusAction": "nautilus_trader.model.enums",
    "HaltReason": "nautilus_trader.model.enums",
    "RecordFlag": "nautilus_trader.model.enums",
    "OmsType": "nautilus_trader.model.enums",
    "BarAggregation": "nautilus_trader.model.data",
    "BarIntervalType": "nautilus_trader.model.data",
}


# Binary and unary dunder methods (for signature normalization)
_BINARY_DUNDERS = {
    "__add__", "__radd__", "__sub__", "__rsub__",
    "__mul__", "__rmul__", "__truediv__", "__rtruediv__",
    "__floordiv__", "__rfloordiv__", "__mod__", "__rmod__",
    "__pow__", "__rpow__", "__and__", "__or__", "__xor__",
    "__lshift__", "__rshift__", "__matmul__", "__rmatmul__",
}
_UNARY_DUNDERS = {
    "__neg__", "__pos__", "__abs__", "__invert__",
    "__float__", "__int__", "__bool__", "__str__", "__repr__",
    "__hash__", "__len__", "__iter__",
}


# ---------------------------------------------------------------------------
# Data classes representing parsed Cython structures
# ---------------------------------------------------------------------------


@dataclass
class ParamInfo:
    name: str
    type: str  # raw Cython type string
    default: str | None = None  # None = no default, "*" = unspecified default


@dataclass
class MethodInfo:
    name: str
    params: list[ParamInfo] = field(default_factory=list)
    return_type: str = ""
    is_static: bool = False
    is_property: bool = False
    is_cpdef: bool = False
    is_cdef: bool = False
    is_def: bool = False
    docstring: str = ""


@dataclass
class AttributeInfo:
    name: str
    type: str
    is_readonly: bool = False
    docstring: str = ""


@dataclass
class EnumValueInfo:
    name: str
    value: str  # the integer literal


@dataclass
class EnumInfo:
    name: str
    members: list[EnumValueInfo] = field(default_factory=list)


@dataclass
class ClassInfo:
    name: str
    bases: list[str] = field(default_factory=list)
    attributes: list[AttributeInfo] = field(default_factory=list)
    methods: list[MethodInfo] = field(default_factory=list)
    docstring: str = ""


@dataclass
class FunctionInfo:
    name: str
    params: list[ParamInfo] = field(default_factory=list)
    return_type: str = ""
    is_cpdef: bool = False
    docstring: str = ""


@dataclass
class ModuleInfo:
    """Everything extracted from a .pxd/.pyx pair for one module."""
    module_path: str  # e.g. "nautilus_trader.model.identifiers"
    classes: dict[str, ClassInfo] = field(default_factory=dict)
    functions: list[FunctionInfo] = field(default_factory=list)
    enums: list[EnumInfo] = field(default_factory=list)
    constants: list[AttributeInfo] = field(default_factory=list)
    cimports: list[tuple[str, list[str]]] = field(default_factory=list)
    python_imports: list[str] = field(default_factory=list)  # raw import lines


# ---------------------------------------------------------------------------
# Regex patterns for parsing .pxd files
# ---------------------------------------------------------------------------

# Class declaration
RE_CLASS = re.compile(
    r"^cdef\s+class\s+(\w+)"
    r"(?:\(([^)]+)\))?"  # optional base classes
    r"\s*:",
)

# Attribute: cdef [readonly] Type name
RE_ATTR = re.compile(
    r"^\s+cdef\s+(readonly\s+)?"
    r"(.+?)\s+"  # type (greedy but stops at last whitespace before name)
    r"(\w+)\s*$",
)

# cpdef method inside class: cpdef ReturnType name(self, ...)
RE_CPDEF_METHOD = re.compile(
    r"^\s+cpdef\s+"
    r"(.+?)\s+"  # return type
    r"(\w+)"  # method name
    r"\s*\(",  # opening paren
)

# cdef method inside class: cdef ReturnType name(self, ...)
RE_CDEF_METHOD = re.compile(
    r"^\s+cdef\s+"
    r"(.+?)\s+"  # return type
    r"(\w+)"  # method name
    r"\s*\(",  # opening paren
)

# @staticmethod decorator
RE_STATICMETHOD = re.compile(r"^\s+@staticmethod\s*$")

# Module-level cpdef function: cpdef ReturnType name(...)
RE_CPDEF_FUNC = re.compile(
    r"^cpdef\s+"
    r"(.*?)\s*"  # return type (may be empty for untyped)
    r"(\w+)"  # function name
    r"\s*\(",  # opening paren
)

# cpdef enum
RE_CPDEF_ENUM = re.compile(r"^cpdef\s+enum\s+(\w+)\s*:")

# Enum member: NAME = value  or NAME
RE_ENUM_MEMBER = re.compile(r"^\s+(\w+)\s*(?:=\s*(\d+))?\s*$")

# cimport line
RE_CIMPORT = re.compile(
    r"^from\s+([\w.]+)\s+cimport\s+(.+)$",
)

# Python import line
RE_IMPORT = re.compile(r"^(?:from\s+\S+\s+)?import\s+.+$")

# Module-level cdef (variable/constant)
RE_MODULE_CDEF_VAR = re.compile(
    r"^cdef\s+(readonly\s+)?"
    r"(.+?)\s+"
    r"(\w+)\s*$",
)

# cdef inline function (skip)
RE_CDEF_INLINE = re.compile(r"^cdef\s+inline\s+")

# cdef extern from
RE_EXTERN = re.compile(r"^cdef\s+extern\s+from\s+")


# ---------------------------------------------------------------------------
# Regex patterns for parsing .pyx files
# ---------------------------------------------------------------------------

# def __init__ or def __dunder__
RE_PYX_DEF = re.compile(
    r"^\s+def\s+(\w+)\s*\(",
)

# cpdef method in .pyx (for docstring capture)
RE_PYX_CPDEF = re.compile(
    r"^\s+cpdef\s+.+?\s+(\w+)\s*\(",
)

# @property
RE_PROPERTY = re.compile(r"^\s+@property\s*$")

# Return type annotation: -> Type:
RE_RETURN_ANNOTATION = re.compile(r"->\s*(.+?)\s*:")

# Module-level constant assignment: NAME = value
RE_PYX_CONSTANT = re.compile(r"^([A-Z][A-Z_0-9]+)\s*=\s*(.+)$")


# ---------------------------------------------------------------------------
# Parser: .pxd files
# ---------------------------------------------------------------------------


def _collect_full_signature(lines: list[str], start_idx: int) -> tuple[str, int]:
    """Collect a potentially multi-line function/method signature.

    Returns the joined signature string and the index of the last line consumed.
    """
    sig = lines[start_idx].rstrip()
    idx = start_idx
    # Count parens to handle multi-line signatures
    depth = sig.count("(") - sig.count(")")
    while depth > 0 and idx + 1 < len(lines):
        idx += 1
        new_line = lines[idx].strip()
        sig += " " + new_line
        depth += new_line.count("(") - new_line.count(")")
    # Normalise whitespace
    sig = re.sub(r"\s+", " ", sig)
    return sig, idx


def _parse_params(param_str: str) -> list[ParamInfo]:
    """Parse a comma-separated Cython parameter list."""
    params: list[ParamInfo] = []
    if not param_str or not param_str.strip():
        return params

    # Split on commas, but respect nested brackets
    parts: list[str] = []
    depth = 0
    current: list[str] = []
    for ch in param_str:
        if ch in "([":
            depth += 1
            current.append(ch)
        elif ch in ")]":
            depth -= 1
            current.append(ch)
        elif ch == "," and depth == 0:
            parts.append("".join(current).strip())
            current = []
        else:
            current.append(ch)
    if current:
        parts.append("".join(current).strip())

    for part in parts:
        part = part.strip()
        if not part:
            continue

        # Skip 'self'
        if part == "self":
            continue

        default = None
        if "=" in part:
            part, default_val = part.rsplit("=", 1)
            default_val = default_val.strip()
            default = default_val if default_val != "*" else "*"
            part = part.strip()

        # Handle annotation-style params: name: Type
        if ":" in part and not part.startswith("("):
            name, ptype = part.split(":", 1)
            params.append(ParamInfo(
                name=name.strip(),
                type=ptype.strip(),
                default=default,
            ))
            continue

        # Handle Cython-style: Type name  or just  name
        tokens = part.split()
        if len(tokens) >= 2:
            ptype = " ".join(tokens[:-1])
            name = tokens[-1]
        else:
            name = tokens[0]
            ptype = ""

        # Handle "not None" qualifier on name or type
        if " not None" in name:
            name = name.replace(" not None", "").strip()
        if " not None" in ptype:
            ptype = ptype.replace(" not None", "").strip()
        if name == "None":
            # e.g. "str value not None" split as type="str value not" name="None"
            # re-parse
            tokens2 = part.replace(" not None", "").split()
            if len(tokens2) >= 2:
                ptype = " ".join(tokens2[:-1])
                name = tokens2[-1]

        params.append(ParamInfo(name=name, type=ptype, default=default))

    return params


def parse_pxd(filepath: Path) -> ModuleInfo:
    """Parse a .pxd file and extract the public API."""
    text = filepath.read_text(encoding="utf-8")
    lines = text.splitlines()

    module_path = str(filepath.with_suffix("")).replace("\\", "/").replace("/", ".")
    # Strip leading path if it starts with the package name
    if "nautilus_trader." in module_path:
        idx = module_path.index("nautilus_trader.")
        module_path = module_path[idx:]

    info = ModuleInfo(module_path=module_path)

    current_class: ClassInfo | None = None
    current_enum: EnumInfo | None = None
    in_extern_block = False
    extern_indent = 0
    pending_staticmethod = False
    i = 0

    while i < len(lines):
        line = lines[i]
        stripped = line.rstrip()

        # Track indentation
        indent = len(line) - len(line.lstrip()) if line.strip() else 0

        # Skip empty lines and comments
        if not stripped or stripped.lstrip().startswith("#"):
            # Check for enum member comments
            if current_enum and stripped.lstrip().startswith("#"):
                pass  # comments before enum members
            i += 1
            continue

        # Skip cdef inline functions
        if RE_CDEF_INLINE.match(stripped):
            # Skip until next unindented line
            i += 1
            while i < len(lines) and (not lines[i].strip() or lines[i][0] in " \t"):
                i += 1
            continue

        # Handle cdef extern from blocks
        if RE_EXTERN.match(stripped):
            in_extern_block = True
            extern_indent = indent
            i += 1
            continue

        # cimport
        m = RE_CIMPORT.match(stripped)
        if m:
            module, names_str = m.group(1), m.group(2)
            names = [n.strip() for n in names_str.split(",")]
            info.cimports.append((module, names))
            i += 1
            continue

        # Python import
        if RE_IMPORT.match(stripped) and "cimport" not in stripped:
            info.python_imports.append(stripped)
            i += 1
            continue

        # cpdef enum
        m = RE_CPDEF_ENUM.match(stripped)
        if m:
            current_class = None
            current_enum = EnumInfo(name=m.group(1))
            info.enums.append(current_enum)
            i += 1
            continue

        # Enum member (inside an enum)
        if current_enum is not None and indent > 0:
            m = RE_ENUM_MEMBER.match(stripped)
            if m:
                current_enum.members.append(EnumValueInfo(
                    name=m.group(1),
                    value=m.group(2) or "",
                ))
                i += 1
                continue
            else:
                # No longer inside enum
                current_enum = None

        # Class declaration
        m = RE_CLASS.match(stripped)
        if m:
            current_enum = None
            name = m.group(1)
            bases = [b.strip() for b in m.group(2).split(",")] if m.group(2) else []
            current_class = ClassInfo(name=name, bases=bases)
            info.classes[name] = current_class
            i += 1
            continue

        # Inside a class
        if current_class is not None and indent > 0:
            # @staticmethod
            if RE_STATICMETHOD.match(stripped):
                pending_staticmethod = True
                i += 1
                continue

            # cpdef method
            full_sig, end_idx = _collect_full_signature(lines, i)
            m_cpdef = RE_CPDEF_METHOD.match(full_sig.strip() if indent > 0 else "")
            if not m_cpdef:
                m_cpdef = re.match(
                    r"\s+cpdef\s+(.+?)\s+(\w+)\s*\(", full_sig,
                )
            if m_cpdef:
                ret_type = m_cpdef.group(1)
                method_name = m_cpdef.group(2)
                # Extract params from parentheses
                paren_start = full_sig.index("(")
                paren_end = full_sig.rindex(")")
                param_str = full_sig[paren_start + 1:paren_end]
                params = _parse_params(param_str)

                method = MethodInfo(
                    name=method_name,
                    params=params,
                    return_type=ret_type,
                    is_cpdef=True,
                    is_static=pending_staticmethod,
                )
                current_class.methods.append(method)
                pending_staticmethod = False
                i = end_idx + 1

                # Collect docstring
                if i < len(lines) and '"""' in lines[i]:
                    doc, i = _collect_docstring(lines, i)
                    method.docstring = doc
                continue

            # cdef method
            m_cdef = RE_CDEF_METHOD.match(full_sig.strip() if indent > 0 else "")
            if not m_cdef:
                m_cdef = re.match(
                    r"\s+cdef\s+(.+?)\s+(\w+)\s*\(", full_sig,
                )
            if m_cdef:
                ret_type = m_cdef.group(1)
                method_name = m_cdef.group(2)
                paren_start = full_sig.index("(")
                paren_end = full_sig.rindex(")")
                param_str = full_sig[paren_start + 1:paren_end]
                params = _parse_params(param_str)

                method = MethodInfo(
                    name=method_name,
                    params=params,
                    return_type=ret_type,
                    is_cdef=True,
                    is_static=pending_staticmethod,
                )
                current_class.methods.append(method)
                pending_staticmethod = False
                i = end_idx + 1
                continue

            # Attribute: cdef [readonly] Type name
            m_attr = RE_ATTR.match(stripped)
            if m_attr:
                is_readonly = m_attr.group(1) is not None
                attr_type = m_attr.group(2).strip()
                attr_name = m_attr.group(3).strip()
                attr = AttributeInfo(
                    name=attr_name,
                    type=attr_type,
                    is_readonly=is_readonly,
                )
                i += 1
                # Check for inline docstring on next line
                if i < len(lines):
                    next_line = lines[i].strip()
                    if next_line.startswith('"""'):
                        doc, i = _collect_docstring(lines, i)
                        attr.docstring = doc
                current_class.attributes.append(attr)
                pending_staticmethod = False
                continue

            pending_staticmethod = False
            i += 1
            continue

        # Not inside a class — check for module-level constructs
        if indent == 0 or (in_extern_block and indent > extern_indent):
            current_class = None

            # Module-level cpdef function
            m = RE_CPDEF_FUNC.match(stripped)
            if m:
                full_sig, end_idx = _collect_full_signature(lines, i)
                m2 = re.match(r"cpdef\s+(.*?)\s*(\w+)\s*\(", full_sig)
                if m2:
                    ret_type = m2.group(1).strip()
                    func_name = m2.group(2)
                    paren_start = full_sig.index("(")
                    paren_end = full_sig.rindex(")")
                    param_str = full_sig[paren_start + 1:paren_end]
                    params = _parse_params(param_str)
                    func = FunctionInfo(
                        name=func_name,
                        params=params,
                        return_type=ret_type,
                        is_cpdef=True,
                    )
                    info.functions.append(func)
                    i = end_idx + 1
                    continue

            # Module-level cdef variable
            m = RE_MODULE_CDEF_VAR.match(stripped)
            if m and "(" not in stripped:
                is_readonly = m.group(1) is not None
                var_type = m.group(2).strip()
                var_name = m.group(3).strip()
                # Skip forward class declarations (cdef class Foo)
                if var_type == "class":
                    i += 1
                    continue
                # Only include if it looks like a public constant (no underscore prefix)
                if not var_name.startswith("_"):
                    info.constants.append(AttributeInfo(
                        name=var_name,
                        type=var_type,
                        is_readonly=is_readonly,
                    ))
                i += 1
                continue

        i += 1

    return info


def _collect_docstring(lines: list[str], start: int) -> tuple[str, int]:
    """Collect a triple-quoted docstring starting at line index `start`."""
    first = lines[start].strip()
    if first.startswith('"""') and first.endswith('"""') and len(first) > 6:
        return first[3:-3], start + 1
    if first.startswith('"""'):
        doc_lines = [first[3:]]
        i = start + 1
        while i < len(lines):
            ln = lines[i].strip()
            if ln.endswith('"""'):
                doc_lines.append(ln[:-3])
                return "\n".join(doc_lines).strip(), i + 1
            doc_lines.append(ln)
            i += 1
        return "\n".join(doc_lines).strip(), i
    return "", start + 1


# ---------------------------------------------------------------------------
# Parser: .pyx files (supplement info from .pxd)
# ---------------------------------------------------------------------------


def _collect_pyx_imports(lines: list[str], module_info: ModuleInfo) -> None:
    """Collect Python imports and cimports from .pyx file lines."""
    existing_cimport_names: set[str] = set()
    for _, names in module_info.cimports:
        for n in names:
            existing_cimport_names.add(n.strip())

    existing_py_imports: set[str] = set(module_info.python_imports)

    for line in lines:
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            continue

        # cimport from .pyx (adds to cimports if not already there)
        m = RE_CIMPORT.match(stripped)
        if m:
            module, names_str = m.group(1), m.group(2)
            names = [n.strip() for n in names_str.split(",")]
            new_names = [n for n in names if n not in existing_cimport_names]
            if new_names:
                module_info.cimports.append((module, new_names))
                for n in new_names:
                    existing_cimport_names.add(n)
            continue

        # Python import from .pyx
        if stripped.startswith("from ") and "cimport" not in stripped and "import" in stripped:
            if stripped not in existing_py_imports:
                module_info.python_imports.append(stripped)
                existing_py_imports.add(stripped)
            continue

        # Plain import (e.g. "import pandas as pd")
        if stripped.startswith("import ") and "cimport" not in stripped:
            if stripped not in existing_py_imports:
                module_info.python_imports.append(stripped)
                existing_py_imports.add(stripped)
            continue


def parse_pyx(filepath: Path, module_info: ModuleInfo) -> None:
    """Parse a .pyx file to supplement the .pxd info with __init__, dunders,
    @property definitions, docstrings, module-level constants, and imports."""
    if not filepath.exists():
        return

    text = filepath.read_text(encoding="utf-8")
    lines = text.splitlines()

    # Collect Python imports and cimports from .pyx
    _collect_pyx_imports(lines, module_info)

    current_class_name: str | None = None
    pending_property = False
    pending_staticmethod = False
    i = 0

    while i < len(lines):
        line = lines[i]
        stripped = line.rstrip()
        indent = len(line) - len(line.lstrip()) if line.strip() else 999

        # Track class scope
        m_class = re.match(r"^(?:@\S+.*\n)*(?:cdef\s+)?class\s+(\w+)", stripped)
        if m_class and indent == 0:
            current_class_name = m_class.group(1)
            current_class_indent = 0
            i += 1
            # Collect class docstring
            if current_class_name in module_info.classes:
                if i < len(lines) and '"""' in lines[i]:
                    doc, i = _collect_pyx_docstring(lines, i)
                    module_info.classes[current_class_name].docstring = doc
            continue

        # Detect leaving class scope
        if current_class_name and indent == 0 and stripped and not stripped.startswith("#") and not stripped.startswith("@"):
            if not stripped.startswith("cdef class") and not stripped.startswith("class"):
                current_class_name = None

        # @property
        if RE_PROPERTY.match(stripped):
            pending_property = True
            i += 1
            continue

        # @staticmethod
        if RE_STATICMETHOD.match(stripped):
            pending_staticmethod = True
            i += 1
            continue

        # def method inside class
        if current_class_name and indent > 0:
            m_def = RE_PYX_DEF.match(stripped)
            if m_def:
                method_name = m_def.group(1)
                cls_info = module_info.classes.get(current_class_name)
                if cls_info is None:
                    pending_property = False
                    pending_staticmethod = False
                    i += 1
                    continue

                # Collect full signature
                full_sig, end_idx = _collect_full_signature(lines, i)

                # Extract return type from annotation
                ret_type = ""
                m_ret = RE_RETURN_ANNOTATION.search(full_sig)
                if m_ret:
                    ret_type = m_ret.group(1).strip()

                # Extract params
                paren_start = full_sig.index("(")
                paren_end = full_sig.rindex(")")
                param_str = full_sig[paren_start + 1:paren_end]
                params = _parse_params(param_str)

                # Collect docstring
                docstring = ""
                doc_start = end_idx + 1
                if doc_start < len(lines) and '"""' in lines[doc_start]:
                    docstring, _ = _collect_pyx_docstring(lines, doc_start)

                is_property = pending_property
                is_static = pending_staticmethod

                # Check if method already exists (from .pxd cpdef)
                existing = None
                for m in cls_info.methods:
                    if m.name == method_name:
                        existing = m
                        break

                if existing:
                    # Supplement with docstring if missing
                    if not existing.docstring and docstring:
                        existing.docstring = docstring
                    # Mark as property if applicable
                    if is_property:
                        existing.is_property = True
                    if is_static:
                        existing.is_static = True
                else:
                    # New method (dunder, property, static def, etc.)
                    method = MethodInfo(
                        name=method_name,
                        params=params,
                        return_type=ret_type,
                        is_def=True,
                        is_property=is_property,
                        is_static=is_static,
                    )
                    method.docstring = docstring
                    cls_info.methods.append(method)

                pending_property = False
                pending_staticmethod = False
                i = end_idx + 1
                continue

            # cpdef method inside class (for docstring capture only)
            m_cpdef = RE_PYX_CPDEF.match(stripped)
            if m_cpdef:
                method_name = m_cpdef.group(1)
                cls_info = module_info.classes.get(current_class_name)
                if cls_info is not None:
                    full_sig, end_idx = _collect_full_signature(lines, i)
                    # Collect docstring
                    doc_start = end_idx + 1
                    docstring = ""
                    if doc_start < len(lines) and '"""' in lines[doc_start]:
                        docstring, _ = _collect_pyx_docstring(lines, doc_start)
                    if docstring:
                        for m in cls_info.methods:
                            if m.name == method_name and not m.docstring:
                                m.docstring = docstring
                                break
                    i = end_idx + 1
                    pending_property = False
                    pending_staticmethod = False
                    continue

        # Module-level constant assignment
        if indent == 0:
            m_const = RE_PYX_CONSTANT.match(stripped)
            if m_const:
                name = m_const.group(1)
                # Don't duplicate
                if not any(c.name == name for c in module_info.constants):
                    module_info.constants.append(AttributeInfo(
                        name=name,
                        type="",  # inferred
                        is_readonly=True,
                    ))

        pending_property = False
        i += 1


def _collect_pyx_docstring(lines: list[str], start: int) -> tuple[str, int]:
    """Collect a potentially multi-line docstring from a .pyx file."""
    stripped = lines[start].strip()
    if not stripped.startswith('"""'):
        return "", start

    # Single-line docstring
    if stripped.endswith('"""') and len(stripped) > 6:
        return stripped[3:-3].strip(), start + 1

    # Multi-line
    doc_lines: list[str] = [stripped[3:]]
    i = start + 1
    while i < len(lines):
        ln = lines[i]
        sln = ln.strip()
        if sln.endswith('"""'):
            doc_lines.append(sln[:-3])
            return "\n".join(doc_lines).strip(), i + 1
        doc_lines.append(sln)
        i += 1
    return "\n".join(doc_lines).strip(), i


# ---------------------------------------------------------------------------
# Type mapper
# ---------------------------------------------------------------------------


def map_type(cython_type: str) -> str:
    """Convert a Cython type annotation to a Python type annotation."""
    if not cython_type:
        return ""

    cython_type = cython_type.strip()

    # Direct mapping
    if cython_type in CYTHON_TYPE_MAP:
        return CYTHON_TYPE_MAP[cython_type]

    # Strip _t suffix for Rust FFI struct types (e.g. Price_t -> not exposed)
    if _T_SUFFIX_RE.match(cython_type):
        return ""  # internal type, skip

    # Handle generic types: list[X], dict[K, V], set[X], tuple[X, Y]
    m = re.match(r"(\w+)\[(.+)\]$", cython_type)
    if m:
        container = m.group(1)
        inner = m.group(2)
        mapped_container = CYTHON_TYPE_MAP.get(container, container)
        # Map inner types recursively
        inner_parts = _split_generic_args(inner)
        mapped_inner = ", ".join(map_type(p.strip()) for p in inner_parts)
        return f"{mapped_container}[{mapped_inner}]"

    # Handle union types with |
    if " | " in cython_type:
        parts = cython_type.split(" | ")
        return " | ".join(map_type(p.strip()) for p in parts)

    # Handle Callable types
    if cython_type.startswith("Callable"):
        return cython_type  # already Python-compatible

    # Handle "or None" pattern from docstrings
    if cython_type.endswith("or None"):
        base = cython_type.replace("or None", "").strip().strip("`")
        return f"{map_type(base)} | None"

    # If it's a known class name (starts with uppercase), keep as-is
    if cython_type[0].isupper():
        return cython_type

    return cython_type


def _split_generic_args(s: str) -> list[str]:
    """Split generic arguments respecting nested brackets."""
    parts: list[str] = []
    depth = 0
    current: list[str] = []
    for ch in s:
        if ch in "([":
            depth += 1
            current.append(ch)
        elif ch in ")]":
            depth -= 1
            current.append(ch)
        elif ch == "," and depth == 0:
            parts.append("".join(current))
            current = []
        else:
            current.append(ch)
    if current:
        parts.append("".join(current))
    return parts


# ---------------------------------------------------------------------------
# Import resolver
# ---------------------------------------------------------------------------


def _collect_all_type_strings(module_info: ModuleInfo) -> set[str]:
    """Collect all raw type strings and identifiers used in the module.

    This includes everything that might need an import: class names, module
    prefixes (like 'pd', 'decimal', 'nautilus_pyo3'), etc.
    """
    strings: set[str] = set()

    def _scan(t: str) -> None:
        if not t:
            return
        strings.add(t)
        # Extract individual words (type names, module prefixes)
        for word in re.findall(r"[A-Za-z_]\w*", t):
            strings.add(word)

    for cls in module_info.classes.values():
        for base in cls.bases:
            _scan(base)
        for attr in cls.attributes:
            _scan(attr.type)
        for method in cls.methods:
            _scan(method.return_type)
            for p in method.params:
                _scan(p.type)

    for func in module_info.functions:
        _scan(func.return_type)
        for p in func.params:
            _scan(p.type)

    return strings


def _module_uses_any(module_info: ModuleInfo) -> bool:
    """Check if the module needs `Any` from typing."""
    for cls in module_info.classes.values():
        for attr in cls.attributes:
            if attr.type == "object" or not attr.type:
                return True
        for method in cls.methods:
            for p in method.params:
                if p.type in ("object", "", "Any"):
                    return True
    for func in module_info.functions:
        for p in func.params:
            if p.type in ("object", "", "Any"):
                return True
    return False


def resolve_imports(module_info: ModuleInfo) -> list[str]:
    """Generate Python import statements from cimport declarations and type usage."""
    import_lines: list[str] = []
    imported_names: set[str] = set()

    # Add __future__ annotations for forward references
    import_lines.append("from __future__ import annotations")
    import_lines.append("")

    # Collect all type strings and identifiers used in the module
    all_type_strings = _collect_all_type_strings(module_info)

    # Process Python imports from .pxd and .pyx
    # Only include imports that provide types/names actually used in the stub
    for imp in module_info.python_imports:
        # "import X as Y" — include if alias Y is used
        m_alias = re.match(r"import\s+(\S+)\s+as\s+(\w+)", imp)
        if m_alias:
            alias = m_alias.group(2)
            if alias in all_type_strings or any(alias + "." in s for s in all_type_strings):
                import_lines.append(imp)
                imported_names.add(alias)
            continue

        # "from X import Y, Z" — include names used
        m_from = re.match(r"from\s+(\S+)\s+import\s+(.+)", imp)
        if m_from:
            module_name = m_from.group(1)
            names_str = m_from.group(2)
            names = [n.strip() for n in names_str.split(",")]
            needed = [n for n in names if n in all_type_strings and n not in imported_names]
            if needed:
                import_lines.append(f"from {module_name} import {', '.join(needed)}")
                for n in needed:
                    imported_names.add(n)
            continue

        # "import X" — include if X is used
        m_plain = re.match(r"import\s+(\S+)", imp)
        if m_plain:
            mod = m_plain.group(1)
            if mod in all_type_strings or any(mod + "." in s for s in all_type_strings):
                import_lines.append(imp)
                imported_names.add(mod)

    # Check if decimal is used in type annotations
    if "decimal" in all_type_strings and "decimal" not in imported_names:
        import_lines.append("import decimal")
        imported_names.add("decimal")

    # Check if we need typing imports
    needs_any = "Any" in all_type_strings or _module_uses_any(module_info)
    needs_callable = "Callable" in all_type_strings

    typing_imports: list[str] = []
    if needs_any:
        typing_imports.append("Any")
    if needs_callable:
        typing_imports.append("Callable")
    if "Generator" in all_type_strings and "Generator" not in imported_names:
        typing_imports.append("Generator")
    if typing_imports:
        import_lines.append(f"from typing import {', '.join(sorted(set(typing_imports)))}")

    # Check for enum usage
    if module_info.enums:
        import_lines.append("from enum import IntEnum")

    # Check for datetime usage
    needs_datetime = "datetime" in all_type_strings and "datetime" not in imported_names
    needs_timedelta = "timedelta" in all_type_strings and "timedelta" not in imported_names
    needs_tzinfo = "tzinfo" in all_type_strings and "tzinfo" not in imported_names
    if needs_datetime or needs_timedelta or needs_tzinfo:
        dt_imports = []
        if needs_datetime:
            dt_imports.append("datetime")
        if needs_timedelta:
            dt_imports.append("timedelta")
        if needs_tzinfo:
            dt_imports.append("tzinfo")
        import_lines.append(f"from datetime import {', '.join(dt_imports)}")

    import_lines.append("")

    # Process cimport statements → Python imports
    for module, names in module_info.cimports:
        # Skip C-level imports
        if module in SKIP_CIMPORT_MODULES:
            continue
        if module.startswith("cpython."):
            continue

        for name in names:
            name = name.strip()
            if name in imported_names:
                continue

            # Skip _t struct types
            if _T_SUFFIX_RE.match(name):
                continue

            # Skip raw integer type aliases
            if name in CYTHON_TYPE_MAP:
                continue

            # Check if this type is actually used
            if name not in all_type_strings:
                continue

            # Resolve import path (reset per name to avoid cross-contamination)
            py_module = module

            # Check for known re-export locations
            if name in RUST_ENUM_REEXPORTS:
                py_module = RUST_ENUM_REEXPORTS[name]

            # Skip rust.* module imports — these are Cython-level FFI
            if ".rust." in py_module:
                if name not in RUST_ENUM_REEXPORTS:
                    continue
                py_module = RUST_ENUM_REEXPORTS[name]

            import_lines.append(f"from {py_module} import {name}")
            imported_names.add(name)

    return import_lines


# ---------------------------------------------------------------------------
# Stub generator
# ---------------------------------------------------------------------------


def generate_stub(module_info: ModuleInfo, include_docstrings: bool = True) -> str:
    """Generate a .pyi stub file from parsed module info."""
    lines: list[str] = []

    # Header
    lines.append("# " + "-" * 97)
    lines.append(f"#  Auto-generated stub for {module_info.module_path}")
    lines.append("#  Do not edit manually — regenerate with: python scripts/generate_stubs.py")
    lines.append("# " + "-" * 97)
    lines.append("")

    # Imports
    import_lines = resolve_imports(module_info)
    lines.extend(import_lines)
    if import_lines and import_lines[-1] != "":
        lines.append("")

    # Module-level constants
    for const in module_info.constants:
        mapped = map_type(const.type)
        if mapped:
            lines.append(f"{const.name}: {mapped}")
        else:
            lines.append(f"{const.name}: ...")
    if module_info.constants:
        lines.append("")

    # Enums
    for enum in module_info.enums:
        lines.append(f"class {enum.name}(IntEnum):")
        if enum.members:
            for member in enum.members:
                if member.value:
                    lines.append(f"    {member.name} = {member.value}")
                else:
                    lines.append(f"    {member.name}: int")
        else:
            lines.append("    ...")
        lines.append("")

    # Module-level functions (all are cpdef, cdef functions are never added)
    for func in module_info.functions:
        sig = _format_function_signature(func.name, func.params, func.return_type)
        doc = func.docstring if include_docstrings else ""
        _emit_method(lines, sig, doc, indent="")
    if module_info.functions:
        lines.append("")

    # Classes
    for cls in module_info.classes.values():
        _generate_class(cls, module_info, lines, include_docstrings)
        lines.append("")

    return "\n".join(lines).rstrip() + "\n"


def _format_function_signature(
    name: str,
    params: list[ParamInfo],
    return_type: str,
    include_self: bool = False,
) -> str:
    """Format a function/method signature for a .pyi file."""
    parts: list[str] = []
    if include_self:
        parts.append("self")

    for p in params:
        mapped = map_type(p.type)
        if not mapped:
            mapped = "Any"

        if p.default is not None:
            if p.default == "*":
                parts.append(f"{p.name}: {mapped} = ...")
            else:
                # Map default values
                default = p.default
                if default in ("True", "False", "None") or default.isdigit():
                    parts.append(f"{p.name}: {mapped} = {default}")
                else:
                    parts.append(f"{p.name}: {mapped} = ...")
        else:
            parts.append(f"{p.name}: {mapped}")

    param_str = ", ".join(parts)

    ret = map_type(return_type)
    if ret:
        return f"{name}({param_str}) -> {ret}"
    else:
        return f"{name}({param_str})"


def _clean_attr_docstring(raw: str) -> str:
    """Clean up an inline attribute docstring from .pxd files.

    These look like: 'The total account balance.\\n\\n:returns: `Money`'
    We strip the :returns: line and unescape newlines.
    """
    if not raw:
        return ""
    # Unescape literal \n
    text = raw.replace("\\n", "\n")
    # Remove :returns: lines
    cleaned = []
    for line in text.splitlines():
        stripped = line.strip()
        if stripped.startswith(":returns:"):
            continue
        if stripped:
            cleaned.append(stripped)
    return " ".join(cleaned) if cleaned else ""


def _emit_docstring(lines: list[str], docstring: str, indent: str = "    ") -> None:
    """Emit a docstring as indented triple-quoted lines."""
    if not docstring:
        return
    doc_lines = docstring.splitlines()
    if len(doc_lines) == 1:
        lines.append(f'{indent}"""{doc_lines[0]}"""')
    else:
        lines.append(f'{indent}"""')
        for dl in doc_lines:
            if dl.strip():
                lines.append(f"{indent}{dl}")
            else:
                lines.append("")
        lines.append(f'{indent}"""')


def _emit_method(
    lines: list[str],
    sig: str,
    docstring: str,
    decorators: list[str] | None = None,
    indent: str = "    ",
) -> None:
    """Emit a method stub with optional docstring."""
    if decorators:
        for dec in decorators:
            lines.append(f"{indent}{dec}")
    if docstring:
        lines.append(f"{indent}def {sig}:")
        _emit_docstring(lines, docstring, indent + "    ")
    else:
        lines.append(f"{indent}def {sig}: ...")


def _generate_class(
    cls: ClassInfo,
    module_info: ModuleInfo,
    lines: list[str],
    include_docstrings: bool = True,
) -> None:
    """Generate stub lines for a single class."""
    # Class declaration
    if cls.bases:
        bases_str = ", ".join(cls.bases)
        lines.append(f"class {cls.name}({bases_str}):")
    else:
        lines.append(f"class {cls.name}:")

    # Class docstring
    if cls.docstring and include_docstrings:
        _emit_docstring(lines, cls.docstring)

    has_content = bool(cls.docstring and include_docstrings)

    # Find __init__ and other dunder methods
    init_method = None
    dunder_methods: list[MethodInfo] = []
    public_methods: list[MethodInfo] = []
    property_methods: list[MethodInfo] = []
    static_methods: list[MethodInfo] = []

    for method in cls.methods:
        if method.name == "__init__":
            init_method = method
        elif method.name.startswith("__") and method.name.endswith("__"):
            dunder_methods.append(method)
        elif method.is_property:
            property_methods.append(method)
        elif method.is_static:
            if method.is_cdef and not method.is_cpdef:
                # cdef static methods are C-only; skip them entirely.
                # Their Python wrappers (from_dict, to_dict, from_str, etc.)
                # will be picked up from the .pyx as `def` methods.
                continue
            else:
                static_methods.append(method)
        elif method.is_cpdef or method.is_def:
            # Skip private methods (underscore prefix, not dunder)
            if method.name.startswith("_") and not method.name.startswith("__"):
                continue
            public_methods.append(method)

    # __init__
    if init_method:
        sig = _format_function_signature(
            "__init__", init_method.params, "None", include_self=True,
        )
        _emit_method(lines, sig, "")  # no docstring for __init__ (class docstring covers it)
        has_content = True

    # Dunder methods
    for method in dunder_methods:
        params = method.params
        ret = method.return_type

        # Fix binary operator signatures: Cython uses (a, b) without self,
        # but Python stubs need (self, other)
        if method.name in _BINARY_DUNDERS and len(params) >= 2:
            params = [ParamInfo(name="other", type=params[-1].type or "Any")]
        elif method.name in _UNARY_DUNDERS:
            params = []

        sig = _format_function_signature(
            method.name, params, ret, include_self=True,
        )
        _emit_method(lines, sig, "")  # no docstring for dunders
        has_content = True

    # Properties from cdef readonly attributes
    for attr in cls.attributes:
        if attr.is_readonly:
            if attr.name.startswith("_"):
                continue
            mapped = map_type(attr.type)
            if not mapped:
                continue

            if attr.docstring and "``None``" in attr.docstring:
                mapped = f"{mapped} | None"

            # Extract clean docstring from the attribute's inline doc
            prop_doc = _clean_attr_docstring(attr.docstring) if include_docstrings else ""
            _emit_method(lines, f"{attr.name}(self) -> {mapped}", prop_doc, ["@property"])
            has_content = True

    # Properties from @property definitions
    for method in property_methods:
        if method.name.startswith("_"):
            continue
        ret = map_type(method.return_type)
        if ret:
            sig = f"{method.name}(self) -> {ret}"
        else:
            sig = f"{method.name}(self)"
        doc = method.docstring if include_docstrings else ""
        _emit_method(lines, sig, doc, ["@property"])
        has_content = True

    # Static methods
    for method in static_methods:
        sig = _format_function_signature(
            method.name, method.params, method.return_type,
        )
        doc = method.docstring if include_docstrings else ""
        _emit_method(lines, sig, doc, ["@staticmethod"])
        has_content = True

    # Public cpdef/def methods
    for method in public_methods:
        sig = _format_function_signature(
            method.name, method.params, method.return_type, include_self=True,
        )
        doc = method.docstring if include_docstrings else ""
        _emit_method(lines, sig, doc)
        has_content = True

    if not has_content:
        lines.append("    ...")


# ---------------------------------------------------------------------------
# Main: discover files and generate stubs
# ---------------------------------------------------------------------------


def find_pxd_files(root: Path) -> list[Path]:
    """Find all .pxd files under root, excluding __init__.pxd and rust/ modules."""
    pxd_files: list[Path] = []
    for f in sorted(root.rglob("*.pxd")):
        # Skip __init__.pxd, test files, and Rust FFI bindings
        rel = f.relative_to(root)
        rel_str = str(rel).replace("\\", "/")
        if f.name == "__init__.pxd":
            continue
        if "/rust/" in rel_str or "\\rust\\" in str(rel):
            continue
        if "/test" in rel_str:
            continue
        pxd_files.append(f)
    return pxd_files


def generate_all_stubs(
    source_root: Path,
    output_dir: Path,
    single_module: str | None = None,
    include_docstrings: bool = True,
) -> int:
    """Generate stubs for all Cython modules. Returns count of stubs generated."""
    pxd_files = find_pxd_files(source_root)
    count = 0
    generated_dirs: set[Path] = set()

    for pxd_path in pxd_files:
        rel = pxd_path.relative_to(source_root)
        module_path = str(rel.with_suffix("")).replace("\\", "/").replace("/", ".")

        if single_module and module_path != single_module:
            continue

        # Find matching .pyx
        pyx_path = pxd_path.with_suffix(".pyx")

        # Parse .pxd
        module_info = parse_pxd(pxd_path)

        # Supplement with .pyx info
        parse_pyx(pyx_path, module_info)

        # Skip empty modules
        if not module_info.classes and not module_info.functions and not module_info.enums:
            continue

        # Generate stub
        stub_content = generate_stub(module_info, include_docstrings)

        # Write output
        out_path = output_dir / rel.with_suffix(".pyi")
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(stub_content, encoding="utf-8")
        generated_dirs.add(out_path.parent)
        count += 1
        print(f"  Generated: {out_path}")

    # Generate __init__.pyi for each directory and py.typed marker
    if not single_module:
        _generate_init_files(source_root, output_dir, generated_dirs)
        _generate_py_typed(output_dir)

    return count


def _generate_init_files(
    source_root: Path, output_dir: Path, dirs: set[Path],
) -> None:
    """Generate __init__.pyi files that mirror re-exports from __init__.py."""
    all_dirs: set[Path] = {output_dir}  # include root package dir
    for d in dirs:
        current = d
        while current != output_dir and current != current.parent:
            all_dirs.add(current)
            current = current.parent

    for d in sorted(all_dirs):
        init_path = d / "__init__.pyi"

        # Find corresponding __init__.py in source
        rel = d.relative_to(output_dir)
        source_init = source_root / rel / "__init__.py"

        if source_init.exists():
            # Extract "from X import Y" lines from __init__.py
            content = _generate_init_stub_from_py(source_init)
            init_path.write_text(content, encoding="utf-8")
        elif not init_path.exists():
            init_path.write_text("", encoding="utf-8")


def _generate_init_stub_from_py(init_py: Path) -> str:
    """Generate __init__.pyi content by extracting re-exports from __init__.py."""
    lines: list[str] = []
    text = init_py.read_text(encoding="utf-8")
    src_lines = text.splitlines()
    i = 0

    while i < len(src_lines):
        stripped = src_lines[i].strip()
        # Keep "from X import Y" lines (re-exports)
        if stripped.startswith("from ") and " import " in stripped and "cimport" not in stripped:
            lines.append(stripped)
        # Keep __all__ definitions (may span multiple lines)
        elif stripped.startswith("__all__"):
            lines.append(src_lines[i].rstrip())
            # Collect continuation lines until closing bracket
            if "[" in stripped and "]" not in stripped:
                i += 1
                while i < len(src_lines):
                    lines.append(src_lines[i].rstrip())
                    if "]" in src_lines[i]:
                        break
                    i += 1
        i += 1

    return "\n".join(lines) + "\n" if lines else ""


def _generate_py_typed(output_dir: Path) -> None:
    """Generate PEP 561 py.typed marker."""
    marker = output_dir / "py.typed"
    marker.write_text("", encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Generate .pyi stubs from NautilusTrader Cython .pxd/.pyx files",
    )
    parser.add_argument(
        "--source-root",
        type=Path,
        default=Path("nautilus_trader"),
        help="Root directory containing .pxd/.pyx files (default: nautilus_trader/)",
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path("stubs"),
        help="Output directory for .pyi files (default: stubs/)",
    )
    parser.add_argument(
        "--module",
        type=str,
        default=None,
        help="Generate stub for a single module (e.g. model.identifiers)",
    )
    parser.add_argument(
        "--no-docstrings",
        action="store_true",
        default=False,
        help="Generate stubs without docstrings",
    )
    args = parser.parse_args()

    print(f"Source root: {args.source_root}")
    print(f"Output dir:  {args.output_dir}")
    print()

    count = generate_all_stubs(
        args.source_root,
        args.output_dir,
        args.module,
        include_docstrings=not args.no_docstrings,
    )
    print(f"\nGenerated {count} stub files.")


if __name__ == "__main__":
    main()
