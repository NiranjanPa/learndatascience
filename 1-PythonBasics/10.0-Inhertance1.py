class CarBaseFeature:
    def __init__(self, name, mode):
        self.name = name
        self.mode = mode
    def start(self):
        print(f"{self.name} Car started..")
    def stop(self):
        print(f"{self.name} Car stopped..")

class Tata(CarBaseFeature):
   def __init__(self, name):
      super().__init__(name)
   def model(self):
        print(f"model name is : {self.name}")

tata_nexon = Tata("Nexon")
tata_nexon.start()
tata_nexon.stop()
tata_nexon.model()



    
    