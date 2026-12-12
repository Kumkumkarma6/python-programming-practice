class Membership:
    def __init__(self,plan_id,plan_name,duration,fees):
        self.__plan_id=plan_id
        self.__plan_name=plan_name
        self.__duration=duration
        self.__fees=fees

    def get_plan_details(self):
        return {
            "plan_id":self.__plan_id,
            "plan_name":self.__plan_name,
            "duration":self.__duration,
            "fees":self.__fees
        }