import json
import pathlib

from geography.sources.commons import file_url

OVERRIDES_FILE = pathlib.Path("data/photo_overrides.json")


def load_overrides(path: pathlib.Path = OVERRIDES_FILE) -> dict[str, str]:
    if not path.exists():
        return {}
    return {qid: file_url(choice["file"]) for qid, choice in json.loads(path.read_text()).items()}
