# ---------------------------------------------------------------------------
# Commented by Antigravity
# ---------------------------------------------------------------------------

# ---------------------------------------------------------------------------
# MusicalInstrument Class
# Represents a musical instrument with a name and instrument family type.
# ---------------------------------------------------------------------------
class MusicalInstrument:
    # -----------------------------------------------------------------------
    # Constructor: stores the instrument's name and family type.
    # -----------------------------------------------------------------------
    def __init__(self, name, instrument_type):
        self.name = name
        self.instrument_type = instrument_type

    # -----------------------------------------------------------------------
    # play: prints a message about playing the instrument.
    # -----------------------------------------------------------------------
    def play(self):
        print(f'The {self.name} is fun to play!')

    # -----------------------------------------------------------------------
    # get_fact: returns a sentence describing the instrument's family.
    # -----------------------------------------------------------------------
    def get_fact(self):
        return f'The {self.name} is part of the {self.instrument_type} family of instruments.'

# ---------------------------------------------------------------------------
# Example Usage
# Create two MusicalInstrument objects and call their methods.
# ---------------------------------------------------------------------------
instrument_1 = MusicalInstrument('Oboe', 'woodwind')
instrument_2 = MusicalInstrument('Trumpet', 'brass')

instrument_1.play()
print(instrument_1.get_fact())

instrument_2.play()
print(instrument_2.get_fact())

#print(instrument_1.name)
#print(instrument_1.instrument_type)

#print(instrument_2.name)
#print(instrument_2.instrument_type)