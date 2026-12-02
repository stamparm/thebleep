import pytest
from thebleep.rules.path_correction import match, get_new_command
from thebleep.types import Command


@pytest.fixture
def tree(tmp_path):
    etc = tmp_path / 'etc'
    etc.mkdir()
    (etc / 'passwd').write_text('')
    return tmp_path


@pytest.mark.usefixtures('no_memoize')
def test_match(tree):
    broken = str(tree / 'ec' / 'passwd')
    command = Command('cat {}'.format(broken),
                      'cat: {}: No such file or directory'.format(broken))

    assert match(command)


@pytest.mark.usefixtures('no_memoize')
def test_not_match_when_nothing_explains_the_typo(tree):
    broken = str(tree / 'nope' / 'passwd')
    command = Command('cat {}'.format(broken),
                      'cat: {}: No such file or directory'.format(broken))

    assert not match(command)


@pytest.mark.usefixtures('no_memoize')
def test_not_match_for_cd(tree):
    broken = str(tree / 'ec')
    command = Command('cd {}'.format(broken),
                      'cd: {}: No such file or directory'.format(broken))

    assert not match(command)

    prefixed = Command('CDPATH= cd {}'.format(broken),
                       'cd: {}: No such file or directory'.format(broken))
    assert not match(prefixed)


@pytest.mark.usefixtures('no_memoize')
def test_get_new_command(tree):
    broken = str(tree / 'ec' / 'passwd')
    fixed = str(tree / 'etc' / 'passwd')
    command = Command('cat {}'.format(broken),
                      'cat: {}: No such file or directory'.format(broken))

    assert get_new_command(command) == 'cat {}'.format(fixed)


@pytest.mark.usefixtures('no_memoize')
def test_get_new_command_quotes_only_when_the_fix_needs_it(tmp_path):
    stuff = tmp_path / 'my stuff'
    stuff.mkdir()
    (stuff / 'notes.txt').write_text('')

    broken = str(tmp_path / 'mystuff' / 'notes.txt')
    fixed = str(stuff / 'notes.txt')
    command = Command('cat {}'.format(broken),
                      'cat: {}: No such file or directory'.format(broken))

    assert get_new_command(command) == "cat '{}'".format(fixed)


@pytest.mark.usefixtures('no_memoize')
def test_get_new_command_fixes_the_last_segment_too(tree):
    broken = str(tree / 'etc' / 'psswd')
    fixed = str(tree / 'etc' / 'passwd')
    command = Command('cat {}'.format(broken),
                      'cat: {}: No such file or directory'.format(broken))

    assert get_new_command(command) == 'cat {}'.format(fixed)


@pytest.fixture
def here(tmp_path, monkeypatch):
    for name in ('README.md', 'script.sh', 'main.py'):
        (tmp_path / name).write_text('')
    (tmp_path / 'somedir').mkdir()
    (tmp_path / 'sub').mkdir()
    monkeypatch.chdir(tmp_path)
    return tmp_path


# Wordings from GNU coreutils 9.7, tar 1.35, Python 3.13 and git 2.47.
@pytest.mark.usefixtures('no_memoize')
@pytest.mark.parametrize('script, output, fixed', [
    ('cat READM.md', 'cat: READM.md: No such file or directory',
     'cat README.md'),
    ('ls -la somedirr',
     "ls: cannot access 'somedirr': No such file or directory",
     'ls -la somedir'),
    ('ls -la ./somedirr/',
     "ls: cannot access './somedirr/': No such file or directory",
     'ls -la ./somedir/'),
    ('chmod +x scirpt.sh',
     "chmod: cannot access 'scirpt.sh': No such file or directory",
     'chmod +x script.sh'),
    ('git add READNE.md',
     "fatal: pathspec 'READNE.md' did not match any files",
     'git add README.md'),
])
def test_a_relative_name_the_program_named(here, script, output, fixed):
    command = Command(script, output)

    assert match(command)
    assert get_new_command(command) == fixed


@pytest.mark.usefixtures('no_memoize')
def test_python_names_it_from_the_working_directory(here):
    output = ("python3: can't open file '{}': [Errno 2] "
              'No such file or directory').format(here / 'mian.py')
    command = Command('python3 mian.py', output)

    assert match(command)
    assert get_new_command(command) == 'python3 main.py'


@pytest.mark.usefixtures('no_memoize')
def test_a_relative_name_the_program_did_not_name(here):
    (here / 'cats').write_text('')
    command = Command('sudo cat READM.md',
                      'cat: nothing: No such file or directory')

    assert not match(command)


@pytest.mark.usefixtures('no_memoize')
@pytest.mark.parametrize('script', [
    'tar -C sub -cf a.tar READM.md',
    'cd sub && cat READM.md',
])
def test_a_relative_name_looked_up_somewhere_else(here, script):
    command = Command(script,
                      'tar: READM.md: Cannot stat: No such file or directory')

    assert not match(command)
