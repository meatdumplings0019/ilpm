from rushdata.data import BaseData


class IlPMData(BaseData):
    def is_file(self):
        return self.path.exists()
