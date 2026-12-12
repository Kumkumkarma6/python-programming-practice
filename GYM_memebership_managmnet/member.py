
class Member:
    def __init__(self,id,name,age,gender):
        self.__member_id=id
        self.__name=name
        self.__age=age
        self.__gender=gender

    def get_member_details(self):
        return {
            "member_id":self.__member_id,
            "Name":self.__name,
            "age":self.__age,
            "Gender":self.__gender
        }

    