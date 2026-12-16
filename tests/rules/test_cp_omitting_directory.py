import pytest
from thebleep.rules.cp_omitting_directory import match, get_new_command
from thebleep.types import Command


@pytest.mark.parametrize('script, output', [
    ('cp dir', 'cp: dor: is a directory'),
    ('cp dir', "cp: omitting directory 'dir'")])
def test_match(script, output):
    assert match(Command(script, output))


@pytest.mark.parametrize('script, output', [
    ('some dir', 'cp: dor: is a directory'),
    ('some dir', "cp: omitting directory 'dir'"),
    ('cp dir', '')])
def test_not_match(script, output):
    assert not match(Command(script, output))


def test_get_new_command():
    assert get_new_command(Command('cp dir', '')) == 'cp -a dir'


def test_absolute_path_is_preserved():
    assert get_new_command(Command('/bin/cp dir', '')) == '/bin/cp -a dir'


def test_prefixed_command_keeps_assignment():
    command = Command('COPYFILE_DISABLE=1 cp dir', '')
    assert get_new_command(command) == 'COPYFILE_DISABLE=1 cp -a dir'
