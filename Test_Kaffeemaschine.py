import unittest
import Kaffeemaschine as km
import HtmlTestRunner 

class TestWassertank(unittest.TestCase):
    def test_fuellstand_anzeigen(self):
        tank = km.Wassertank(2000)
        tank.fuellen(1200)
        self.assertEqual(tank.pruefenFuellstand(), 1200)

class TestWasserpumpe(unittest.TestCase):
    def test_pumpe_starten(self):
        pumpe = km.Wasserpumpe(70)
        self.assertTrue(pumpe.pumpen_starten(70))
        pumpe2 = km.Wasserpumpe(30)
        self.assertTrue(pumpe2.pumpen_starten(30))
if __name__ == "__main__":
    #unittest.main()
    unittest.main(testRunner=HtmlTestRunner.HTMLTestRunner(output="reports"))