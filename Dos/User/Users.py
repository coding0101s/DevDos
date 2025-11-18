class User:
    def __init__(self, name, passwd):
        self.name = name
        self.passwd = passwd

users = {
    'admin':User('admin', '1234')
}