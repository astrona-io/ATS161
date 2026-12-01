# The lab's own checks. check.py runs this file with wants(), load_yaml(),
# exists(), read() and command() defined. Every value must read the same
# under YAML 1.2 (ruamel.yaml) and YAML 1.1 (PyYAML).
KEYS = {'probe', 'retries', 'country', 'version', 'access_code', 'window', 'debug'}


def same(left, right):
    """Equal values of the same type, where true is not 1."""
    return type(left) is type(right) and left == right


def settings():
    """settings.yaml as read by both parsers, with the untouched keys kept."""
    path = WORKSPACE + '/settings.yaml'
    new, old = load_yaml(path), load_yaml(path, rules='1.1')
    assert isinstance(new, dict) and isinstance(old, dict), 'The top level of settings.yaml must be a mapping'
    assert set(new) == KEYS, 'settings.yaml must keep exactly the keys ' + ', '.join(sorted(KEYS))
    for data in (new, old):
        assert same(data['probe'], 'scout') and same(data['retries'], 3), 'Keep probe: scout and retries: 3 as they are'
    return new, old


def value(key, expected, hint):
    for data, rules in zip(settings(), ('YAML 1.2', 'YAML 1.1')):
        assert same(data[key], expected), key + ' reads as ' + repr(data[key]) + ' under ' + rules + '; ' + hint


if wants('country-string'):
    value('country', 'NO', 'it must be the text NO')

if wants('version-string'):
    value('version', '1.10', 'it must be the text 1.10')

if wants('code-string'):
    value('access_code', '0123', 'it must be the text 0123 with its leading zero')

if wants('window-string'):
    value('window', '12:30', 'it must be the text 12:30')

if wants('debug-boolean'):
    value('debug', False, 'it must be the boolean false')
