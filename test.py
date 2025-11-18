import Dos.StdFS.Std as sfs
import Dos.Tools.Path as path

print(path.getItem_abs(path.getPath(sfs.documentsDir)).name)