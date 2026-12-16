from thebleep.utils import command_word_index, for_app, replace_command_word


@for_app('grep')
def match(command):
    return 'is a directory' in command.output.lower()


def get_new_command(command):
    index = command_word_index(command.script_parts)
    return replace_command_word(
        command.script, index, u'{} -r'.format(command.script_parts[index]))
