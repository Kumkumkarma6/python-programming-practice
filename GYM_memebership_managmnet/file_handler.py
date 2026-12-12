import json
import os 
class Filehandler:
    @staticmethod
    def load_data(filename):
        try:
          with open(filename,"r") as f:
              data=json.load(f)
              return data
        except FileNotFoundError as e:
             print("file not found")
             return []
        except Exception as e:
              print("something went wrong :",e)
        except OSError as e:
            print("file reading error ",e)

    def save_data(filename,data):
        try:
            with open(filename,"w") as f:
                data=json.dump(data,f,indent=5)

        except OSError as e:
            print(e)


