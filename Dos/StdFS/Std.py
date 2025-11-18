from ..FS import *

mainDrive = drive()
mainDrive.init(':main')
recycleBinDir = dir()
recycleBinDir.init('Recycle bin')
userDir = dir()
userDir.init('user')
documentsDir = dir()
documentsDir.init('Documents')
downloadsDir = dir()
downloadsDir.init('Downloads')

mainDrive.write(recycleBinDir)
mainDrive.write(userDir)
userDir.write(documentsDir)
userDir.write(downloadsDir)