class TV:
    def turn_on(self):
        print("Turn on TV")

class AC:
    def turn_on(self):
        print("Turn on AC")




def appturnon(var):
        var.turn_on()


tv = TV()
appturnon(tv)
ac = AC()
appturnon(ac)
