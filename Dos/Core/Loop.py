from ..Path import paths
from ..Tools.Path import getPath
from ..User.Users import users
from ..Command import cmds

def mainloop():
    user = users['admin']

    running = True
    while running:
        command = input(f'\n[{user.name}] | {getPath(paths['nowItem'])} $ ')

        command = command.split(maxsplit=1)
        cmd = command[0] if len(command) > 0 else ''
        args = command[1] if len(command) > 1 else ''

        if cmd == '':
            continue
        elif cmd == 'exit':
            running = False
            continue
        elif cmd in cmds:
            cmds[cmd](args)
        else:
            print(f'Invalid command => {cmd}')