''' 13. Smart Device System
Device
SmartDevice(Device)
SmartTV(SmartDevice)

Add WiFi support.'''

class Device:
    def __init__(self,id,device_name):
        self.__id=id
        self.__device_name=device_name
    def get_details(self):
        return self.__id,self.__device_name
    def display(self):
        print(f"id : {self.__id}")
        print(f"device name : {self.__device_name}")
class SmartDevice(Device):
    def __init__(self, id, device_name,wifi_support):
        super().__init__(id, device_name)
        self.__wifi_support=wifi_support
    def display(self):
        print(f"wifi support : {self.__wifi_support}")
        return super().display()
class SmartTV(SmartDevice):
    def __init__(self, id, device_name, wifi_support,automatic):
        super().__init__(id, device_name, wifi_support)
        self.__automatic=automatic
    def display(self):
        print(f"automatic : {self.__automatic}")
        return super().display()
s1=SmartTV(101,"LCD","yes","yes")
s1.display()
sm=SmartDevice(102,"tv","yes")
sm.display()
    
