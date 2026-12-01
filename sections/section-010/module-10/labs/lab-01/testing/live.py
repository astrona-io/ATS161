# The lab's own checks. check.py runs this file with wants(), load_yaml(),
# exists(), read() and command() defined.
CREW = [
    {'name': 'Nova Reyes', 'role': 'pilot', 'shifts': ['early', 'late']},
    {'name': 'Kai Okafor', 'role': 'engineer', 'shifts': ['night']},
]


def same(left, right):
    """Equal data, where true is not 1 and 3 is not 3.0."""
    if isinstance(left, dict) and isinstance(right, dict):
        return left.keys() == right.keys() and all(same(left[key], right[key]) for key in left)
    if isinstance(left, list) and isinstance(right, list):
        return len(left) == len(right) and all(same(a, b) for a, b in zip(left, right))
    return type(left) is type(right) and left == right


def bridge():
    """bridge.yaml as one mapping; both YAML 1.2 and YAML 1.1 parsers must agree."""
    path = WORKSPACE + '/bridge.yaml'
    data = load_yaml(path)
    assert same(data, load_yaml(path, rules='1.1')), 'bridge.yaml reads differently under YAML 1.1 parsers; write booleans as true or false and quote text such as yes or no'
    assert isinstance(data, dict), 'The top level of bridge.yaml must be a mapping'
    assert set(data) == {'station', 'region', 'dock', 'crew'}, 'The top level must have exactly the keys station, region, dock and crew'
    return data


def crew(data):
    members = data['crew']
    assert isinstance(members, list), 'crew must be a list'
    assert len(members) == 2, 'crew must have exactly two items'
    for member in members:
        assert isinstance(member, dict), 'Each crew item must be a mapping'
        assert set(member) == {'name', 'role', 'shifts'}, 'Each crew item must have exactly the keys name, role and shifts'
    return members


if wants('station-mapping'):
    data = bridge()
    assert same(data['station'], 'bridge') and same(data['region'], 'south'), 'station must be bridge and region must be south'
    assert same(data['dock'], {'bays': 3, 'shielded': True}), 'dock must be a mapping with bays: 3 (a number) and shielded: true (a boolean)'

if wants('crew-list'):
    members = crew(bridge())
    for member, expected in zip(members, CREW):
        assert same(member['name'], expected['name']) and same(member['role'], expected['role']), \
            'crew must list Nova Reyes (pilot) first and Kai Okafor (engineer) second'

if wants('shifts-nested'):
    members = crew(bridge())
    for member, expected in zip(members, CREW):
        assert same(member['shifts'], expected['shifts']), 'The shifts of ' + str(member['name']) + ' are not ' + ', '.join(expected['shifts'])
