'''
38. File Compression Tool

Methods:

compress()

Implement:

ZIPCompression
RARCompression

'''
from abc import ABC, abstractmethod
class FileCompression(ABC):
    @abstractmethod
    def compress(self, file_name):
        pass
class ZIPCompression(FileCompression):
    def compress(self, file_name):
        print(f"{file_name} compressed into ZIP format")
class RARCompression(FileCompression):
    def compress(self, file_name):
        print(f"{file_name} compressed into RAR format")
zip_file = ZIPCompression()
rar_file = RARCompression()

zip_file.compress("report.pdf")
rar_file.compress("report.pdf")