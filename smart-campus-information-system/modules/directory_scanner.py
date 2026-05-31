# ============================================================
#   Lab 7 — Directory Scanning with Exception Handling
#   Concept: os.walk, try-except, user-defined exceptions
# ============================================================

import os


class MissingFileOrFolderError(Exception):
    """Raised when a required file or folder is missing / folder is empty."""
    pass


def scan_directory(path):
    """
    Scan a directory and return its structure as a nested list.
    Raises FileNotFoundError or MissingFileOrFolderError.
    """
    try:
        if not os.path.exists(path):
            raise FileNotFoundError(f"Invalid directory path: '{path}'")

        tree = []
        empty_folders = []

        for root, dirs, files in os.walk(path):
            level = root.replace(path, "").count(os.sep)
            tree.append({
                "type":  "folder",
                "name":  os.path.basename(root),
                "level": level,
                "path":  root
            })
            for f in files:
                tree.append({
                    "type":  "file",
                    "name":  f,
                    "level": level + 1,
                    "path":  os.path.join(root, f)
                })
            # User-defined exception for empty folder
            if not files and not dirs:
                empty_folders.append(root)
                raise MissingFileOrFolderError(
                    f"Empty folder detected: '{root}'"
                )

        return {
            "success": True,
            "path":    path,
            "tree":    tree,
            "error":   None
        }

    except FileNotFoundError as e:
        return {"success": False, "path": path, "tree": [], "error": str(e), "error_type": "FileNotFoundError"}
    except MissingFileOrFolderError as e:
        return {"success": False, "path": path, "tree": tree, "error": str(e), "error_type": "MissingFileOrFolderError"}
    except Exception as e:
        return {"success": False, "path": path, "tree": [], "error": str(e), "error_type": "Exception"}