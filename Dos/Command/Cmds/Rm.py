from ...Tools.Path import getItem_abs, getItem_rel, isAbs
from ...FS.Drive.Drive import Drive
from ...StdFS import Std as fs

def cmd(args: str):
    targetParent = None
    target = None

    try:
        if isAbs(args):
            target = getItem_abs(args)
        else:
            target = getItem_rel(args)
    except ValueError as e:
        print(f' {e}')
        return

    if not isinstance(target, Drive):
        targetParent = target.parent
    else:
        print(f' Top path => {target.name}')
        return

    targetParent.delete(target.name)
    target.parent = fs.recycleBinDir
    fs.recycleBinDir.write(target)