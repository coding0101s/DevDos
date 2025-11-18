from ...Tools.Path import getItem_abs, getItem_rel, isAbs
from ...FS.Drive.Drive import Drive
from ...StdFS import Std as fs

def cmd(args: str):
    args = args.split(' > ')

    target = None
    newTargetParent = None
    copyTarget = None
    copyTargetName = None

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

    copyTarget = fs.file()
    copyTarget.init(target.name, target.content)
    copyTargetName = copyTarget.name

    copyTarget.parent = newTargetParent
    try:
        newTargetParent.write(copyTarget)
    except ValueError as e:
        i = 1
        while True:
            try:
                copyTarget.rename(f'{copyTargetName.split('.')[0]}_copy{i}.{copyTarget.name.split('.')[-1]}')
                newTargetParent.write(copyTarget)
                break
            except ValueError as e:
                i += 1