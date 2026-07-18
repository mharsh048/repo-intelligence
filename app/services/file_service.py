import os

SUPPORTED_EXTENSIONS = {
    ".py": "python",
    ".js": "javascript",
    ".ts": "typescript",
    ".java": "java",
    ".cpp": "cpp",
    ".c": "c",
}


def discover_files(repo_path: str):
    files = []

    for root, _, filenames in os.walk(repo_path):
        for filename in filenames:

            extension = os.path.splitext(filename)[1]

            if extension not in SUPPORTED_EXTENSIONS:
                continue

            path = os.path.join(root, filename)

            files.append(
                {
                    "path": path,
                    "language": SUPPORTED_EXTENSIONS[extension],
                    "size": os.path.getsize(path),
                }
            )

    return files
