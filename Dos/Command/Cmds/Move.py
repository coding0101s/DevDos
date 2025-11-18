from ...Tools.Path import getItem_abs, getItem_rel, isAbs
from ...FS.Drive.Drive import Drive
from ...StdFS import Std as fs

def cmd(args: str):
    args = args.split(' > ')

    targetParent = None
    target = None
    newTargetParent = None

    if len(args) != 2:
        print(f' Invalid args => {' > '.join(args)}')

    try:
        if isAbs(args[0]):
            target = getItem_abs(args[0])
        else:
            target = getItem_rel(args[0])
    except ValueError as e:
        print(f' {e}')
        return
    
    try:
        if isAbs(args[1]):
            newTargetParent = getItem_abs(args[1])
        else:
            newTargetParent = getItem_rel(args[1])
    except ValueError as e:
        print(f' {e}')
        return

    if not isinstance(target, Drive):
        targetParent = target.parent
    else:
        print(f' Top path => {target.name}')
        return

    targetParent.delete(target.name)
    target.parent = newTargetParent
    newTargetParent.write(target)