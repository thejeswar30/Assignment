import pandas as pd
class SmartThermostat:
    def _init_(self, temperature=24, mode="cool"):
        self.temperature = temperature
        self.mode = mode
    def set_temperature_and_mode(self, temperature, mode):
        if mode not in ["cool", "heat", "fan", "auto"]:
            print("Invalid mode. Please choose from: cool, heat, fan, auto.")
            return
        self.temperature = temperature
        self.mode = mode
        print(f"Thermostat set to {self.temperature}°C in {self.mode} mode.")

    def get_status(self):
        return f"Temperature: {self.temperature}°C, Mode: {self.mode}"
data = {
    "Temperature": [20, 22, 24, 25, 21, 23, 26],
    "Mode": ["cool", "heat", "cool", "fan", "auto", "heat", "cool"]
}
df = pd.DataFrame(data)
print("Thermostat Dataset:")
print(df)
thermo = SmartThermostat()
print("\n Initial Status:", thermo.get_status())
thermo.set_temperature_and_mode(22, "heat")
print("Current Status:", thermo.get_status())
thermo.set_temperature_and_mode(25, "fan")
print("Current Status:", thermo.get_status())