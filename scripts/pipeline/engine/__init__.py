"""Vishwa-Vani ingest engine (ENG-S4): config-driven structuring of bronze files into silver records.

A source is described by `sources/<source-id>.toml`. The engine copies text from bronze files only;
the config says where verses start, what to strip and how source numbering maps to gold verse ids.
"""
