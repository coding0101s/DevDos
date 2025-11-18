from ...StdFS import Std as fs
from ...Path import paths

def cmd(args: str):
    try:
        newDir = fs.dir()
        newDir.init(args)
        paths['nowItem'].write(newDir)
    except ValueError as e:
        print(f' {e}')
        return