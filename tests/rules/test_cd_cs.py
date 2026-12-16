from thebleep.rules.cd_cs import match, get_new_command
from thebleep.types import Command


def test_match():
    assert match(Command('cs', 'cs: command not found'))
    assert match(Command('cs /etc/', 'cs: command not found'))


def test_get_new_command():
    assert get_new_command(Command('cs /etc/', 'cs: command not found')) == 'cd /etc/'


def test_environment_assignment_is_preserved():
    assert (get_new_command(Command('CDPATH= cs /etc/', ''))
            == 'CDPATH= cd /etc/')
    assert (get_new_command(Command('FOO=cs cs /etc/', ''))
            == 'FOO=cs cd /etc/')
