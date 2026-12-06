"""Android Manifest Analyzer - static security analysis for AndroidManifest.xml.

Public entry points:
    manifest_analyzer.cli.main()   - the command line interface
    manifest_analyzer.report.*     - report writers (text / JSON)
    manifest_analyzer.rules.*      - rule engine bridge
"""

__all__ = ["VERSION", "__version__"]

VERSION = "1.1.0"
__version__ = VERSION
