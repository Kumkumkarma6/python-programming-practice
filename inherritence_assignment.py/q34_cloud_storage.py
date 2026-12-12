'''

34. Cloud Storage Interface

Methods:

upload()
download()

Implement:

GoogleDrive
Dropbox

'''
from abc import ABC,abstractmethod
class CloudStorage(ABC):
    @abstractmethod
    def upload(self):
        pass
    def download(self):
        pass
class GoogleDrive(CloudStorage):
    def __init__(self,account_email,file_name):
        self.__account_email=account_email
        self.__file_name=file_name
    def upload(self):
        print(f"your file {self.__file_name} uploaded ")  
    def download(self,file_name):
        if self.__file_name==file_name:
            print(f"your file {self.__file_name} downloaded succesfully")
        else:
            print("file not avialable")
class Dropbox(CloudStorage):
    def __init__(self,account_email,file_name):
        self.__account_email=account_email
        self.__file_name=file_name
    def upload(self):
        print(f"your file {self.__file_name} uploaded ")  
    def download(self,file_name):
        if self.__file_name==file_name:
            print(f"your file {self.__file_name} downloaded succesfully")
        else:
            print("file not avialable")
storages=[GoogleDrive("kumkum@123","resume.pdf"),
          Dropbox("kumkum@1234","kumkum.pdf")]
for s in storages:
    s.upload()
    s.download("kumkum.pdf")
    
        
        
        
        
        