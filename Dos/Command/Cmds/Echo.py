from ...StdFS import Std as fs
from ...Path import paths

def cmd(args: str):
    args = args.split(' > ')

    if len(args) > 2 or len(args) <= 0:
        print(f' Invaild args => {args}')
    elif len(args) == 1:
        if args[0].startswith('> '):
            try:
                newFile = fs.file()
                newFile.init(args[0][2:], '')
                paths['nowItem'].write(newFile)
            except ValueError:
                paths['nowItem'].read(args[0][2:]).setContent('')
        else:
            print(f' {args[0]}')
    else:
        try:
            newFile = fs.file()
            newFile.init(args[1], args[0])
            paths['nowItem'].write(newFile)
        except ValueError:
            paths['nowItem'].read(args[1]).setContent(args[0])