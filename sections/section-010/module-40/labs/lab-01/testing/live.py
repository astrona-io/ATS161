# The lab's own checks. check.py runs this file with wants(), load_yaml(),
# exists(), read() and command() defined. Both YAML 1.2 and YAML 1.1
# parsers resolve the anchors, aliases and merge keys.
import re

DEFAULTS = {'restart': 'always', 'logging': {'driver': 'json-file', 'max-size': '10m'}}


def service(image, memory):
    return dict(DEFAULTS, image=image, limits={'cpu': '250m', 'memory': memory})


SERVICES = {
    'probe': service('probe:1.4', '256Mi'),
    'relay': service('relay:2.0', '256Mi'),
    'scout': service('scout:0.9', '512Mi'),
}


def services():
    """services.yaml resolves to the original services under both parsers; returns its data lines."""
    path = WORKSPACE + '/services.yaml'
    for rules in ('1.2', '1.1'):
        data = load_yaml(path, rules=rules)
        assert isinstance(data, dict), 'The top level of services.yaml must be a mapping'
        assert data.get('services') == SERVICES, \
            'After the aliases and merge keys are resolved, the services must hold exactly the original settings (YAML ' + rules + ')'
    return [line.split(' #')[0] for line in read(path).splitlines() if not line.lstrip().startswith('#')]


def count(lines, pattern):
    return sum(1 for line in lines if re.search(pattern, line))


if wants('services-same'):
    services()
    data = load_yaml(WORKSPACE + '/services.yaml')
    assert set(data) == {'x-defaults', 'services'}, 'The top level must hold exactly x-defaults and services'
    assert data['x-defaults'] == DEFAULTS, 'x-defaults must hold restart and logging, as the services had them'

if wants('defaults-merged'):
    lines = services()
    assert count(lines, r'^\s*restart:') == 1 and count(lines, r'json-file') == 1, \
        'restart and the logging settings must be written once, in x-defaults'
    assert count(lines, r'^x-defaults: *&defaults *$') == 1, 'x-defaults must carry the anchor &defaults'
    assert count(lines, r'^\s*<<: *\*defaults *$') == 3, 'Each of the three services must merge the defaults with <<: *defaults'

if wants('limits-reused'):
    lines = services()
    assert count(lines, r'cpu: *250m') == 1 and count(lines, r'memory: *256Mi') == 1, \
        'cpu: 250m and memory: 256Mi must be written once and reused through the &limits anchor'
    assert count(lines, r'limits: *&limits *$') == 1, 'The first limits mapping must carry the anchor &limits'
