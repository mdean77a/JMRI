#Start 5488 train out of NW track 6; returning to NW track 6.
import jarray
import jmri

class StartNW2570(jmri.jmrit.automat.AbstractAutomaton):

    MasterFunctions = jmri.util.FileUtil.getExternalFilename("scripts:MikeMasterFunctions.py")
    execfile(MasterFunctions)

    def init(self):
        print("Inside init")
        memories.provideMemory("Train Done").setValue("No")
        self.getTableData()
        return

    def handle(self):
        print("This program will start up engine 2570 on NW track 6,")
        print("and circle the layout one time.  It will then back the train into")
        print("NW Staging Track 6.")
        print("==================================================================")
        #Open staging via track 6
        self.openNWTrack6()
        self.throttle = self.getThrottle(2570, True)
        if (self.throttle == None) :
            print ("ERROR: Couldn't assign throttle!")
        else :
            print ("Throttle assigned to locomotive: %s." % 2570)
 	print("Starting main train run out of staging")
        self.throttle.setIsForward(True)
        self.throttle.setF8(True)
        self.throttle.setF0(True)
        self.throttle.setSpeedSetting(0.1)
        print("Waiting for west SW sensor to become active")
        self.waitSensorActive([self.westSWSensor])
        print("Sensor active.  Waiting for inactive west SW sensor")
        self.waitSensorInactive([self.westSWSensor])
        print("Sensor inactive.  Closing staging.")
        self.closeNWStaging()
        print("Throttle up")
        self.LongHorn(1200,500,3)
        self.throttle.setSpeedSetting(0.25)
        print("Straight through should already be set but will run routine anyway")
        self.straightThru.setRoute()
        print("Doing the first lap straight thru - no cross over at the interchange")
        print("Waiting for north sensor 1 to become active and will then toot horn")
        self.waitSensorActive([self.northSensor1])
        print("Sensor 1 active - toot horn")
        self.LongHorn(1200, 800,2)
        self.waitSensorInactive([self.eastSensor13])
        self.waitSensorActive([self.northSensor9])
        print("Slowing speed to 20%")
        self.throttle.setSpeedSetting(0.2)
        print("Now waiting to set west SW sensor on")
        self.waitSensorActive([self.westSWSensor])
        print("SW west is active - lowering speed to 15%")
        self.throttle.setSpeedSetting(0.15)
        print("Waiting for SW west to go inactive and will then stop")
        self.waitSensorInactive([self.westSWSensor])
        print("South west sensor inactive - will stop.")
        self.throttle.setSpeedSetting(0.0)
        self.waitMsec(5000)
        print("Now set reverse and open the bypass track")
        self.throttle.setIsForward(False)
        self.openNWTrack6()
        print("Reverse speed at 15%")
        self.throttle.setSpeedSetting(0.15)
        self.throttle.setF1(True)
        self.waitSensorActive([self.westSWSensor])
        print("We SW sensor active")
        self.waitSensorInactive([self.westSWSensor])
        self.throttle.setSpeedSetting(0.1)
        print("Sensor inactive - will drive for 40 seconds at 10%")
        self.waitMsec(40000)
        print("Throttle speed zero")
        self.throttle.setSpeedSetting(0)
        self.throttle.setF1(False)
        self.throttle.setF0(False)
        print("Shutting down engine and closing staging")
        #self.throttle.setF9(False)
        #self.throttle.setF9(True)

        self.waitMsec(15000)
        self.closeNWStaging()
        memories.provideMemory("Train Done").setValue("Yes")
        #trainDone = memories.provideMemory("Train Done").getValue()
        #print(trainDone)
        return False	# to continue
# end of class definition

# create one of these
a = StartNW2570()

# and start it running
a.start()