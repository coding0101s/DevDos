from .StdFS import Std as fs
from .FS.Directory.Directory import Directory
from .FS.File.File import File
from .FS.Drive.Drive import Drive

paths: dict[str, Drive|Directory|File] = {
    'rootItem':fs.mainDrive,
    'nowItem':fs.userDir
}