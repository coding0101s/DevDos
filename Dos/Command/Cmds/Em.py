from ...Tools.Path import getPath, getItem_abs, getItem_rel, isAbs
from ...StdFS import Std as fs

def cmd(args: str):
    path = args

    target = None

    try:
        if isAbs(path):
            target = getItem_abs(path)
        else:
            target = getItem_rel(path)
    except ValueError as e:
        print(f' {e}')
        return

    for idx in range(target.dir.len()):
        target.dir[idx].parent = fs.recycleBinDir
        fs.recycleBinDir.write(target.dir[idx])
        target.delete(target.dir[idx].name)
    
    for idx in range(target.file.len()):
        target.file[idx].parent = fs.recycleBinDir
        fs.recycleBinDir.write(target.file[idx])
        target.delete(target.file[idx].name)