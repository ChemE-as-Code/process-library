"""One request per invocation. Never follow a redirect or retry a refusal."""
import hashlib
import json
from urllib.request import HTTPRedirectHandler, Request, build_opener

AGENT = ("ChemE-as-Code-Atlas/1.0 (+https://github.com/ChemE-as-Code/process-library; "
         "research crawler for an open process library; contact via repository issues)")


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args):
        return None


def fetch(url):
    with build_opener(NoRedirect).open(Request(url, headers={"User-Agent": AGENT}), timeout=90) as response:
        return response.read()


def review(path, year, url, data, affected, changes):
    if not changes:
        raise ValueError(f"No usable observations for {year} from {url}")
    report = dict(year=year, source=url, sha256=hashlib.sha256(data).hexdigest(),
                  review=affected, observations=changes)
    path.write_text(json.dumps(report, indent=2, allow_nan=False, sort_keys=True) + "\n", encoding="utf-8")
    print(path, "review", affected)
