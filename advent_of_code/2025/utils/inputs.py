import os
import re
from html import unescape
from pathlib import Path
from tempfile import NamedTemporaryFile
from urllib.request import Request, urlopen


inputs_dir = Path(__file__).resolve().parents[1] / "inputs"
user_agent = "AoC input helper (+https://github.com/henrikas-svidras/leetcode_solutions)"
example_blocks = re.compile(r"<pre><code>(.*?)</code></pre>", re.DOTALL)
example_marker = re.compile(r"For example|larger example", re.IGNORECASE)


def is_data_present(path):
    return Path(path).is_file()


def _download(url, *, authenticated):
    request = Request(url, headers={"User-Agent": user_agent})
    if authenticated:
        session = os.getenv("SESSION_COOKIE", "").strip()
        if not session:
            raise RuntimeError("Set SESSION_COOKIE to your Advent of Code session cookie.")
        request.add_unredirected_header("Cookie", f"session={session}")
    with urlopen(request, timeout=30) as response:
        return response.read()


def _example_input(page):
    page = page.decode("utf-8")
    example = example_blocks.search(page)
    marker = example_marker.search(page)
    if marker:
        example = example_blocks.search(page, marker.end()) or example
    if not example:
        raise ValueError("No example input found. Save the example manually in the test input file.")
    return unescape(re.sub(r"<[^>]+>", "", example[1])).encode("utf-8")


def _cache_input(path, content):
    path.parent.mkdir(parents=True, exist_ok=True)
    with NamedTemporaryFile(dir=path.parent, delete=False) as file:
        temporary_path = Path(file.name)
        try:
            file.write(content)
            file.close()
            temporary_path.replace(path)
        finally:
            temporary_path.unlink(missing_ok=True)


def _read_input(path, raw):
    with path.open(encoding="utf-8") as file:
        return file.read() if raw else [line.rstrip("\n") for line in file]


def get_data_set(year, day, raw=False):
    path = inputs_dir / f"{day}_task.txt"
    if not is_data_present(path):
        content = _download(f"https://adventofcode.com/{year}/day/{day}/input", authenticated=True)
        _cache_input(path, content)
    return _read_input(path, raw)


def get_test_data_set(year, day, raw=False):
    path = inputs_dir / f"{day}_task_test.txt"
    if not is_data_present(path):
        page = _download(f"https://adventofcode.com/{year}/day/{day}", authenticated=False)
        _cache_input(path, _example_input(page))
    return _read_input(path, raw)
