
class ScreenerRepository:

    def save_company(self, company):
        raise NotImplementedError

    def get_company(self, security_code: int):
        raise NotImplementedError
