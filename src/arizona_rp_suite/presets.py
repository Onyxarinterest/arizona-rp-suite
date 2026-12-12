"""Named sample presets. Values are examples for the write-up."""

PRESETS = {
    'Family Checklist': 'Arizona RP entry called Family Checklist.',
    'Job Menu': 'Job Menu for Arizona RP. Mark 3q7a.',
    'House Notes yr5': 'Preset House Notes yr5 on the Arizona RP page.',
}


def names():
    return list(PRESETS)


def get(name):
    return PRESETS[name]
# ujh3-622f
