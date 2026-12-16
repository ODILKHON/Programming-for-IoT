class Sensor:

    def __init__(self, owner, buildingID, floorID,
                 roomID, sensorID, broker, port):

        self.topic = '/'.join([
        self.owner,
        self.buildingID,
        self.floorID,
        self.roomID,
        self.sensorID
    ])


self.client = MyMQTT(self.sensorID, broker, port, None)