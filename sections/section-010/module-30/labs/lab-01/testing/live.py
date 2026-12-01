# The lab's own checks. check.py runs this file with wants(), load_yaml(),
# exists(), read() and command() defined. YAML 1.2 and YAML 1.1 parsers
# must read job.yaml the same way.
import re

SCRIPT = '#!/usr/bin/env bash\n# Check the link to the relay before the upload starts\nset -euo pipefail\nif ! ping -c 1 relay.local >/dev/null; then\n  echo "relay is down: retry in 30s"\n  exit 1\nfi\necho "link ok"\n'
DESCRIPTION = 'Checks the link between the scout probe and the relay station before the nightly upload starts.'


def job():
    """job.yaml as one mapping, with name and schedule kept."""
    path = WORKSPACE + '/job.yaml'
    data = load_yaml(path)
    assert data == load_yaml(path, rules='1.1'), 'job.yaml reads differently under YAML 1.1 parsers'
    assert isinstance(data, dict), 'The top level of job.yaml must be a mapping'
    assert set(data) == {'name', 'schedule', 'description', 'script'}, 'job.yaml must keep exactly the keys name, schedule, description and script'
    assert data['name'] == 'link-check' and data['schedule'] == '0 2 * * *', 'Keep name: link-check and schedule: "0 2 * * *" as they are'
    return data, read(path).splitlines()


if wants('script-exact'):
    data, lines = job()
    assert isinstance(data['script'], str) and data['script'] == SCRIPT, \
        'script must be exactly the text of check.sh, every line and one line break at the end'

if wants('description-folded'):
    data, lines = job()
    assert data['description'] == DESCRIPTION, 'description must be the original sentence on one line, with no line break at the end'
    assert any(re.match(r'description: *>', line) for line in lines), 'description must be written as a folded block'
    assert all(len(line) <= 60 for line in lines), 'Every line of job.yaml must be at most 60 characters long'

if wants('comment-placed'):
    data, lines = job()
    index = next((i for i, line in enumerate(lines) if line.startswith('script:')), None)
    assert index, 'job.yaml must have a script key in column 1'
    assert lines[index - 1].strip() == '# Source: check.sh', 'The line right above script: must be the comment # Source: check.sh'
