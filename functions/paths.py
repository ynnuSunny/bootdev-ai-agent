from pathlib import Path


def checked(root, name, action):
    base = Path(root).resolve(strict=True)
    path = (base / name).resolve()
    if not path.is_relative_to(base):
        raise ValueError(f'Cannot {action} "{name}" as it is outside the permitted working directory')
    return path
